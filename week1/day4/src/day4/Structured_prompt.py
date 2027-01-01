import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
load_dotenv()
myapi_key=os.getenv("GROQ_API_KEY")
if not myapi_key:
    raise ValueError("api error")
client=Groq(api_key=myapi_key)
model="openai/gpt-oss-120b"
role="user"
class ticket(BaseModel):
    name:str
    email:str
    category:str
schema=ticket.model_json_schema()
response_format={
    "type":"json_object"
}
system_prompt=f""""return output in json format matching this schema {schema}"""
message_system={
    "role":role,
    "content":system_prompt
}
text = "Hello, my name is Rahul Sharma. My email is rahul.sharma@example.com and my phone number is +91 9876543210. I recently purchased a laptop from your online store, but it was delivered with a damaged screen and torn packaging. I contacted customer support three days ago but haven't received any proper response. I would like a replacement or a full refund as soon as possible. Please look into this issue and contact me with an update."
prompt=f""""extract personal information from this ticket {text}"""
message={
    "role":role,
    "content":prompt
}
messages=[message_system, message]
response=client.chat.completions.create(model=model, messages=messages, response_format=response_format)
ans=response.choices[0].message.content
import json
raw_json=ans
data_file=json.loads(raw_json)
Ticket=ticket(**data_file)
print(Ticket.name)