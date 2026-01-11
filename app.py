import random
omikuji = ["大吉", "吉", "凶", "中吉"]
  # 結果リストをまとめて定義する

index = random.choice(range(len(omikuji)))
result = omikuji[index]



print(f"今日の運勢は... {result}")  # これは簡単



