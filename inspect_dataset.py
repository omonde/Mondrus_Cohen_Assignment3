from pathlib import Path
from src.data_loader import dataset_loader

df = dataset_loader.get_dataframe()

output = []

output.append("COLUMNS:")
output.append(str(df.columns.tolist()))

output.append("\nFIRST 5 ROWS:")
output.append(str(df.head()))

output.append("\nDATASET SHAPE:")
output.append(str(df.shape))

result = "\n".join(output)

print(result)

Path("outputs").mkdir(exist_ok=True)

with open(
    "outputs/dataset_inspection.txt",
    "w",
    encoding="utf-8",
) as file:
    file.write(result)