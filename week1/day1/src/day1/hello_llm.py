import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
myapi_key=os.getenv("GROQ_API_KEY")
if not myapi_key:
    raise ValueError("api error")
client=Groq(api_key=myapi_key)
model="llama-3.3-70b-versatile"
role="user"
prompt="do you know ava adams"
message={
    "role":role,
    "content":prompt
}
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
prompt="what is 1+1"
message={
    "role":role,
    "content":prompt
}
messages=[message]
response=client.chat.completions.create(model=model, messages=messages)
ans=response.choices[0].message.content
print(ans)