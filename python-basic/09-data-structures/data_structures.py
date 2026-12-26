"""Tuple, set, and dictionary practice."""


def tuple_demo():
    numbers = (10, 20, 30, 40, 50)
    third = numbers[2]
    a, b, c, d, e = numbers
    return {
        "tuple": numbers,
        "third": third,
        "unpacked": (a, b, c, d, e),
    }


def set_demo():
    fruits = {"apple", "banana", "mango", "grape", "orange"}
    fruits.add("kiwi")
    fruits.remove("grape")

    other = {"mango", "kiwi", "papaya"}
    union = fruits.union(other)
    intersection = fruits.intersection(other)
    is_subset = {"mango", "kiwi"}.issubset(fruits)

    duplicated = ["apple", "banana", "apple", "mango", "banana"]
    unique = list(dict.fromkeys(duplicated))

    return {
        "fruits": fruits,
        "union": union,
        "intersection": intersection,
        "is_subset": is_subset,
        "unique": unique,
    }


def dictionary_demo():
    marks = {"Asha": 88, "Ravi": 74, "Meera": 91}

    marks["Kabir"] = 67
    del marks["Ravi"]

    extra = {"Neha": 80, "Asha": 90}
    merged = {**marks, **extra}

    has_meera = "Meera" in merged

    words = ["python", "sql", "python", "file", "sql", "python"]
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    top_student = max(merged, key=merged.get)
    reversed_marks = {value: key for key, value in merged.items()}

    merged["Meera"] = 95

    pairs = [("id", 1), ("name", "Asha"), ("year", 2)]
    from_pairs = dict(pairs)

    return {
        "marks": marks,
        "merged": merged,
        "has_meera": has_meera,
        "frequency": frequency,
        "top_student": top_student,
        "reversed_marks": reversed_marks,
        "from_pairs": from_pairs,
    }


def main():
    tuples = tuple_demo()
    print("1. Tuple:", tuples["tuple"])
    print("   Third element:", tuples["third"])
    print("   Unpacked:", tuples["unpacked"])

    sets = set_demo()
    print("2. Fruits set:", sets["fruits"])
    print("   Union:", sets["union"])
    print("   Intersection:", sets["intersection"])
    print("   Subset check:", sets["is_subset"])
    print("   Unique list:", sets["unique"])

    dictionaries = dictionary_demo()
    print("3. Marks after add/delete:", dictionaries["marks"])
    print("   Merged:", dictionaries["merged"])
    print("   Meera exists?", dictionaries["has_meera"])
    print("   Word frequency:", dictionaries["frequency"])
    print("   Highest marks:", dictionaries["top_student"])
    print("   Reversed keys/values:", dictionaries["reversed_marks"])
    print("   From list of tuples:", dictionaries["from_pairs"])


if __name__ == "__main__":
    main()
