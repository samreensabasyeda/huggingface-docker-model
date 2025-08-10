def load_model(ticket-classifier-model):
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(ticket-classifier-model)
    model = AutoModelForSequenceClassification.from_pretrained(ticket-classifier-model)

    return tokenizer, model

def preprocess_input(text, tokenizer):
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    return inputs