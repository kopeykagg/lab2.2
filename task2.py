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


def analyzer_switch_case(input_string: str) -> bool:
    current_state = State.START
    
    for char in input_string:
        if current_state == State.S_ERROR:
            break
            
        match current_state:
            case State.START:
                if char == '_':
                    current_state = State.S_UNDERSCORE
                else:
                    current_state = State.S_ERROR
                    
            case State.S_UNDERSCORE:
                if char.isdigit():
                    current_state = State.S_DIGITS
                else:
                    current_state = State.S_ERROR
                    
            case State.S_DIGITS:
                if char.isdigit():
                    current_state = State.S_DIGITS
                elif char == '#':
                    current_state = State.S_HASH_OR_GROUP
                elif char == '&':
                    current_state = State.S_AMPERSAND
                else:
                    current_state = State.S_ERROR
                    
            case State.S_AMPERSAND:
                if char == '%':
                    current_state = State.S_HASH_OR_GROUP
                else:
                    current_state = State.S_ERROR
                    
            case State.S_HASH_OR_GROUP:
                if char == '%':
                    current_state = State.S_FINAL
                elif char.isupper():
                    current_state = State.S_LETTERS
                else:
                    current_state = State.S_ERROR
                    
            case State.S_LETTERS:
                if char.isupper():
                    current_state = State.S_LETTERS
                elif char == '%':
                    current_state = State.S_FINAL
                else:
                    current_state = State.S_ERROR
                    
            case State.S_FINAL:
                current_state = State.S_ERROR
                
            case State.S_ERROR:
                break
    
    return current_state == State.S_FINAL


def task_2():
    print("\nЗавдання 2: Синтаксичний аналізатор (на основі match/if-elif)")
    print("Шаблон: _\\d+(#|&%)[A-Z]*%\n")
    text = input("Завдання 2: Введіть рядок для перевірки (шаблон: _\\d+(#|&%)[A-Z]*%): ")
    is_valid = analyzer_switch_case(text)
    print(f"Рядок '{text}' -> {'Правильний' if is_valid else 'Неправильний'}")


if __name__ == "__main__":
    task_2()
