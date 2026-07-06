import os
import json

from dotenv import load_dotenv
from groq import Groq

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

with open("output/ui_data.json", "r", encoding="utf-8") as f:
    ui_data = json.load(f)

results = []

print("Starting comparison...")

for item in ui_data[:10]:      # first 10 elements for testing

    ui_text = item["text"]

    docs = retriever.invoke(ui_text)

    guideline = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a Documentation Compliance Checker.

Guideline:
{guideline}

Website UI Text:
{ui_text}

Compare them.

Return ONLY JSON in this format:

{{
  "status":"Compliant" or "Non-Compliant",
  "reason":"",
  "expected":"",
  "actual":""
}}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    answer = response.choices[0].message.content

    results.append({
        "ui_text": ui_text,
        "result": answer
    })

with open("output/comparison_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("Comparison completed successfully!")
print("Saved to output/comparison_results.json")