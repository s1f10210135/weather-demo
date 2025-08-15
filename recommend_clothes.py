# recommend_clothes.py

temp = float(input("今日の気温（℃）を入力してください: "))

if temp >= 25:
    print("Tシャツと短パンがおすすめです。")
elif 15 <= temp < 25:
    print("長袖シャツと薄手のジャケットがおすすめです。")
else:
    print("コートや厚手の服がおすすめです。")
