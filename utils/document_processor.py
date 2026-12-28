
import base64
from pathlib import Path

from pypdf import PdfReader
from PIL import Image
from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load environment variables
load_dotenv()


# --------------------------------
# 1. PDF PROCESSING
# --------------------------------

def load_pdf(file_path):

    documents = []

    reader = PdfReader(file_path)

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():

            documents.append({
                "content": text,
                "metadata": {
                    "source": Path(file_path).name,
                    "page": page_number,
                    "type": "pdf"
                }
            })

    return documents


# --------------------------------
# 2. IMAGE LOADING
# --------------------------------

def load_image(file_path):

    image = Image.open(file_path)

    image.verify()

    return {
        "image_path": str(file_path),
        "metadata": {
            "source": Path(file_path).name,
            "type": "image"
        }
    }


# --------------------------------
# 3. IMAGE UNDERSTANDING
# --------------------------------

def understand_image(file_path):

    # Initialize Groq Vision model
    llm = ChatGroq(
        model="qwen/qwen3.8-27b",
        temperature=0
    )

    # Convert image into Base64
    with open(file_path, "rb") as image_file:

        image_data = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    # Get image format
    image_format = Image.open(file_path).format.lower()

    if image_format == "jpg":
        image_format = "jpeg"

    # Send image to vision model
    message = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "Describe this image in detail. "
                        "Extract all useful information, including "
                        "text, charts, tables and diagrams. "
                        "Preserve important numbers and labels."
                    )
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": (
                            f"data:image/{image_format};base64,"
                            f"{image_data}"
                        )
                    }
                }
            ]
        }
    ]

    response = llm.invoke(message)

    return response.content
