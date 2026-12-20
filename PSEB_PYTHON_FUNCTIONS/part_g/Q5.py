def grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

def report_card(name, *marks):
    total = 0
    for m in marks:
        total += m
    avg = round(total / len(marks), 1)
    return f"{name}: total {total}, average {avg}, grade {grade(avg)}"

print(report_card("Ayesha", 78, 85, 92))
# Expected: Ayesha: total 255, average 85.0, grade A