import re


def task_1():
    with open('words_task1.txt', 'w', encoding='utf-8') as f:
        f.write("%123#AZ%\n")
        f.write("%987&%BC%\n")
        f.write("%456#%\n")
        f.write("%789&%\n")
        f.write("_123#A%\n")
        f.write("%abc#123%\n")
        f.write("%123&A%\n")
        f.write("%9#%\n")
    
    regex_task1 = r"^%[0-9]+(#|&%)[A-Z]*%$"
    
    print("Завдання 1: Пошук у файлі за регулярним виразом")
    print(f"Регулярний вираз: {regex_task1}\n")
    
    with open('words_task1.txt', 'r', encoding='utf-8') as f:
        for line in f:
            word = line.strip()
            if re.match(regex_task1, word):
                print(f"Знайдено відповідність: {word}")


if __name__ == "__main__":
    task_1()
