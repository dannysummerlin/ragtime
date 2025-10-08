import os
import requests
import dotenv

for k in dotenv.dotenv_values():
    globals()[k] = dotenv.dotenv_values()[k]

uri = "https://api.ragie.ai/documents"
headers = {
    "Accept": "application/json",
    "Authorization": f"Bearer {RAGIE_API_KEY}",
    "Content-Type": "multipart/form-data"
}

form_data = {
    "metadata": '{"scope": "question-answer"}',
    "mode": "fast"
}

for pdf_file in os.listdir():  # Iterate through files in the current directory
    if pdf_file.endswith(".pdf"):  # Check if it's a PDF file
        filepath = os.path.join(os.getcwd(), pdf_file)  # Get the full path
        form_data['file'] = open(filepath, 'rb')  # Open the PDF file in binary read mode
        try:
            response = requests.post(uri, headers=headers, data=form_data)
            response.raise_for_status()  # Raise an exception for bad status codes (e.g., 404)
            print(f"Successfully uploaded {pdf_file}: {response.status_code}")
            # You can process the response here if needed (e.g., print the JSON)
            print(response.text)
        except requests.exceptions.RequestException as e:
            print(f"Error uploading {pdf_file}: {e}")

