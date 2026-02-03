# Task 2: Write and append data to a file

# Take user input
user_input = input("Enter some data: ")

# Write data to file
with open("output.txt", "w") as file:
    file.write("Initial Data:\n")
    file.write(user_input + "\n")

# Append additional data
with open("output.txt", "a") as file:
    file.write("Appended Data:\n")
    file.write("This data is added later.\n")

# Read and display final content
print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    print(file.read())
