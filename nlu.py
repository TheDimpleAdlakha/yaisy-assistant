from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
from sklearn.metrics import precision_recall_fscore_support, accuracy_score
from datasets import load_from_disk, DatasetDict
import torch

# Ensure GPU is used if available
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Using device: {device}")

if torch.cuda.is_available():
    print(f"CUDA is available. Using GPU: {torch.cuda.get_device_name(0)}")
else:
    print("CUDA is not available. Using CPU.")

# Load dataset
dataset = load_from_disk('real_time_dataset')

# Reduce dataset size for faster training
train_dataset = dataset['train'].select(range(1000))  # Select a smaller subset for training
test_dataset = dataset['test'].select(range(200))     # Select a smaller subset for testing

# Load pre-trained BERT tokenizer and model
tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
model = BertForSequenceClassification.from_pretrained('bert-base-uncased', num_labels=2)
model.to(device)  # Move model to the GPU if available

# Tokenize the dataset
def tokenize_function(examples):
    return tokenizer(examples['query'], padding='max_length', truncation=True)

tokenized_train_dataset = train_dataset.map(tokenize_function, batched=True)
tokenized_test_dataset = test_dataset.map(tokenize_function, batched=True)

tokenized_train_dataset = tokenized_train_dataset.remove_columns(['query'])
tokenized_test_dataset = tokenized_test_dataset.remove_columns(['query'])

tokenized_train_dataset = tokenized_train_dataset.rename_column('label', 'labels')
tokenized_test_dataset = tokenized_test_dataset.rename_column('label', 'labels')

tokenized_train_dataset.set_format('torch')
tokenized_test_dataset.set_format('torch')

# Define the compute metrics function
def compute_metrics(p):
    preds = p.predictions.argmax(-1)
    labels = p.label_ids
    precision, recall, f1, _ = precision_recall_fscore_support(labels, preds, average='binary')
    acc = accuracy_score(labels, preds)
    return {"accuracy": acc, "precision": precision, "recall": recall, "f1": f1}

# Training arguments with reduced batch size and mixed precision
training_args = TrainingArguments(
    output_dir='results',
    eval_strategy='epoch',
    save_strategy='epoch',
    learning_rate=2e-5,
    per_device_train_batch_size=8,  # Batch size for training
    per_device_eval_batch_size=8,   # Batch size for evaluation
    num_train_epochs=1,             # Reduced number of epochs for faster training
    weight_decay=0.01,
    logging_dir='logs',
    load_best_model_at_end=True,
    metric_for_best_model="f1",
    greater_is_better=True,
    fp16=True,                      # Enable mixed precision training
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_train_dataset,
    eval_dataset=tokenized_test_dataset,
    compute_metrics=compute_metrics,
)

# Fine-tune the model
trainer.train()

# Save the fine-tuned model and tokenizer
model_path = "fine_tuned_model"
model.save_pretrained(model_path)
tokenizer.save_pretrained(model_path)

print("Fine-tuning completed successfully. Model saved at", model_path)