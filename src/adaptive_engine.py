def change_level(current, acc):
    if acc > 0.8:
        if current == "Easy":
            return "Medium"
        if current == "Medium":
            return "Hard"

    if acc < 0.5:
        if current == "Hard":
            return "Medium"
        if current == "Medium":
            return "Easy"

    return current
