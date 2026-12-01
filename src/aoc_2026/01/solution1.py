def read_input(fpath: str):
    with open(fpath, 'r') as f:
        lines = f.readlines()
        lines = [int(l.strip()) for l in lines]
    return lines


def main():
    ids = read_input('input.txt')
    # first do it the easy way
    from collections import Counter
    top3 = Counter(ids).most_common(3)
    return top3[0][0] * top3[1][0] * top3[2][0]

if __name__ == '__main__':
    print(main())



