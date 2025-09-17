from fastapi import FastAPI, Request
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
import uvicorn

app = FastAPI(title="Invest Consultor Microagent")

class Query(BaseModel):
    question: str

# Load the Hugging Face model and tokenizer
MODEL_NAME = "google/flan-t5-base"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
nlp = pipeline("text2text-generation", model=model, tokenizer=tokenizer)

@app.post("/ask")
def ask(query: Query):
    """
    Conversational endpoint for investment advisory.
    """
    prompt = f"Investment advisor: {query.question}"
    answer = nlp(prompt, max_length=128, do_sample=False)[0]['generated_text']
    return {"response": answer}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)