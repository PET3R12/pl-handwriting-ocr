import os
import logging
import torch
import gradio as gr
from PIL import Image, ImageDraw
from ultralytics import YOLO
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

BASE_DIR = os.path.abspath(os.getcwd())

# Logger setup
log_dir = os.path.join(BASE_DIR, "app-logs")
os.makedirs(log_dir, exist_ok=True)
log_file = os.path.join(log_dir, "app.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

YOLO_PATH = os.path.join(BASE_DIR, "models", "yolo", "model.pt")
TROCR_PATH = os.path.join(BASE_DIR, "models", "trocr")

logger.info(f"Project root directory: {BASE_DIR}")
logger.info("Loading AI models from disk...")

detektor_yolo = YOLO(YOLO_PATH)
processor = TrOCRProcessor.from_pretrained(TROCR_PATH)
czytnik_trocr = VisionEncoderDecoderModel.from_pretrained(TROCR_PATH)

device = "cuda" if torch.cuda.is_available() else "cpu"
czytnik_trocr.to(device)

logger.info(f"Models are ready! (Running on: {device})")

def sort_boxes(boxes):
    if not boxes:
        return []

    boxes_with_stats = []
    for box in boxes:
        x_min, y_min, x_max, y_max = box
        center_y = (y_min + y_max) / 2
        height = y_max - y_min
        boxes_with_stats.append({
            "box": box, "center_y": center_y, "height": height, "x_min": x_min
        })

    boxes_with_stats.sort(key=lambda b: b["center_y"])

    lines = []
    current_line = [boxes_with_stats[0]]

    for current_box in boxes_with_stats[1:]:
        prev_box = current_line[-1]
        avg_height = (prev_box["height"] + current_box["height"]) / 2
        
        if abs(current_box["center_y"] - prev_box["center_y"]) < (avg_height * 0.6):
            current_line.append(current_box)
        else:
            lines.append(current_line)
            current_line = [current_box]
    lines.append(current_line)

    sorted_boxes = []
    for line in lines:
        line.sort(key=lambda b: b["x_min"])
        sorted_boxes.append([b["box"] for b in line])

    return sorted_boxes

def process_image(image):
    logger.info("Starting image processing...")
    results = detektor_yolo(image, conf=0.25)
    boxes = results[0].boxes.xyxy.cpu().numpy().tolist()
    
    logger.info(f"Detected {len(boxes)} words. Sorting into lines...")
    sorted_lines = sort_boxes(boxes)

    img_with_boxes = image.copy()
    draw = ImageDraw.Draw(img_with_boxes)
    full_text = ""

    for line in sorted_lines:
        line_text = []
        for box in line:
            draw.rectangle(box, outline="red", width=3)
            x_min, y_min, x_max, y_max = map(int, box)
            crop = image.crop((x_min, y_min, x_max, y_max))

            pixel_values = processor(crop, return_tensors="pt").pixel_values.to(device)

            with torch.no_grad():
                generated_ids = czytnik_trocr.generate(pixel_values)
            
            word_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]
            line_text.append(word_text)
        
        full_text += " ".join(line_text) + "\n"

    logger.info("Image processing completed successfully.")
    return img_with_boxes, full_text.strip()

with gr.Blocks() as app:
    gr.Markdown("# Handwriting Detection")
    gr.Markdown("Upload an image of handwritten notes. The YOLO model will detect words, and TrOCR will transcribe them into text.")
    
    with gr.Row():
        with gr.Column():
            input_image = gr.Image(type="pil", label="Handwritten Notes")
            submit_btn = gr.Button("Analyze Notes", variant="primary")
        
        with gr.Column():
            output_image = gr.Image(type="pil", label="Detected Words (YOLO)")
            output_text = gr.Textbox(label="Transcribed Text (TrOCR)", lines=15)

    submit_btn.click(
        fn=process_image,
        inputs=[input_image],
        outputs=[output_image, output_text]
    )

if __name__ == "__main__":
    logger.info("Launching Gradio interface...")
    app.launch(server_name="127.0.0.1", server_port=7860)