import os
from openai import AzureOpenAI

from dotenv import load_dotenv
import os
load_dotenv()




def snd_to_openai(msg):
    client = AzureOpenAI(
    #api_key = "2fd7eb0ce9774a0f854480afd51573df",
    api_key= os.getenv("openai_api_key"),
    api_version = "2024-02-01",
    azure_endpoint = "https://parkerai.openai.azure.com/"
    )
    response = client.chat.completions.create(
    model="gpt-4", # model = "deployment_name".
    messages=[
        {"role": "user", "content": msg}
        ]
        )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    try:
        print(snd_to_openai("What does gleason 3+3 means"))
    except Exception as error:
        raise error

