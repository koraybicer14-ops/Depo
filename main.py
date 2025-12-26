meme_dict = {
    "LOL": "Komik bir şeye verilen cevap",
    "CRINGE": "Garip ya da utandırıcı bir şey",
    "ROFL": "Bir şakaya karşılık verilen cevap",
    "SHEESH": "Onaylamamak",
    "CREEPY": "Korkunç",
    "AGGRO": "Agresifleşmek / sinirlenmek",
    "NERVOUS": "Sinirli",
    "HAPPY": "Mutlu",
}

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın ! ):")

if word in meme_dict.keys():
   # Kelime eşleşiyorsa ne yapmalıyız?
     print ("Anlamı")
else:
    # Kelime eşleşmiyorsa ne yapmalıyız?
    print ("Bu kelime sözlükte yok.")
