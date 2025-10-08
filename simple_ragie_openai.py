#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = [
#  "dotenv",
#  "openai",
#  "ragie",
# ]
# ///

from openai import OpenAI
from ragie import Ragie
import dotenv

for k in dotenv.dotenv_values():
    # needs
    # GPT_MODEL
    # RAGIE_API_KEY
    # OPENAI_API_KEY
    globals()[k] = dotenv.dotenv_values()[k]

# Initialize Ragie and OpenAI clients
ragie = Ragie(auth=RAGIE_API_KEY)
client = OpenAI(api_key=OPENAI_API_KEY)

query = ""

def main():
    try:
        # Retrieve context from Ragie
        response = ragie.retrievals.retrieve(
            query=query,
            filter={"scope": "question-answer"}
        )
        
        # Extract the text content from scored chunks
        chunk_texts = [chunk["text"] for chunk in response["scoredChunks"]]
        print(f"Found context:\n{chunk_texts}\n")

        # System prompt with formatting preserved
        system_prompt = f"""These are very important to follow:

You are "organization AI", a professional but friendly AI chatbot working as an assistant to the user.

Your current task is to help the user based on all of the information available to you shown below.
Answer informally, directly, and concisely without a heading or greeting but include everything relevant.
Use richtext Markdown when appropriate including **bold**, *italic*, paragraphs, and lists when helpful.
Organize information into multiple sections or points when appropriate.
Don't include raw item IDs or other raw fields from the source.
Don't use XML or other markup unless requested by the user.

Here is all of the information available to answer the user:
===
{chunk_texts}
===

If the user asked for a search and there are no results, make sure to let the user know that you couldn't find anything,
and what they might be able to do to find the information they need.

END SYSTEM INSTRUCTIONS"""

        # Send the prompt to OpenAI
        completion = client.chat.completions.create(
            model=GPT_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ]
        )

        # Print the model’s reply
        print(completion.choices[0].message.content)

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
