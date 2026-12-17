"""Программная модель распределителя сигналов, вариант 11."""

import sys

SEQUENCE = [1, 2, 2, 3, 3, 2, 2, 1]

def show_table():
    print("Шаг | y | Код Y[2:0]")
    print("----|---|----------")
    for i, y in enumerate(SEQUENCE):
        print(f"{i:3d} | {y} | {y:03b}")

def main():
    if "--table" in sys.argv:
        show_table()
    else:
        print("Последовательность:", " ".join(map(str, SEQUENCE)))

if __name__ == "__main__":
    main()