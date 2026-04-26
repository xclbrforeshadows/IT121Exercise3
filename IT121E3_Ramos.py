try:
  username = input("Enter Username: ")
    
  age = int(input("Enter Age: "))

except ValueError:
  print("\nError: Please enter a valid number for the age.")

else:
  with open("users.txt", "a") as file:
      file.write(f"{username} - {age}\n")
  print("\nData saved successfully!")

  print("\n--- List of Saved Users ---")
  with open("users.txt", "r") as file:
      print(file.read())

finally:
  print("\nSystem complete.")
