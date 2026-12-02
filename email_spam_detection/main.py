# 1.DATA UNDERSTANDING

# from src.data.load_data import load_data

# df = load_data("data/raw/email_spam.csv")

# # Rename the dataset columns
# df = df.rename(columns={
#     "v1": "label",
#     "v2": "message"
# })

# # Remove unnecessary columns
# df = df[["label", "message"]]

# # Check the dataset
# print(df.head())

# # Count ham and spam emails
# print(df["label"].value_counts())


# 2.DATA PREPROCESSING

# from src.data.preprocess import clean_text
 
# sample = """Limited offer!!! Buy now and get 50% discount."""
 
# print(clean_text(sample))

# 3.DATA PREPROCESSING FOR ENTAIER DATASET

# from src.data.process_dataset import process_dataset
 
# process_dataset()



