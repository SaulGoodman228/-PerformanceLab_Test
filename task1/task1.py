import sys


def get_path(n:int, m:int) -> list:
    path = []
    pos = 0
    while True:
        path.append(pos + 1)
        pos = (pos + m - 1) % n
        if pos == 0:
            break
    return path


def main():
    n1, m1, n2, m2 = map(int, sys.argv[1:5])
    result = get_path(n1, m1) + get_path(n2, m2)
    print(''.join(map(str, result)))


if __name__ == '__main__':
    main()