import random

def write_random_numbers(filename, n):
    with open(filename, 'w') as f:
        for _ in range(n):
            rand_num = random.randint(1, 1000)
            
            f.write(str(rand_num) + ' ')

fname = input("Введіть назву файлу:")

count = int(input("Введіть кількість чисел:"))

write_random_numbers(fname, count)

print(f"{count} випадкових чисел записано у файл '{fname}'.")
