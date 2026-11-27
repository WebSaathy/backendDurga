def grade_for_percentage(pct):
    """Return (grade_label, grade_point) for a percentage score."""
    if pct >= 90:
        return "A+", 4.0
    if pct >= 80:
        return "A", 3.6
    if pct >= 70:
        return "B+", 3.2
    if pct >= 60:
        return "B", 2.8
    if pct >= 50:
        return "C+", 2.4
    if pct >= 40:
        return "C", 2.0
    if pct >= 30:
        return "D", 1.6
    return "NG", 0.0


def to_number(value):
    """Best-effort numeric parse. Returns None for grades like 'A+' or blanks."""
    if value in (None, ""):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def summarize_subjects(subjects):
    """
    Aggregate a list of SubjectMark-like objects (obtained_marks, full_marks,
    pass_marks) into totals/percentage/GPA/status. Subjects whose obtained_marks
    isn't numeric (e.g. a letter grade) are shown as-is but excluded from the
    numeric aggregate -- they can't be averaged into a GPA or compared to a pass
    mark.
    """
    numeric = []
    for subject in subjects:
        value = to_number(subject.obtained_marks)
        if value is not None:
            numeric.append((subject, value))

    total_full = sum(s.full_marks for s, _ in numeric)
    total_obtained = sum(value for _, value in numeric)
    percentage = round(total_obtained / total_full * 100, 2) if total_full else None

    if not numeric:
        gpa = None
        result_status = "NOT GRADED"
    else:
        points = [
            grade_for_percentage(value / s.full_marks * 100 if s.full_marks else 0)[1]
            for s, value in numeric
        ]
        gpa = round(sum(points) / len(points), 2)
        result_status = "FAIL" if any(value < s.pass_marks for s, value in numeric) else "PASS"

    return {
        "total_obtained": total_obtained,
        "total_full": total_full,
        "percentage": percentage,
        "gpa": gpa,
        "result_status": result_status,
    }
