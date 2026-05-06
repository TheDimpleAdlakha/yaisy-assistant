import requests  #  popular Python library used to make HTTP requests. It allows you to send HTTP requests like GET, POST, PUT, DELETE, etc., and handle the responses. You can think of it as a way to interact with websites and web services from your Python code.
import io # The io module in Python is used to handle input and output operations. It's especially useful for working with binary data and streams.
from PIL import Image  # PIL (Python Imaging Library) module, now maintained under the name Pillow, is used for opening, manipulating, and saving various image file formats.
import os

API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
""" 
          The Authorization header is being set to authenticate the request. This header often contains tokens or credentials
          that the server uses to verify the identity and permissions of the client making the request.
"""
def query(payload):   # payload, which is expected to be a dictionary containing the data you want to send to the API.
	hf_token = os.environ.get("HUGGINGFACE_API_KEY", "")
	headers = {"Authorization": f"Bearer {hf_token}"}
	response = requests.post(API_URL, headers=headers, json=payload)
	return response.content #it create Byte string responses are useful for transmitting non-text data over the network,
"""
JSON (JavaScript Object Notation) is a lightweight data interchange format that is easy for humans to read and write
and easy for machines to parse and generate. It is often used for transmitting data in web applications between a 
server and a client.
"""

def image_gen(prompt, output_file):
    print("Generating Image mam....")

    image_bytes = query({
        "inputs": prompt,
    })

    print("Image Generation complete. Displaying Image....")

    image = Image.open(io.BytesIO(image_bytes))

    image.save(output_file)

    image.show()

# image_gen("house made of cheese", "output_image.png")
