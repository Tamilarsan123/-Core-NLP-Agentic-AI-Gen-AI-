# STEP 1 :Loading the data 

# from src.data.load_data import load_data
 
# df = load_data("data/raw")
 
# print(df.shape)
# print(df.columns)
# print(df["news_category"].value_counts())


# STEP 2: Check cleaned Data 

from src.data.preprocess import clean_text
 
sample = """Global smartphone sales in Q3 fall 5.7% to 36.6 cr units: Gartner"""
 
print(clean_text(sample))


# STEP 3 : Applay clean technique for full Data

# from src.data.process_dataset import process_dataset
 
# process_dataset()


