def students_per_team(students, teams):
    if teams == 0:
        return "На ноль делить нельзя"
    return students / teams

assert students_per_team(24, 4) == 6
assert students_per_team(24, 0) == "На ноль делить нельзя"
assert students_per_team(10, 2) == 5

print(sorted(["день", "экзамен", "каникулы"], key=lambda word: len(word)))
