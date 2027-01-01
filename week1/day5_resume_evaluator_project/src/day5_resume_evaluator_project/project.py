import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from pypdf import PdfReader
from docx import Document
load_dotenv()
def read_resume(filepath):

    filepath = Path(filepath)

    if filepath.suffix.lower() == ".pdf":
        reader = PdfReader(filepath)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    elif filepath.suffix.lower() == ".docx":
        doc = Document(filepath)
        text = ""

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

        return text

    else:
        raise ValueError("Unsupported file format")
myapi_key=os.getenv("GROQ_API_KEY")
if not myapi_key:
    raise ValueError("api error")
client=Groq(api_key=myapi_key)
model="openai/gpt-oss-120b"
role="user"
class desc(BaseModel):
    role:str
    required_skills:str
    preffered_skills:str
    minimum_exp:str
    educational_requirements:str
    responsibilities:str
class experience(BaseModel):
    company:str
    role:str
    duration:str
    descri:str
    skills:str
class resume(BaseModel):
    name:str
    email:str
    phone:str
    total_exp_years:str
    skills:list[str]
    experiences:list[experience]
    certification:list[str]
    projects:list[str]   
schema=desc.model_json_schema()
response_format={
    "type":"json_object"
}
description = "We are hiring a Full Stack Developer with 2 years of experience in React, Node.js, Express, MongoDB, and REST APIs; a bachelor's degree in Computer Science is required, while AWS and Docker experience are preferred, and responsibilities include developing web applications, building APIs, debugging code, and collaborating with development teams."
user_prompt=f""""return output in json format matching this schema {schema}"""
message_user={
    "role":role,
    "content":user_prompt
}
prompt=f""""extract information from this job description {description}"""
message={
    "role":role,
    "content":prompt
}
messages=[message_user, message]
response=client.chat.completions.create(model=model, messages=messages, response_format=response_format)
ans=response.choices[0].message.content
import json
raw_json=ans
data_file=json.loads(raw_json)
Desc=desc(**data_file)
print(ans)