PLACEHOLDER = "[name]"

names_file = open("24-2+email/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Names/invited_names.txt", "r")
names = names_file.readlines()
print(names)

letter_file = open("24-2+email/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Letters/starting_letter.txt", "r")
letter_contents = letter_file.read()

for name in names:
        stripped_name = name.strip()
        letter_contents.replace(PLACEHOLDER, stripped_name)
        new_letter = letter_contents.replace(PLACEHOLDER, stripped_name)
        with open(f"24-2+email/Mail+Merge+Project+Start/Mail Merge Project Start/Output/ReadyToSend/letter_for_{stripped_name}.txt", mode="w") as completed_letter:
            completed_letter.write(new_letter)