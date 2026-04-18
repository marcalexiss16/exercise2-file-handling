# Exercise 2: File Handling

try:
    note1 = input("Enter a short note: ")

    with open("notes.txt", "w") as file:
        file.write(note1 + "\n")
    
    print("Content of file: ")
    with open("notes.txt", "r") as file:
        content = file.read()
        print(content)

    note2 = input("Enter another short note: ")

    with open("notes.txt", "a") as file:
        file.write(note2 + "\n")

    print("Updated content of file: ")
    with open("notes.txt", "r") as file:
        updated_content = file.read()
        print(updated_content)

except FileNotFoundError:
    print("The file was not found.")

except Exception as e:
    print(f"An error occurred: {e}")

else:
    print("File operations completed successfully.")

finally:
    print("Program finished!")