class Research:
    def file_reader(self):
        with open("data.csv", "r") as f:
            content = f.read()
            return content




if __name__ == '__main__':
    r = Research()   
    result = r.file_reader()
    print(result)
    
