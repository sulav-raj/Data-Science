def average(marks):
    if len(marks) == 0:
        return None
    return sum(marks) / len(marks)

def grade(avg):
    if avg is None:
        return "N/A"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

def report(name, marks):
    avg = average(marks)
    grd = grade(avg)
    if avg is None:
        avg_str = "None"
    else:
        avg_str = f"{avg:.1f}"
    return f"{name:<10} {avg_str:>7} {grd:>7}"
