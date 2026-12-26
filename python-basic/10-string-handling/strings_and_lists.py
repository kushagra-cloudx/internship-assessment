"""String and list handling practice."""


def string_demo(text="  Hello Skyttus Intern  ", letter="t"):
    stripped = text.strip()
    return {
        "length": len(stripped),
        "lowercase": stripped.lower(),
        "underscored": stripped.replace(" ", "_"),
        "first": stripped[0],
        "last": stripped[-1],
        "reversed": stripped[::-1],
        "letter_count": stripped.lower().count(letter.lower()),
        "has_skyttus": "Skyttus" in stripped,
        "f_string": f"Name: {stripped}, Age: {20}",
        "stripped": stripped,
        "joined": "-".join(stripped.split()),
    }


def list_demo():
    movies = ["Inception", "Dangal", "3 Idiots", "Interstellar", "Taare Zameen Par"]
    movies.append("Zindagi Na Milegi Dobara")
    movies.pop(0)
    movies.sort()
    movies.reverse()

    numbers = [12, 45, 7, 45, 23, 45]
    merged = movies + ["Lagaan"]
    nested = [["CSE", 88], ["ECE", 74], ["ME", 67]]

    return {
        "movies": movies,
        "largest": max(numbers),
        "merged": merged,
        "last": merged[-1],
        "nested_value": nested[1][0],
        "count_45": numbers.count(45),
    }


def main():
    strings = string_demo()
    print("Strings:")
    for key, value in strings.items():
        print(f"  {key}: {value}")

    lists = list_demo()
    print("\nLists:")
    for key, value in lists.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
