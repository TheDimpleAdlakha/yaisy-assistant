import torch
from transformers import BertTokenizer, BertForSequenceClassification


# Load the fine-tuned model and tokenizer
model_path = "fine_tuned_model"
tokenizer = BertTokenizer.from_pretrained(model_path)
model = BertForSequenceClassification.from_pretrained(model_path)

# Ensure the model is set to evaluation mode and move it to the appropriate device
model.eval()
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)


# Function to make predictions
def predict(query):
    inputs = tokenizer(query, return_tensors="pt", padding=True, truncation=True, max_length=512)
    inputs = {key: value.to(device) for key, value in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    predicted_class_id = logits.argmax().item()

    return "Real-Time" if predicted_class_id == 1 else "Not Real-Time"


# Example usage
queries = [
    "What is the history behind Thanksgiving?",
    "maggie reciepie"
]

for query in queries:
    result = predict(query)
    print(f"Query: {query}\nPrediction: {result}\n")