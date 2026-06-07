import re

def clean_text(text):
    text = re.sub(r"[^\w\s]","",text)

    text = " ".join(text.split())

    return text.lower()

input_text = "              HELLO World !!!!! Wellcome To Python , Programing...."
clean_text = clean_text(input_text)
print("cleaned txt :",clean_text)
