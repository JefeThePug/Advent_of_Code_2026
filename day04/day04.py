from more_itertools import chunked


def find_repeat(s, n=1):
    L = len(s)
    if n >= L:
        return L

    spaces = ["."] * n
    chunks = chunked(f"{s:.<{n * ((L + n - 1) // n)}}", n)

    for chunk in chunks:
        for i, letter in enumerate(chunk):
            if spaces[i] == "." and letter != ".":
                spaces[i] = letter

        if not all(a == b or a == "." or b == "." for a, b in zip(spaces, chunk)):
            return find_repeat(s, n + 1)

    return n


with open("input.txt") as f:
    data = f.read()

labels = [word.replace("?", ".") for word in data.splitlines()]
label = data.translate(str.maketrans("?", ".", "\n"))

# Part 1
print(sum(find_repeat(word) for word in labels))
# Part 2
print(find_repeat(label))
