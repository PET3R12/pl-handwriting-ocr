.PHONY: setup run-app

run-setup:
	@echo "Downloading dependencies via uv..."
	uv sync
	@echo "Creating drirectory for model files"
	mkdir -p models/trocr models/yolo
	@echo "Downloading fine-tuned TrOCR model"
	uv run hf download macedonski/trocr-base-polish-handwriting --local-dir models/trocr
	@echo "Downloading fine-tuned YOLO model"
	uv run hf download macedonski/yolov8n-pl-word-detection model.pt --local-dir models/yolo
	@echo "Setup finished successfully. Model files are in 'models/' directory"

run-app:
	@echo "Starting aplication"
	uv run python main.py