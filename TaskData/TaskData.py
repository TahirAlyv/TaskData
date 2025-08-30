import re

clean_text = ""
data_text=""
 
 
with open("PythonData.txt", "r", encoding="utf-8") as f:
    data_text = f.read()   
 

sentences = re.split(r'([.!?]+)', data_text)


for i in range(0,len(sentences)-1,2): 
    sentence = sentences[i].strip().lower()
    punctuation = sentences[i+1].strip()

    if(sentence):
        sentence = sentence[0].upper() + sentence[1:]
        clean_text += sentence + punctuation + " "

 
print(clean_text)


with open("cleaned_text.txt", "w", encoding="utf-8") as f:
    f.write(clean_text.strip())