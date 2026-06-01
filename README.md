# Polish HTR System

> **End-to-end Handwritten Text Recognition (HTR) system for Polish language using fine-tuned YOLOv8n for word detection and TrOCR for text recognition.**

*Projekt został zrealizowany w ramach zajęć akademickich w celu stworzenia modelu do czytania polskiego pisma odręcznego*

---
## Działanie
- Na podstawie prywatnego datasetu dotrenowane zostały modele:
	- [`yolov8n`](https://huggingface.co/macedonski/yolov8n-pl-word-detection) - do detekcji słów na zdjęciu
	- [`microsoft/trocr-base-handwritten`](https://huggingface.co/macedonski/yolov8n-pl-word-detection) - do rozczytywania słów
- Oba modele zostały zapakowane w aplikacje, która pokazuje wyłapane przez `yolo` słowa i wypisywane są potem one przez `trocr`
---
## Prerequisites
Aby uruchomić aplikację należy pobrać:
- [uv](https://docs.astral.sh/uv/) do zarządzania pakietami
- [make](https://stackoverflow.com/questions/32127524/how-can-i-install-and-use-make-in-windows) do uruchamiania komend
---
## Uruchamianie aplikacji:
1. Instalacja zależności i pobieranie modeli z hugging face:
```bash
make run-setup
```
2. Uruchamianie aplikacji:
```bash
make run-app
```
