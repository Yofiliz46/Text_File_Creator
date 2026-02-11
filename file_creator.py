name = "Liz"
color = "Blue"

file = open("example.txt", "w")
file.write("Name: " + name + "\n")
file.write("Favorite color: " + color)
file.close()

print("File created successfully!")
