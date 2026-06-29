file = open("to-do.txt", "w")
file.write("1. Eat bread\n")
file.write("2. Explode\n")
file.write("3. Live\n")
file.write("4. Fight the Mis\n")
file.write("5. Explode Again\n")
file.write("6. Win\n")
file.write("7. Mi")
file.close()                            # always close after writing
print("\nTo-do list saved to to-do.txt!")


file = open("to-do.txt", "r")
content = file.read()
print("\n=== To-do List ===")
print(content)
file.close()
