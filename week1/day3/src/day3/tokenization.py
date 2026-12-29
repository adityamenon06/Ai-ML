
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
myapi_key=os.getenv("GROQ_API_KEY")
if not myapi_key:
    raise ValueError("api error")
client=Groq(api_key=myapi_key)
model="openai/gpt-oss-120b"
role="user"
prompt1="1+1"
prompt2="2+3"
prompt3="4+5"
prompts=[prompt1,prompt2,prompt3]
messages=[]
for i in prompts:
    message={
        "role":role,
        "content":i
    }
    messages.append(message)
    response=client.chat.completions.create(model=model, messages=messages, temperature=2, max_tokens=1000)
    ans=response.choices[0].message.content
    usage=response.usage
    print("Answer:", ans)
    print("Prompt tokens:", usage.prompt_tokens)
    print("Completion tokens:", usage.completion_tokens)
    print("Total tokens:", usage.total_tokens)
    print("Finish reason:", response.choices[0].finish_reason)


