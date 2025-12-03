try:
    with open("test.txt") as file:
        content=file.read()
        print(f"Wecome,{content}")
except Exception:
    with open("test.txt", "w") as file:
        file.write("Guest")