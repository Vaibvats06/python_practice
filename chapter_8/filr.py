# f=open("file.txt","w")
# # msg=input("Enter any msg that you want to save in file : ")
# data=f.write(input("Enter any msg that you want to save in file : "))

# f.close()



# f=open("file.txt","a")
# f.write(input("Enter any msg that you want to save in file : "))
# f.close


with open("file.txt") as f:
    print(f.read())