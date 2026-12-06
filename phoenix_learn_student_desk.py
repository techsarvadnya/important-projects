# Design

print("=====================\n")
print("=====================\n")
print("--- Phoenix Learn ---\n")
print("=====================\n")
print("=====================\n")

# Feature 1 - Student Information

print("--- Student Information ---\n")

name = input("Enter your full name: ") # Taking Full Name 
username = input("\nEnter your username: ") # Taking Username
favourite_subject = input("\nEnter your favourite subject: ") # Asking favourite subject
short_feedback = input("\nEnter your short feedback : ") # Asking feedback

# Feature 2 - Profile Formatter

print("\n--- Profile Formatted ---")

Name = name.strip().title() # Removing spaces and converting in title case
print("\nFull Name: ", Name)
Username = username.strip() # Removing spaces
print("\nUsername: ", Username)
Favourite_Subject = favourite_subject.strip().title()
print("\nFavourite Subject: ", Favourite_Subject)
Short_Feedback = short_feedback.strip()
print("\nFeedback: ", Short_Feedback)

# Feature 3 - Username Analyser

print("\n--- After analysing username ---".title())

Length = len(Username)
print("\nLength is: ", Length)
print("\nThe first character of username is: ", Username[0])
print("\nThe last character of username is: ", Username[-1])
print("\nThe first three characters of username is: ", Username[0:3])
print("\nThe last three characters of username is: ", Username[-3:])

# Feature 4 - Feedback Analyser

print("\nFeedback analysed".title())

print("\nFeedback Characters: ", len(Short_Feedback))
print("\nHow many times Python is: ", Short_Feedback.count("Python"))
print("\nThe uppercase version: ", Short_Feedback.upper())
print("\nThe lowercase version: ", Short_Feedback.lower())
print("\nThe final and better version: ", Short_Feedback.title())

# Feature 5 - Final Student Report

print("\n--- Final Student Report ---")

print("\nName: ", Name)
print("\nUsername: ", Username)
print("\nFavourite Subject: ", Favourite_Subject)
print("\nFeedback: ", Short_Feedback)

print("\n==================")
print("\n--- Thank You! ---")
print("\n==================")