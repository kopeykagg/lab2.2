import re
from enum import Enum


class State(Enum):
    START = 1
    S_UNDERSCORE = 2
    S_DIGITS = 3
    S_AMPERSAND = 4
    S_HASH_OR_GROUP = 5
    S_LETTERS = 6
    S_FINAL = 7
    S_ERROR = 8


def get_char_type(char: str) -> str:
    if char == '_':
        return 'UNDERSCORE'
    elif char.isdigit():
        return 'DIGIT'
    elif char == '#':
        return 'HASH'
    elif char == '&':
        return 'AMPERSAND'
    elif char == '%':
        return 'PERCENT'
    elif char.isupper():
        return 'LETTER'
    else:
        return 'OTHER'


transition_table = {
    State.START: {
        'UNDERSCORE': State.S_UNDERSCORE,
        'DIGIT': State.S_ERROR,
        'HASH': State.S_ERROR,
        'AMPERSAND': State.S_ERROR,
        'PERCENT': State.S_ERROR,
        'LETTER': State.S_ERROR,
        'OTHER': State.S_ERROR
    },
    State.S_UNDERSCORE: {
        'UNDERSCORE': State.S_ERROR,
        'DIGIT': State.S_DIGITS,
        'HASH': State.S_ERROR,
        'AMPERSAND': State.S_ERROR,
        'PERCENT': State.S_ERROR,
        'LETTER': State.S_ERROR,
        'OTHER': State.S_ERROR
    },
    State.S_DIGITS: {
        'UNDERSCORE': State.S_ERROR,
        'DIGIT': State.S_DIGITS,
        'HASH': State.S_HASH_OR_GROUP,
        'AMPERSAND': State.S_AMPERSAND,
        'PERCENT': State.S_ERROR,
        'LETTER': State.S_ERROR,
        'OTHER': State.S_ERROR
    },
    State.S_AMPERSAND: {
        'UNDERSCORE': State.S_ERROR,
        'DIGIT': State.S_ERROR,
        'HASH': State.S_ERROR,
        'AMPERSAND': State.S_ERROR,
        'PERCENT': State.S_HASH_OR_GROUP,
        'LETTER': State.S_ERROR,
        'OTHER': State.S_ERROR
    },
    State.S_HASH_OR_GROUP: {
        'UNDERSCORE': State.S_ERROR,
        'DIGIT': State.S_ERROR,
        'HASH': State.S_ERROR,
        'AMPERSAND': State.S_ERROR,
        'PERCENT': State.S_FINAL,
        'LETTER': State.S_LETTERS,
        'OTHER': State.S_ERROR
    },
    State.S_LETTERS: {
        'UNDERSCORE': State.S_ERROR,
        'DIGIT': State.S_ERROR,
        'HASH': State.S_ERROR,
        'AMPERSAND': State.S_ERROR,
        'PERCENT': State.S_FINAL,
        'LETTER': State.S_LETTERS,
        'OTHER': State.S_ERROR
    },
    State.S_FINAL: {
        'UNDERSCORE': State.S_ERROR,
        'DIGIT': State.S_ERROR,
        'HASH': State.S_ERROR,
        'AMPERSAND': State.S_ERROR,
        'PERCENT': State.S_ERROR,
        'LETTER': State.S_ERROR,
        'OTHER': State.S_ERROR
    },
    State.S_ERROR: {
        'UNDERSCORE': State.S_ERROR,
        'DIGIT': State.S_ERROR,
        'HASH': State.S_ERROR,
        'AMPERSAND': State.S_ERROR,
        'PERCENT': State.S_ERROR,
        'LETTER': State.S_ERROR,
        'OTHER': State.S_ERROR
    }
}


def analyzer_table_driven(input_string: str) -> bool:
    current_state = State.START
    
    for char in input_string:
        char_type = get_char_type(char)
        current_state = transition_table[current_state][char_type]
    
    return current_state == State.S_FINAL


def task_3():
    with open('words_task3.txt', 'w', encoding='utf-8') as f:
        f.write("_123#ABC%@_456&%~_789#%@_invalid~_12&Z%")
    
    splitter_regex = r"[@~]+"
    
    print("\nЗавдання 3: Синтаксичний аналізатор (на основі таблиці переходів)")
    print("Шаблон: _\\d+(#|&%)[A-Z]*%")
    print("Роздільники: @, ~\n")
    
    with open('words_task3.txt', 'r', encoding='utf-8') as f:
        file_content = f.read()
    
    words = re.split(splitter_regex, file_content)
    
    for word in words:
        if not word:
            continue
        is_valid = analyzer_table_driven(word)
        print(f"Слово з файлу: '{word}' -> {'Правильне' if is_valid else 'Неправильне'}")


if __name__ == "__main__":
    task_3()
