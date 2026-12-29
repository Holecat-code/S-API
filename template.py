data = "1" #this is data, in flask or any you get rep.text (before rep = request.get(url)

nr = data.lower().split() #split to list for easy to search args and values
print(nr)
print("Power:" + nr[0]) #power always be first

commands = ["c", "s"] #your commands, you can add more

for i in commands:
        if i in nr:
            col = nr.index(i) #check, have the this param in our list
            if i == "c":
                print("Color:"+nr[col+1])
            if i == "s":
                print("Speed:" + nr[col+1])