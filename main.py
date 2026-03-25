meme_dict = {
            "КРИНЖ": "Что-то очень странное или стыдное",
            "ЛОЛ": "Что-то очень смешное","ЧЕКНИ":"посмотреть на что-то","СВАГА":"что-то крутое"
            }
while True:
    word = input("Введите непонятное слово:").upper()
    if word in meme_dict:
        print(meme_dict[word])
    elif word=="ВЫХОД":
        break
    else:
        print("Такого слова нет")
    
