import os
from dotenv import load_dotenv
from langfuse import observe, get_client
from langfuse.openai import OpenAI
import httpx

load_dotenv(override=True)

# Set your Langfuse credentials - replace with your actual keys
os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-your-public-key-here"
os.environ["LANGFUSE_SECRET_KEY"] = "sk-lf-your-secret-key-here"
os.environ["LANGFUSE_HOST"] = "https://cloud.langfuse.com"

#client = OpenAI(http_client=httpx.Client(verify=r"C:\\Temp\\zscaler_root.pem"))
client = OpenAI(http_client=httpx.Client(verify=False)) 

@observe()  # captures inputs/outputs, timing, errors; works sync/async
def answer(question: str) -> str:
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Be factual and brief."},
            {"role": "user", "content": question},
        ],
    )
    return completion.choices[0].message.content

# Flush if the process ends here


if __name__ == "__main__":
    print("=== Example 1: Simple Chat ===")
    print(answer("Tell me about Turkish Republic"))

    print("\nCheck your traces at: https://cloud.langfuse.com")
    get_client().flush()    