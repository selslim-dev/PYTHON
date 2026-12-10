

def create_character(char_name, strength, intelligence, charisma):
    if not isinstance(char_name, chr):
        print("The character name should be a string")
    if char_name=="":
        print("The character should have a name")
    if len(char_name)>10:
        print("The character name is too long")
    if char_name==" ":
        print("The character name should not contain spaces")

    if not isinstance(strength and intelligence and charisma, int):
        print("All stats should be integers")
    if (strength < 1) or (intelligence < 1) or (charisma < 1):
        print("All stats should be no less than 1")