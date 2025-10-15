import pandas as pd
from fpdf import FPDF

df = pd.read_csv("articles.csv", dtype={"id":str})

class Article:
    def __init__(self, article_id):
        self.id = article_id
        self.name = df.loc[df["id"] == article_id, "name"].squeeze()
        self.price = df.loc[df["id"] == article_id, "price"].squeeze()


    def available(self):
        available = df.loc[df["id"] == self.id, "in stock"].squeeze()
        return available


class Receipt:
    def __init__(self, article, receiver):
        self.article = article
        self.receiver = receiver

    def generate(self):
        pdf = FPDF(orientation="P", unit="mm", format="A4")
        pdf.add_page()

        pdf.set_font(family="Times", size=16, style="B")
        pdf.cell(w=50, h=8, text=f"Receipt number: {self.article.id}", ln=1)

        pdf.set_font(family="Times", size=16, style="B")
        pdf.cell(w=50, h=8, text=f"Article: {self.article.name}", ln=1)

        pdf.set_font(family="Times", size=16, style="B")
        pdf.cell(w=50, h=8, text=f"Price: {self.article.price}", ln=1)

        pdf.set_font(family="Times", size=16, style="B")
        pdf.cell(w=50, h=8, text=f"Receiver: {self.receiver}", ln=1)

        pdf.output("receipt.pdf")


ID = input("Enter an id to choose an article: ")
article = Article(ID)

if article.available():
    receiver = input("Enter your name: ")
    receipt = Receipt(article, receiver)
    receipt.generate()
else:
    print("This article is not in stock anymore")
