# PDF Signer

A simple desktop app to add a signature image to a specific page of PDF files.

## Features

- Select a signature image (PNG, JPG, BMP)
- Drag & drop or select PDF files to sign
- Choose which page to sign
- Position signature (top-left, top-right, bottom-left, bottom-right)
- Customize margins for signature placement
- Saves signed PDFs as new files with `_signed` suffix
- Modern UI using CustomTkinter

## Screenshots

<img src="app1.png" width="345" height="370" alt="App Preview 1">  

<img src="app2.png" width="345" height="370" alt="App Preview 2">


## Requirements

- PyMuPDF (`fitz`)
- CustomTkinter
- tkinterdnd2

```bash
pip install pymupdf customtkinter tkinterdnd2
```

## Usage
1. Run the GUI script:
```
python main.py
```

2. Click Select Sign Image to choose your signature.

3. Drag & drop PDF files or click the drop area to select files.

4. Adjust page number, position, and margins if needed.

5. Click Sign to add the signature image to the PDFs.