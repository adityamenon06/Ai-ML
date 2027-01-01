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
bad_prompt=""""
this is a user compaint
my laptop isnt working 
classify this
"""
good_prompt="""
#role
you are a support assistant at a laptop and mobile company

#task
you have to classify the issue in a category

#constraint
you have to classfy the issue in one of the three categories namely billing, technical, return

#output format
your answer should be in one word only the one word word should be one of the words in constraints

#example
for imstant if a customer says he needs a refund then it is of return category

#fallback
if the issue is unrelated to any of the categories in the constraints the answer should be OTHER
this is a user compaint:
my laptop is not working

"""
message={
    "role":role,
    "content":good_prompt
}
messages=[message]
response=client.chat.completions.create(model=model, messages=messages)
ans=response.choices[0].message.content
print(ans)