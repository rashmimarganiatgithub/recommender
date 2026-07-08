import pandas as pd
from langchain_core.documents import Document

class DataConverter:
    def __init__(self,file_path:str):
        self.file_path = file_path

    def convert(self):
        df = pd.read_csv(self.file_path,encoding='latin1')[["Product_name","Review"]]   
        df["Review"] = df["Review"].fillna("No review provided.")
        df["Product_name"] = df["Product_name"].fillna("Unknown Product")
        docs = [
            Document(page_content=row['Review'] , metadata = {"product_name" : row["Product_name"]})
            for _, row in df.iterrows()
        ]

        return docs
