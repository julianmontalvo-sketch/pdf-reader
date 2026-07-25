# PDF Audio Reader

A simple Python application that extracts text from PDF documents and reads it aloud using the operating system's text-to-speech engine. The project is designed as a lightweight accessibility tool for visually impaired users who want to listen to the contents of text-based PDF documents.

## Features

- Extracts text from PDF documents.
- Reads the extracted text aloud.
- Works completely offline.
- Adjustable speech rate.
- Adjustable speech volume.
- Optionally saves the narration to an audio file.
- Simple command-line interface.
- Lightweight and easy to modify.

## Requirements

- Python 3.9 or newer
- A supported operating system speech engine

### Python dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/pdf-audio-reader.git
```

Navigate to the project directory:

```bash
cd pdf-audio-reader
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Read a PDF aloud:

```bash
python pdf_reader.py document.pdf
```

Adjust the speech rate:

```bash
python pdf_reader.py document.pdf --rate 140
```

Adjust the volume:

```bash
python pdf_reader.py document.pdf --volume 0.8
```

Save the narration to an audio file:

```bash
python pdf_reader.py document.pdf --output narration.wav
```

## Command-Line Options

| Option | Description |
|---------|-------------|
| `pdf_file` | Path to the PDF document. |
| `--rate` | Speech rate in words per minute. Default: `170`. |
| `--volume` | Speech volume between `0.0` and `1.0`. |
| `--output` | Optional output audio file. |

## Notes

This application works with PDF files that contain selectable text.

If the PDF is composed entirely of scanned images, text extraction will return little or no content. In that case, OCR (Optical Character Recognition) must be performed before the text can be read aloud.

## Platform Support

The project relies on the operating system's native speech engine through `pyttsx3`.

### Windows

No additional configuration is usually required.

### macOS

The built-in speech synthesizer is supported by default.

### Linux

You may need to install an additional speech engine:

```bash
sudo apt install espeak-ng
```

## Project Structure

```
.
├── pdf_reader.py
├── README.md
├── requirements.txt
└── LICENSE
```

## License

This project is released under the MIT License.
