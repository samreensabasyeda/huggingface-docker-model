from fastapi import FastAPI, Request
from pydantic import BaseModel
from model_utils import load_model, preprocess_input
import torch

app = FastAPI()

# Use the provided Hugging Face model repo
MODEL_NAME = "samreenss2414/ticket-classifier-model"
tokenizer, model = load_model(MODEL_NAME)

class InputData(BaseModel):
    text: str

@app.post("/predict")
async def predict(input_data: InputData):
    inputs = preprocess_input(input_data.text, tokenizer)
    with torch.no_grad():
        outputs = model(**inputs)
        predictions = torch.argmax(outputs.logits, dim=1).tolist()
    return {"prediction": predictions}