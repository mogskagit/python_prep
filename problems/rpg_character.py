# Build an RPG Character
full_dot = '●'
empty_dot = '○'

def create_character(character, strength, intelligence, charisma):
    if not isinstance(character, str):
        return 'The character name should be a string'
    elif len(character) == 0:
        return 'The character should have a name'
    elif len(character) > 10:
        return 'The character name is too long'
    elif character.find(' ') > 0:
        return 'The character name should not contain spaces'
    elif not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return 'All stats should be integers'
    elif strength < 1 or intelligence < 1 or charisma < 1:
        return 'All stats should be no less than 1'
    elif strength > 4 or intelligence > 4 or charisma > 4:
        return 'All stats should be no more than 4'
    elif strength + intelligence + charisma != 7:
        return 'The character should start with 7 points'
    else:
        pass
    return character + f'\nSTR {full_dot * strength}{empty_dot *(10 - strength)}' + f'\nINT {full_dot * intelligence}{empty_dot *(10 - intelligence)}' + f'\nCHA {full_dot * charisma}{empty_dot *(10 - charisma)}'
