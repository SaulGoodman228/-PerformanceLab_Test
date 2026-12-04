import sys


def min_moves(nums: list) -> int:
    s = sorted(nums)
    median = s[len(s) // 2]
    return sum(abs(x - median) for x in s)


def main():
    file_path = sys.argv[1]
    with open(file_path, 'r') as f:
        nums = [int(x) for x in f.read().split()]

    moves = min_moves(nums)

    if moves > 20:
        print('20 ходов недостаточно для приведения всех элементов массива к одному числу.')
    else:
        print(moves)


if __name__ == '__main__':
    main()