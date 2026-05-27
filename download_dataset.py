from datasets import load_dataset
import os

os.makedirs("data", exist_ok=True)

dataset = load_dataset(
    "bitext/Bitext-customer-support-llm-chatbot-training-dataset"
)

df = dataset["train"].to_pandas()

print("\nCOLUMNS:")
print(df.columns.tolist())

print("\nSHAPE:")
print(df.shape)

df.to_csv(
    "data/bitext_customer_service.csv",
    index=False
)

print("\nSaved to data/bitext_customer_service.csv")