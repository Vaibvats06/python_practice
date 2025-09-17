with open("file.txt","a") as f:
    data=f.write(input("Enter your text: ").upper())
def file_data():
    with open("file.txt") as f:
        data=f.read()
    print(data)   
file_data()    