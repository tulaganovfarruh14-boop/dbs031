class Must_read:
    with open("data.csv", "r") as f:
        content = f.read()
        print(content)




if __name__ == '__main__':
    Must_read()