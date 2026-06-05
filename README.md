<a id="readme-top"></a>
<div align="center">

  <h3 align="center">Polish HTR System </h3>

  <p align="center">
    An end-to-end Handwritten Text Recognition (HTR) system tailored for the Polish language!
    <br />
    <a href="https://github.com/PET3R12/repo_name/issues">Report Bug</a>
    ·
    <a href="https://github.com/PET3R12/repo_name/issues">Request Feature</a>
  </p>
</div>

<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#pipeline-architecture">Pipeline Architecture</a></li>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#team">Team</a></li>
  </ol>
</details>

<!-- ABOUT THE PROJECT -->
## About The Project

This project was developed as an academic assignment for the course: *Wykład specjalizujący* at *University of Warmia and Mazury* to create a model capable of reading Polish handwritten text. 

The system processes input images containing handwritten text through a sequential, two-stage deep learning pipeline:

1. **Word Detection (YOLOv8n):** The image is first analyzed by a fine-tuned YOLOv8n model. Due to the specific nature and characteristics of the training dataset, **every individual word on the input image must be enclosed within a red bounding box**. YOLO detects these pre-marked boundaries and extracts each word as an isolated patch.
   - [link to hf model repo](https://huggingface.co/PET3R12/yolov8n-pl-word-detection)
1. **Text Recognition (TrOCR):** These extracted word bounding boxes are cropped and sequentially forwarded to the fine-tuned `microsoft/trocr-base-handwritten` model, which converts the visual representation of the handwritten Polish word into digital text.
   - [link to hf model repo](https://huggingface.co/PET3R12/trocr-base-polish-handwriting)

### Pipeline Architecture

```mermaid
graph TD
    subgraph s0 [Input Stage]
        direction TB
        A[Input Image] -->|Handwritten text in red boxes| B[Image Preprocessing]
    end
    
    subgraph s1 [Stage 1: Word Detection]
        direction TB
        C[Fine-tuned YOLOv8n]
        D[Localization of Red Bounding Boxes]
        E[Crop Individual Word Patches]
        
        C --> D
        D --> E
    end
    
    subgraph s2 [Stage 2: Text Recognition]
        direction TB
        F[Fine-tuned TrOCR Base]
        G[Sequence-to-Sequence Word Generation]
        
        F --> G
    end
    
    subgraph s3 [Output Stage]
        direction TB
        H[Final Polish Text Output]
    end

    s0 --> s1
    s1 --> s2
    s2 --> s3

    style C fill:#990000,stroke:#ff3333,stroke-width:2px,color:#ffffff;
    style F fill:#003399,stroke:#3366ff,stroke-width:2px,color:#ffffff;
    style H fill:#990000,stroke:#ff3333,stroke-width:2px;
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

* [![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
* [![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
* [![YOLOv8](https://img.shields.io/badge/Ultralytics_YOLOv8-006400?style=for-the-badge)](https://ultralytics.com/)
* [![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/)
* [![uv](https://img.shields.io/badge/uv-DE5D83?style=for-the-badge)](https://github.com/astral-sh/uv)
* [![Make](https://img.shields.io/badge/GNU_Make-005F87?style=for-the-badge&logo=gnu&logoColor=white)](https://www.gnu.org/software/make/)
* [![Gradio](https://img.shields.io/badge/Gradio-FF4B4B?style=for-the-badge&logo=gradio&logoColor=white)](https://gradio.app/)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- GETTING STARTED -->
## Getting Started

To get a local copy up and running follow these simple steps.

### Prerequisites

You need the following tools to manage packages and run commands:
* **uv** - Fast Python package and environment manager.
* **make** - Automation tool.

### Installation

1. Clone the repo
```sh
   git clone [https://github.com/PET3R12/repo_name.git](https://github.com/PET3R12/repo_name.git)
   ```
2. Navigate to the project directory
```sh
   cd repo_name
   ```
3. Install dependencies and download Hugging Face models automatically
```sh
   make run-setup
   ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- USAGE EXAMPLES -->
## Usage

Once the setup is complete, you can launch the interactive application interface. Both models are packaged into an app that displays words detected by YOLO, which are then transcribed by TrOCR.

To run the application:
```sh
make run-app
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Team

<a href="https://github.com/PET3R12">
  <img src="https://github.com/PET3R12.png" width="50px;" alt="PET3R12"/>
</a>
<a href="https://github.com/konradzajaczkowski743">
  <img src="https://github.com/konradzajaczkowski743.png" width="50px;" alt="Konrad Zajączkowski"/>
</a>
<a href="https://github.com/Assassin23496">
  <img src="https://github.com/Assassin23496.png" width="50px;" alt="Роман Войтюк"/>
</a>
<a href="https://github.com/Barcik04">
  <img src="https://github.com/Barcik04.png" width="50px;" alt="Igor Barcikowski"/>
</a>
<a href="https://github.com/WSZ17">
  <img src="https://github.com/WSZ17.png" width="50px;" alt="Weronika Szulc"/>
</a>
<a href="https://github.com/kondziorek88">
  <img src="https://github.com/kondziorek88.png" width="50px;" alt="Konrad Sendlewski"/>
</a>

<p align="right">(<a href="#readme-top">back to top</a>)</p>
