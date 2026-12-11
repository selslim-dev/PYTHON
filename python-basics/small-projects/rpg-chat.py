full_dot= '●'
empty_dot= '○'

def create_character(char_name, strength, intelligence, charisma):
    if not isinstance(char_name, str):
        return "The character name should be a string"
    elif char_name=="":
        return "The character should have a name"
    elif len(char_name)>10:
        return "The character name is too long"
    elif ' ' in char_name:
        return "The character name should not contain spaces"

    if (
        isinstance(strength, bool)
        or isinstance(intelligence, bool)
        or isinstance(charisma, bool)
        or not isinstance(strength, int)
        or not isinstance(intelligence, int)
        or not isinstance(charisma, int)
    ):
        return 'All stats should be integers'

    if strength < 1 or intelligence < 1 or charisma < 1:
        return 'All stats should be no less than 1'

    if strength > 4 or intelligence > 4 or charisma > 4:
        return 'All stats should be no more than 4'

    if strength + intelligence + charisma != 7:
        return 'The character should start with 7 points'
    
    str_line = 'STR ' + full_dot * strength + empty_dot * (10 - strength)
    int_line = 'INT ' + full_dot * intelligence + empty_dot * (10 - intelligence)
    cha_line = 'CHA ' + full_dot * charisma + empty_dot * (10 - charisma)

    return f'{char_name}\n{str_line}\n{int_line}\n{cha_line}'

create_character('ren', 4, 2,1)