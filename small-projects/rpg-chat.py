

def create_character(char_name, strength, intelligence, charisma):
    if not isinstance(char_name, str):
        return "The character name should be a string"
    elif char_name=="":
        return "The character should have a name"
    elif len(char_name)>10:
        return "The character name is too long"
    elif ' ' in char_name:
        return "The character name should not contain spaces"

    if not isinstance(strength and intelligence and charisma, int):
        return "All stats should be integers"
    if (strength < 1) or (intelligence < 1) or (charisma < 1):
        return "All stats should be no less than 1"