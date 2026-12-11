# ==================================
#       USERNAME VALIDATOR
# ==================================

# Feature 1 - User Input

username = input("Enter your username: ")


# Feature 2 - Username Cleaning

cleaned_username = username.strip()


# Feature 3 - Username Analysis

username_length = len(cleaned_username)

first_character = cleaned_username[:1]
last_character = cleaned_username[-1:]

first_two_characters = cleaned_username[:2]
last_two_characters = cleaned_username[-2:]

underscore_count = cleaned_username.count("_")


# Feature 4 - Security Check

admin_position = cleaned_username.lower().find("admin")

admin_found = admin_position != -1


# Feature 5 - Final Report

print("\n================================")
print("       USERNAME ANALYZER")
print("================================")

print("\nOriginal Username:", username)
print("Cleaned Username:", cleaned_username)

print("\n---------- ANALYSIS ----------")

print("Username Length:", username_length)
print("First Character:", first_character)
print("Last Character:", last_character)

print("First Two Characters:", first_two_characters)
print("Last Two Characters:", last_two_characters)

print("Underscore Count:", underscore_count)

print("\n---------- SECURITY ----------")

print("Admin Word Found:", admin_found)
print("Admin Word Position:", admin_position)

print("\n================================")
print("          THANK YOU!")
print("================================")