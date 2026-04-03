import sys

class Research:
    def __init__(self, path):
        self.path= path




    def file_reader(self):
        with open(self.path, "r") as f:
            content = f.read()


        lines = content.split("\n")
        lines = [line for line in lines if line]
        header = lines[0].split(",")  
        if len(header) != 2:         
            raise ValueError("Incorrect")
        for line in lines[1:]:                    
            if line not in ["0,1", "1,0"]:   
                raise ValueError("Incorrect data")


        return content




if __name__ == '__main__':
    path = sys.argv[1]
    r = Research(path)   
    result = r.file_reader()
    print(result)
    
