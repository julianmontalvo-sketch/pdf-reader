#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path

import pyttsx3
from pypdf import PdfReader


def extract_text_from_pdf(pdf_path: Path) -> str:
    """Extract readable text from every page of a PDF file."""
    try:
        reader = PdfReader(str(pdf_path))
    except Exception as error:
        raise RuntimeError(f"Could not open the PDF: {error}") from error

    extracted_pages: list[str] = []

    for page_number, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as error:
            print(
                f"Warning: Could not read page {page_number}: {error}",
                file=sys.stderr,
            )
            continue

        text = text.strip()

        if text:
            extracted_pages.append(
                f"Page {page_number}. {text}"
            )

    return "\n\n".join(extracted_pages)


def read_text_aloud(text: str, rate: int, volume: float) -> None:
    """Read text aloud using the operating system's speech engine."""
    engine = pyttsx3.init()

    engine.setProperty("rate", rate)
    engine.setProperty("volume", volume)

    engine.say(text)
    engine.runAndWait()


def save_audio(text: str, output_path: Path, rate: int, volume: float) -> None:
    """Save the spoken text to an audio file."""
    engine = pyttsx3.init()

    engine.setProperty("rate", rate)
    engine.setProperty("volume", volume)

    engine.save_to_file(text, str(output_path))
    engine.runAndWait()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract text from a PDF and read it aloud."
    )

    parser.add_argument(
        "pdf_file",
        type=Path,
        help="Path to the PDF file.",
    )

    parser.add_argument(
        "--rate",
        type=int,
        default=170,
        help="Speech rate in words per minute. Default: 170.",
    )

    parser.add_argument(
        "--volume",
        type=float,
        default=1.0,
        help="Volume between 0.0 and 1.0. Default: 1.0.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        help="Optional path for saving the speech as an audio file.",
    )

    args = parser.parse_args()

    if not args.pdf_file.exists():
        print(f"Error: File not found: {args.pdf_file}", file=sys.stderr)
        sys.exit(1)

    if args.pdf_file.suffix.lower() != ".pdf":
        print("Error: The selected file is not a PDF.", file=sys.stderr)
        sys.exit(1)

    if not 0.0 <= args.volume <= 1.0:
        print("Error: Volume must be between 0.0 and 1.0.", file=sys.stderr)
        sys.exit(1)

    print("Reading the PDF...")

    try:
        text = extract_text_from_pdf(args.pdf_file)
    except RuntimeError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

    if not text:
        print(
            "No readable text was found. "
            "The PDF may contain scanned images and require OCR.",
            file=sys.stderr,
        )
        sys.exit(1)

    if args.output:
        print(f"Creating audio file: {args.output}")

        try:
            save_audio(
                text=text,
                output_path=args.output,
                rate=args.rate,
                volume=args.volume,
            )
        except Exception as error:
            print(f"Error while creating the audio file: {error}", file=sys.stderr)
            sys.exit(1)

        print("Audio file created successfully.")
    else:
        print("Starting audio playback. Press Ctrl+C to stop.")

        try:
            read_text_aloud(
                text=text,
                rate=args.rate,
                volume=args.volume,
            )
        except KeyboardInterrupt:
            print("\nPlayback stopped.")
        except Exception as error:
            print(f"Speech error: {error}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
