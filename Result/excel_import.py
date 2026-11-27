# import csv
# import io
# import re

# import openpyxl
# from django.db import transaction

# from .models import StudentResult, SubjectMark
# from .utils import to_number

# SYMBOL_HEADERS = {"symbol no", "symbol number", "symbol", "symbol no.", "symbol number."}
# NAME_HEADERS = {"student name", "name"}
# CLASS_HEADERS = {"class"}
# FACULTY_HEADERS = {"faculty", "stream"}
# SECTION_HEADERS = {"section"}

# # A subject column counts as its Theory/Practical part when its header ends
# # with one of these words, separated from the subject name by a space, dash,
# # underscore or parenthesis (so "Math" isn't mistaken for "Ma" + "th").
# THEORY_SUFFIX_RE = re.compile(r"[\s\-_\(]+(theory|th)\)?\s*$", re.IGNORECASE)
# PRACTICAL_SUFFIX_RE = re.compile(r"[\s\-_\(]+(practical|pr)\)?\s*$", re.IGNORECASE)

# SAMPLE_HEADERS = [
#     "Symbol No", "Student Name", "Class", "Faculty", "Section",
#     "English", "Nepali", "Mathematics",
#     "Science Theory", "Science Practical",
#     "Computer Theory", "Computer Practical",
#     "Social Studies", "EVS", "Moral Education",
# ]
# SAMPLE_ROWS = [
#     # Class 10 has no faculty stream, so Section alone satisfies the
#     # "Faculty or Section" requirement. It uses the secondary-level subjects;
#     # the primary-only columns (EVS, Moral Education) are left blank.
#     # Science/Computer are split into Theory + Practical columns -- the total
#     # shown to students is auto-summed from the two.
#     ["1001234567", "Ram Bahadur Awasthi", "10", "", "A", 78, 82, 91, 60, 15, 70, 18, 80, "", ""],
#     ["1001234568", "Sita Kumari Joshi", "10", "", "A", 85, 79, 88, 68, 20, 72, 17, 76, "", ""],
#     ["1001234569", "Amit Singh", "10", "", "B", 67, 74, 81, 55, 12, 65, 16, 72, "", ""],
#     # Class 5 doesn't take Science / Social Studies / Computer, so those
#     # columns are left blank -- only the subjects that apply are filled in.
#     ["0501234567", "Sunita Chaudhary", "5", "", "A", 88, 90, 85, "", "", "", "", "", 82, 91],
#     ["0501234568", "Prakash Thapa", "5", "", "A", 74, 80, 79, "", "", "", "", "", 77, 85],
#     # Class 11/12 use a Faculty stream; symbol numbers can repeat across
#     # faculties, so the two rows below (same symbol, same class) are still
#     # different students because their Faculty differs.
#     ["ABC1101234", "Anjali Rana", "11", "Science", "A", 82, 88, 79, 68, 20, "", "", "", "", ""],
#     ["ABC1101234", "Bikash Oli", "11", "Management", "A", 76, 80, "", "", "", "", "", "", "", ""],
# ]


# def _classify_subject_header(raw_header):
#     """
#     Split a subject column header into (base_subject_name, part), where part
#     is "theory", "practical" or "total". "Science Theory" / "Science (Th)" /
#     "Science-TH" all map to ("Science", "theory"); a plain "Science" column
#     (no suffix) maps to ("Science", "total").
#     """
#     m = THEORY_SUFFIX_RE.search(raw_header)
#     if m:
#         return raw_header[:m.start()].strip(), "theory"
#     m = PRACTICAL_SUFFIX_RE.search(raw_header)
#     if m:
#         return raw_header[:m.start()].strip(), "practical"
#     return raw_header, "total"


# def _format_number(value):
#     if float(value).is_integer():
#         return str(int(value))
#     return f"{value:.2f}".rstrip("0").rstrip(".")


# class ExcelImportError(Exception):
#     """Raised with a list of human-readable validation errors."""

#     def __init__(self, errors):
#         self.errors = errors
#         super().__init__("; ".join(errors))


# def _read_rows(uploaded_file):
#     name = uploaded_file.name.lower()

#     if name.endswith(".csv"):
#         text = uploaded_file.read().decode("utf-8-sig", errors="replace")
#         return [row for row in csv.reader(io.StringIO(text))]

#     if name.endswith(".xlsx") or name.endswith(".xlsm"):
#         try:
#             wb = openpyxl.load_workbook(uploaded_file, data_only=True)
#         except Exception:
#             raise ExcelImportError([
#                 f"Could not read '{uploaded_file.name}'. Make sure it is a valid, uncorrupted .xlsx file."
#             ])
#         ws = wb.active
#         return [list(row) for row in ws.iter_rows(values_only=True)]

#     raise ExcelImportError([
#         f"Unsupported file type '{uploaded_file.name}'. Please upload a .xlsx or .csv file."
#     ])


# SYMBOL_NO_RE = re.compile(r"^[A-Za-z0-9]{1,10}$")


# def import_excel_file(uploaded_file, academic_year, exam_name):
#     """
#     Parse an uploaded Excel/CSV file and import it as StudentResult + SubjectMark rows.
#     Expected columns: Symbol No, Student Name, Class, Section, followed by one column
#     per subject.

#     Only Symbol No, Student Name and Class are format-checked (Faculty and Section are
#     free text, but at least one of the two must be filled in for every row -- classes
#     without a faculty stream use Section alone, and Faculty is mainly for Class 11/12).
#     Symbol No can be up to 10 characters and contain letters as well as digits.
#     Subject columns are NOT format-checked -- classes use different subjects and some
#     schools grade with letters instead of numbers, so whatever is entered in a subject
#     cell is stored and shown as-is; a subject cell is only skipped if it's left blank.

#     A subject can optionally be split into "<Subject> Theory" and
#     "<Subject> Practical" columns instead of one flat "<Subject>" column; the
#     total shown to students is auto-summed from the two when both are numeric.

#     Raises ExcelImportError (with a list of messages) if the file is malformed or a
#     required field (Symbol No/Student Name/Class) fails validation -- nothing is saved
#     unless every row passes.
#     """
#     raw_rows = _read_rows(uploaded_file)
#     raw_rows = [r for r in raw_rows if any(c not in (None, "") for c in r)]

#     if not raw_rows:
#         raise ExcelImportError(["The uploaded file is empty."])

#     header = [str(c).strip() if c is not None else "" for c in raw_rows[0]]
#     header_lower = [h.lower() for h in header]

#     col_index = {"symbol": None, "name": None, "class": None, "faculty": None, "section": None}
#     subjects = {}  # subject_key (lowercased) -> {"name": str, "total": idx, "theory": idx, "practical": idx}
#     subject_order = []

#     for idx, h in enumerate(header_lower):
#         if h in SYMBOL_HEADERS and col_index["symbol"] is None:
#             col_index["symbol"] = idx
#         elif h in NAME_HEADERS and col_index["name"] is None:
#             col_index["name"] = idx
#         elif h in CLASS_HEADERS and col_index["class"] is None:
#             col_index["class"] = idx
#         elif h in FACULTY_HEADERS and col_index["faculty"] is None:
#             col_index["faculty"] = idx
#         elif h in SECTION_HEADERS and col_index["section"] is None:
#             col_index["section"] = idx
#         elif h:
#             base_name, part = _classify_subject_header(header[idx])
#             subject_key = base_name.lower()
#             if subject_key not in subjects:
#                 subjects[subject_key] = {"name": base_name, "total": None, "theory": None, "practical": None}
#                 subject_order.append(subject_key)
#             subjects[subject_key][part] = idx

#     missing = [
#         label
#         for key, label in [("symbol", "Symbol No"), ("name", "Student Name"), ("class", "Class")]
#         if col_index[key] is None
#     ]
#     if missing:
#         raise ExcelImportError([
#             "Missing required column(s): " + ", ".join(missing) +
#             ". Expected columns: Symbol No, Student Name, Class, Faculty, Section, "
#             "followed by subject marks columns. (Faculty and Section columns are "
#             "both optional to include, but each row needs at least one of them filled in.)"
#         ])

#     if not subject_order:
#         raise ExcelImportError([
#             "No subject mark columns found. Add at least one subject column after "
#             "Class/Section (e.g. English, Mathematics, or Science Theory / Science Practical)."
#         ])

#     def cell(row, idx):
#         return row[idx] if idx is not None and idx < len(row) else None

#     errors = []
#     seen_symbols = set()
#     parsed_rows = []

#     for i, row in enumerate(raw_rows[1:], start=2):  # spreadsheet row number (header = row 1)
#         symbol_raw = cell(row, col_index["symbol"])
#         name_raw = cell(row, col_index["name"])
#         class_raw = cell(row, col_index["class"])
#         faculty_raw = cell(row, col_index["faculty"])
#         section_raw = cell(row, col_index["section"])

#         if symbol_raw in (None, "") and name_raw in (None, ""):
#             continue  # skip a fully blank trailing row

#         row_errors = []
#         symbol_no = None

#         if isinstance(symbol_raw, float) and symbol_raw.is_integer():
#             symbol_raw = int(symbol_raw)  # Excel numeric symbol cells arrive as float
#         symbol_str = str(symbol_raw).strip() if symbol_raw not in (None, "") else ""

#         if not SYMBOL_NO_RE.match(symbol_str):
#             row_errors.append(
#                 f"Row {i}: Symbol No must be 1-10 characters, letters and digits only."
#             )
#         else:
#             symbol_no = symbol_str

#         student_name = str(name_raw).strip() if name_raw not in (None, "") else ""
#         if not student_name:
#             row_errors.append(f"Row {i}: Student Name is required.")

#         student_class = str(class_raw).strip() if class_raw not in (None, "") else ""
#         if not student_class:
#             row_errors.append(f"Row {i}: Class is required.")

#         faculty = str(faculty_raw).strip() if faculty_raw not in (None, "") else ""
#         section = str(section_raw).strip() if section_raw not in (None, "") else ""

#         if not faculty and not section:
#             row_errors.append(f"Row {i}: Provide at least Faculty or Section.")

#         marks = {}
#         for subject_key in subject_order:
#             parts = subjects[subject_key]

#             def part_value(part_key):
#                 idx = parts[part_key]
#                 if idx is None:
#                     return ""
#                 value = cell(row, idx)
#                 return str(value).strip() if value not in (None, "") else ""

#             total_val = part_value("total")
#             theory_val = part_value("theory")
#             practical_val = part_value("practical")

#             if not total_val and not theory_val and not practical_val:
#                 continue  # nothing entered for this subject on this row

#             if not total_val:
#                 theory_num = to_number(theory_val)
#                 practical_num = to_number(practical_val)
#                 if theory_num is not None and practical_num is not None:
#                     total_val = _format_number(theory_num + practical_num)
#                 elif theory_val and not practical_val:
#                     total_val = theory_val
#                 elif practical_val and not theory_val:
#                     total_val = practical_val
#                 # else: both given but not both numeric -- total is left blank,
#                 # theory/practical are still recorded and shown as entered.

#             marks[parts["name"]] = {
#                 "obtained_marks": total_val,
#                 "theory_marks": theory_val,
#                 "practical_marks": practical_val,
#             }

#         if symbol_no is not None and student_class:
#             # Symbol numbers are unique per class+faculty (faculty="" is its own
#             # bucket), not globally per class -- e.g. Symbol 1 in Science and
#             # Symbol 1 in Management, same class, are different students.
#             symbol_key = (student_class, faculty, symbol_no.lower())
#             if symbol_key in seen_symbols:
#                 label = f"Class {student_class}" + (f" / {faculty}" if faculty else "")
#                 row_errors.append(f"Row {i}: Duplicate Symbol No {symbol_no} for {label} in this file.")
#             else:
#                 seen_symbols.add(symbol_key)

#         if row_errors:
#             errors.extend(row_errors)
#             continue

#         parsed_rows.append({
#             "symbol_no": symbol_no,
#             "student_name": student_name,
#             "student_class": student_class,
#             "faculty": faculty,
#             "section": section,
#             "marks": marks,
#         })

#     if errors:
#         raise ExcelImportError(errors)

#     if not parsed_rows:
#         raise ExcelImportError(["No valid student rows found in the file."])

#     created = 0
#     updated = 0

#     with transaction.atomic():
#         for row in parsed_rows:
#             obj, was_created = StudentResult.objects.update_or_create(
#                 academic_year=academic_year,
#                 exam_name=exam_name,
#                 student_class=row["student_class"],
#                 faculty=row["faculty"],
#                 symbol_no=row["symbol_no"],
#                 defaults={
#                     "student_name": row["student_name"],
#                     "section": row["section"],
#                 },
#             )
#             obj.subjects.all().delete()
#             SubjectMark.objects.bulk_create([
#                 SubjectMark(
#                     result=obj,
#                     subject_name=subject,
#                     obtained_marks=vals["obtained_marks"],
#                     theory_marks=vals["theory_marks"],
#                     practical_marks=vals["practical_marks"],
#                 )
#                 for subject, vals in row["marks"].items()
#             ])
#             if was_created:
#                 created += 1
#             else:
#                 updated += 1

#     return {"created": created, "updated": updated, "total": len(parsed_rows)}


# import csv
# import io
# import re

# import openpyxl
# from django.db import transaction

# from .models import StudentResult, SubjectMark


# # ---------------------------------------------------------
# # Header aliases
# # ---------------------------------------------------------

# SYMBOL_HEADERS = {
#     "symbol no",
#     "symbol no.",
#     "symbol number",
#     "symbol number.",
#     "symbol",
#     "symbool no",
# }

# NAME_HEADERS = {
#     "student name",
#     "studentname",
#     "fullname",
#     "full name",
#     "name",
# }

# CLASS_HEADERS = {
#     "class",
# }

# FACULTY_HEADERS = {
#     "faculty",
#     "stream",
# }

# SECTION_HEADERS = {
#     "section",
#     "sec",
# }

# GPA_HEADERS = {
#     "gpa",
# }

# IGNORE_HEADERS = {
#     "sn",
#     "s.n.",
#     "serial no",
#     "serial number",
#     "ng",
#     "attend",
#     "attendance",
# }


# # ---------------------------------------------------------
# # Error
# # ---------------------------------------------------------

# class ExcelImportError(Exception):
#     """
#     Raised when the Excel file contains validation errors.
#     """

#     def __init__(self, errors):
#         self.errors = errors
#         super().__init__("; ".join(errors))


# # ---------------------------------------------------------
# # Basic helpers
# # ---------------------------------------------------------

# def clean_string(value):
#     """
#     Convert an Excel value to a clean string.

#     IMPORTANT:
#     We do NOT calculate or modify the value.
#     """

#     if value is None:
#         return ""

#     if isinstance(value, float):
#         if value.is_integer():
#             return str(int(value))

#     return str(value).strip()


# def normalize_header(value):
#     """
#     Normalize an Excel header for comparison.
#     """

#     if value is None:
#         return ""

#     return re.sub(
#         r"\s+",
#         " ",
#         str(value).strip().lower()
#     )


# def is_blank(value):
#     return value is None or str(value).strip() == ""


# def is_grade(value):
#     """
#     Determine whether a value looks like a grade.

#     This is ONLY used to recognize the Excel structure.
#     We never calculate the grade.
#     """

#     if value is None:
#         return False

#     value = str(value).strip().upper()

#     return value in {
#         "A+",
#         "A",
#         "B+",
#         "B",
#         "C+",
#         "C",
#         "D",
#         "NG",
#         "ABS",
#         "E",
#         "F",
#     }


# def is_number_like(value):
#     """
#     Used only to identify a GPA/grade-point column.
#     """

#     if value is None:
#         return False

#     try:
#         float(str(value).strip())
#         return True
#     except (TypeError, ValueError):
#         return False


# # ---------------------------------------------------------
# # Workbook reader
# # ---------------------------------------------------------

# def _read_workbook(uploaded_file):
#     """
#     Read every worksheet in the uploaded workbook.

#     The old code used wb.active, which meant only one sheet
#     was imported.

#     Our workbook has:
#         6
#         7
#         8
#         9
#         10

#     so we process all sheets.
#     """

#     name = uploaded_file.name.lower()

#     if name.endswith(".csv"):
#         text = uploaded_file.read().decode(
#             "utf-8-sig",
#             errors="replace"
#         )

#         return [
#             (
#                 "CSV",
#                 [
#                     list(row)
#                     for row in csv.reader(
#                         io.StringIO(text)
#                     )
#                 ],
#             )
#         ]

#     if name.endswith(".xlsx") or name.endswith(".xlsm"):

#         try:
#             # IMPORTANT:
#             # data_only=True means:
#             #
#             # If Excel contains:
#             # =IF(...)
#             #
#             # openpyxl reads the cached calculated result
#             # instead of returning the formula itself.
#             #
#             # Django does not calculate it.
#             wb = openpyxl.load_workbook(
#                 uploaded_file,
#                 data_only=True
#             )
#         except Exception:
#             raise ExcelImportError([
#                 (
#                     f"Could not read '{uploaded_file.name}'. "
#                     "Make sure it is a valid .xlsx/.xlsm file."
#                 )
#             ])

#         sheets = []

#         for ws in wb.worksheets:

#             rows = [
#                 list(row)
#                 for row in ws.iter_rows(
#                     values_only=True
#                 )
#             ]

#             sheets.append(
#                 (
#                     ws.title,
#                     rows
#                 )
#             )

#         return sheets

#     raise ExcelImportError([
#         (
#             f"Unsupported file type '{uploaded_file.name}'. "
#             "Please upload .xlsx, .xlsm or .csv."
#         )
#     ])


# # ---------------------------------------------------------
# # Find header row
# # ---------------------------------------------------------

# def _find_header_row(rows):
#     """
#     Find the row containing:
#         StudentName / FullName
#         Symbol No.
#         GPA

#     In your actual Excel this is row 6.
#     """

#     for index, row in enumerate(rows):

#         normalized = {
#             normalize_header(value)
#             for value in row
#             if not is_blank(value)
#         }

#         has_student = bool(
#             normalized.intersection(NAME_HEADERS)
#         )

#         has_symbol = bool(
#             normalized.intersection(SYMBOL_HEADERS)
#         )

#         has_gpa = bool(
#             normalized.intersection(GPA_HEADERS)
#         )

#         if has_student and has_symbol:
#             return index

#         if has_student and has_gpa:
#             return index

#     return None


# # ---------------------------------------------------------
# # Find columns
# # ---------------------------------------------------------

# def _find_basic_columns(header):
#     """
#     Find student-related columns.
#     """

#     columns = {
#         "symbol": None,
#         "name": None,
#         "class": None,
#         "faculty": None,
#         "section": None,
#         "gpa": None,
#     }

#     for index, value in enumerate(header):

#         h = normalize_header(value)

#         if not h:
#             continue

#         if h in SYMBOL_HEADERS:
#             if columns["symbol"] is None:
#                 columns["symbol"] = index

#         elif h in NAME_HEADERS:
#             if columns["name"] is None:
#                 columns["name"] = index

#         elif h in CLASS_HEADERS:
#             if columns["class"] is None:
#                 columns["class"] = index

#         elif h in FACULTY_HEADERS:
#             if columns["faculty"] is None:
#                 columns["faculty"] = index

#         elif h in SECTION_HEADERS:
#             if columns["section"] is None:
#                 columns["section"] = index

#         elif h in GPA_HEADERS:
#             if columns["gpa"] is None:
#                 columns["gpa"] = index

#     return columns


# # ---------------------------------------------------------
# # Detect subject groups
# # ---------------------------------------------------------

# def _detect_subjects(header, first_data_row):
#     """
#     Detect the subject groups in your actual Excel.

#     Normal structure:

#         NEPALI | blank | blank
#         marks  | grade | GPA

#         ENGLISH | blank | blank
#         marks   | grade | GPA

#     Example:

#         column D = NEPALI marks
#         column E = NEPALI grade
#         column F = NEPALI GPA

#     There are also optional subjects in your workbook:

#         OPT.I | marks | grade | GPA

#     where the actual subject name can be present in
#     the student row, e.g.:

#         OPT.I MATHS
#         27
#         D
#         1.6

#     We preserve those values exactly.
#     """

#     subjects = []
#     used_mark_columns = set()

#     # We only inspect columns after the student information.
#     start = 3

#     gpa_column = None

#     for index, value in enumerate(header):

#         if normalize_header(value) in GPA_HEADERS:
#             gpa_column = index
#             break

#     end = (
#         gpa_column
#         if gpa_column is not None
#         else len(header)
#     )

#     index = start

#     while index < end:

#         header_value = clean_string(header[index])
#         header_normalized = normalize_header(header_value)

#         # Ignore completely empty columns.
#         if not header_value:
#             index += 1
#             continue

#         # Ignore metadata columns.
#         if header_normalized in IGNORE_HEADERS:
#             index += 1
#             continue

#         # -------------------------------------------------
#         # Standard 3-column subject
#         #
#         # D = marks
#         # E = grade
#         # F = GPA
#         # -------------------------------------------------

#         if (
#             index + 2 < end
#             and is_grade(first_data_row[index + 1])
#             and is_number_like(first_data_row[index + 2])
#         ):
#             subjects.append({
#                 "name": header_value,
#                 "marks": index,
#                 "grade": index + 1,
#                 "gpa": index + 2,
#             })

#             used_mark_columns.add(index)

#             index += 3
#             continue

#         # -------------------------------------------------
#         # Optional subject
#         #
#         # Example class 10:
#         #
#         # column S = student-selected subject name
#         # column T = marks
#         # column U = grade
#         # column V = GPA
#         #
#         # Header:
#         #          OPT.I | blank | blank | blank
#         #
#         # Data:
#         #          OPT.I MATHS | 27 | D | 1.6
#         #
#         # Therefore if the current header itself is a
#         # subject-category header and the NEXT 3 columns
#         # form marks/grade/GPA, use next column as marks.
#         # -------------------------------------------------

#         if (
#             index + 3 < end
#             and not is_blank(first_data_row[index])
#             and is_grade(first_data_row[index + 2])
#             and is_number_like(first_data_row[index + 3])
#         ):
#             subjects.append({
#                 "name": header_value,
#                 "name_from_row": index,
#                 "marks": index + 1,
#                 "grade": index + 2,
#                 "gpa": index + 3,
#             })

#             used_mark_columns.add(index + 1)

#             index += 4
#             continue

#         # -------------------------------------------------
#         # Another optional layout:
#         #
#         # Previous column contains actual subject name
#         # Current header is OPT.I
#         #
#         # Example:
#         #
#         # S = "OPT.I MATHS"
#         # T = OPT.I
#         # U = marks
#         # V = grade
#         # W = GPA
#         #
#         # The previous cell is therefore treated as the
#         # subject name and current column is marks.
#         # -------------------------------------------------

#         if (
#             index + 2 < end
#             and is_grade(first_data_row[index + 1])
#             and is_number_like(first_data_row[index + 2])
#         ):
#             subjects.append({
#                 "name": header_value,
#                 "marks": index,
#                 "grade": index + 1,
#                 "gpa": index + 2,
#             })

#             used_mark_columns.add(index)

#             index += 3
#             continue

#         index += 1

#     return subjects


# # ---------------------------------------------------------
# # Get cell
# # ---------------------------------------------------------

# def _cell(row, index):
#     if index is None:
#         return ""

#     if index >= len(row):
#         return ""

#     return clean_string(row[index])


# # ---------------------------------------------------------
# # Process one worksheet
# # ---------------------------------------------------------

# def _parse_sheet(
#     sheet_name,
#     rows,
#     academic_year,
#     exam_name,
# ):
#     """
#     Parse one class sheet.
#     """

#     # Remove completely blank rows.
#     rows = [
#         row
#         for row in rows
#         if any(
#             not is_blank(value)
#             for value in row
#         )
#     ]

#     if not rows:
#         return [], []

#     header_index = _find_header_row(rows)

#     if header_index is None:
#         raise ExcelImportError([
#             (
#                 f"Sheet '{sheet_name}': "
#                 "Could not find the header row."
#             )
#         ])

#     header = rows[header_index]

#     columns = _find_basic_columns(header)

#     # -----------------------------------------------------
#     # Required fields
#     # -----------------------------------------------------

#     missing = []

#     if columns["symbol"] is None:
#         missing.append("Symbol No.")

#     if columns["name"] is None:
#         missing.append("StudentName")

#     if missing:
#         raise ExcelImportError([
#             (
#                 f"Sheet '{sheet_name}': "
#                 f"Missing required column(s): "
#                 f"{', '.join(missing)}"
#             )
#         ])

#     # -----------------------------------------------------
#     # Determine class
#     # -----------------------------------------------------

#     # Your actual workbook uses sheet names:
#     #
#     # 6
#     # 7
#     # 8
#     # 9
#     # 10
#     #
#     # so if Class column does not exist,
#     # use the sheet name.

#     student_class_from_sheet = ""

#     if columns["class"] is None:
#         student_class_from_sheet = (
#             str(sheet_name).strip()
#         )

#     # -----------------------------------------------------
#     # Find first real data row
#     # -----------------------------------------------------

#     data_rows = rows[header_index + 1:]

#     first_data_row = None

#     for row in data_rows:

#         symbol = _cell(
#             row,
#             columns["symbol"]
#         )

#         name = _cell(
#             row,
#             columns["name"]
#         )

#         if symbol or name:
#             first_data_row = row
#             break

#     if first_data_row is None:
#         return [], []

#     # -----------------------------------------------------
#     # Detect subjects
#     # -----------------------------------------------------

#     subjects = _detect_subjects(
#         header,
#         first_data_row
#     )

#     if not subjects:
#         raise ExcelImportError([
#             (
#                 f"Sheet '{sheet_name}': "
#                 "No subject columns were detected."
#             )
#         ])

#     parsed_rows = []
#     errors = []

#     # -----------------------------------------------------
#     # Parse students
#     # -----------------------------------------------------

#     for spreadsheet_row_number, row in enumerate(
#         data_rows,
#         start=header_index + 2
#     ):

#         symbol = _cell(
#             row,
#             columns["symbol"]
#         )

#         name = _cell(
#             row,
#             columns["name"]
#         )

#         # Skip empty trailing rows.
#         if not symbol and not name:
#             continue

#         row_errors = []

#         if not symbol:
#             row_errors.append(
#                 (
#                     f"Sheet '{sheet_name}', "
#                     f"row {spreadsheet_row_number}: "
#                     "Symbol No. is required."
#                 )
#             )

#         if not name:
#             row_errors.append(
#                 (
#                     f"Sheet '{sheet_name}', "
#                     f"row {spreadsheet_row_number}: "
#                     "Student name is required."
#                 )
#             )

#         # -------------------------------------------------
#         # Class
#         # -------------------------------------------------

#         if columns["class"] is not None:
#             student_class = _cell(
#                 row,
#                 columns["class"]
#             )
#         else:
#             student_class = student_class_from_sheet

#         if not student_class:
#             row_errors.append(
#                 (
#                     f"Sheet '{sheet_name}', "
#                     f"row {spreadsheet_row_number}: "
#                     "Class could not be determined."
#                 )
#             )

#         # -------------------------------------------------
#         # Faculty / Section
#         # -------------------------------------------------

#         faculty = _cell(
#             row,
#             columns["faculty"]
#         )

#         section = _cell(
#             row,
#             columns["section"]
#         )

#         # NOTE:
#         # We do NOT reject the row when both are blank.
#         #
#         # Your class 9 and 10 Excel sheets don't have a
#         # section/faculty column in the same way as lower
#         # classes.

#         # -------------------------------------------------
#         # Overall GPA
#         # -------------------------------------------------

#         overall_gpa = ""

#         if columns["gpa"] is not None:
#             overall_gpa = _cell(
#                 row,
#                 columns["gpa"]
#             )

#         # -------------------------------------------------
#         # Subjects
#         # -------------------------------------------------

#         subject_values = []

#         for subject in subjects:

#             marks = _cell(
#                 row,
#                 subject["marks"]
#             )

#             grade = _cell(
#                 row,
#                 subject["grade"]
#             )

#             gpa = _cell(
#                 row,
#                 subject["gpa"]
#             )

#             # -------------------------------------------------
#             # Determine actual subject name
#             # -------------------------------------------------

#             subject_name = subject["name"]

#             # For optional subjects, the actual selected
#             # subject can be inside the student's row.
#             if "name_from_row" in subject:

#                 selected_name = _cell(
#                     row,
#                     subject["name_from_row"]
#                 )

#                 if selected_name:
#                     subject_name = selected_name

#             # Ignore completely empty subjects.
#             if not marks and not grade and not gpa:
#                 continue

#             subject_values.append({
#                 "subject_name": subject_name,

#                 # IMPORTANT:
#                 # These are DIRECT Excel values.
#                 "obtained_marks": marks,
#                 "grade": grade,
#                 "gpa": gpa,

#                 "theory_marks": "",
#                 "practical_marks": "",

#                 # The actual Excel file does not provide
#                 # full/pass marks in this ledger structure.
#                 "full_marks": "",
#                 "pass_marks": "",
#             })

#         # -------------------------------------------------
#         # Duplicate symbols inside the same sheet
#         # -------------------------------------------------

#         if row_errors:
#             errors.extend(row_errors)
#             continue

#         parsed_rows.append({
#             "academic_year": academic_year,
#             "exam_name": exam_name,

#             "student_class": student_class,

#             "faculty": faculty,
#             "section": section,

#             "symbol_no": symbol,
#             "student_name": name,

#             # Directly imported from Excel.
#             "gpa": overall_gpa,

#             "subjects": subject_values,
#         })

#     return parsed_rows, errors


# # ---------------------------------------------------------
# # Main import function
# # ---------------------------------------------------------

# def import_excel_file(
#     uploaded_file,
#     academic_year,
#     exam_name,
# ):
#     """
#     Import ALL sheets from the Excel workbook.

#     No grade calculation.
#     No GPA calculation.
#     No total calculation.

#     Excel is the source of truth.

#     Every value is imported as it exists in Excel.
#     """

#     sheets = _read_workbook(
#         uploaded_file
#     )

#     all_rows = []
#     errors = []

#     # -----------------------------------------------------
#     # Process every sheet
#     # -----------------------------------------------------

#     for sheet_name, rows in sheets:

#         # Ignore completely empty sheets.
#         if not any(
#             any(
#                 not is_blank(value)
#                 for value in row
#             )
#             for row in rows
#         ):
#             continue

#         try:

#             parsed_rows, sheet_errors = _parse_sheet(
#                 sheet_name=sheet_name,
#                 rows=rows,
#                 academic_year=academic_year,
#                 exam_name=exam_name,
#             )

#             all_rows.extend(parsed_rows)
#             errors.extend(sheet_errors)

#         except ExcelImportError as exc:

#             errors.extend(exc.errors)

#     # -----------------------------------------------------
#     # Stop if validation failed
#     # -----------------------------------------------------

#     if errors:
#         raise ExcelImportError(errors)

#     if not all_rows:
#         raise ExcelImportError([
#             "No valid student rows found in the workbook."
#         ])

#     # -----------------------------------------------------
#     # Save everything atomically
#     # -----------------------------------------------------

#     created = 0
#     updated = 0

#     with transaction.atomic():

#         for row in all_rows:

#             student, was_created = (
#                 StudentResult.objects.update_or_create(
#                     academic_year=academic_year,
#                     exam_name=exam_name,
#                     student_class=row["student_class"],
#                     faculty=row["faculty"],
#                     symbol_no=row["symbol_no"],

#                     defaults={
#                         "student_name": row["student_name"],
#                         "section": row["section"],

#                         # DIRECT Excel GPA
#                         "gpa": row["gpa"],
#                     },
#                 )
#             )

#             # Replace old subject records when
#             # the same student is uploaded again.
#             student.subjects.all().delete()

#             SubjectMark.objects.bulk_create([
#                 SubjectMark(
#                     result=student,

#                     subject_name=subject["subject_name"],

#                     # DIRECT Excel values
#                     obtained_marks=subject["obtained_marks"],
#                     grade=subject["grade"],
#                     gpa=subject["gpa"],

#                     theory_marks=subject["theory_marks"],
#                     practical_marks=subject["practical_marks"],

#                     full_marks=subject["full_marks"],
#                     pass_marks=subject["pass_marks"],
#                 )
#                 for subject in row["subjects"]
#             ])

#             if was_created:
#                 created += 1
#             else:
#                 updated += 1

#     return {
#         "created": created,
#         "updated": updated,
#         "total": len(all_rows),
#     }


import csv
import io
import re

import openpyxl

from django.db import transaction

from .models import StudentResult, SubjectMark


# ============================================================
# GENERAL HELPERS
# ============================================================

def clean_value(value):
    """
    Convert an Excel value to a string without calculating,
    converting grades, or changing Excel's supplied value.
    """

    if value is None:
        return ""

    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"

    if isinstance(value, float):
        if value.is_integer():
            return str(int(value))

        return str(value).rstrip("0").rstrip(".")

    return str(value).strip()


def is_empty(value):
    return value is None or str(value).strip() == ""


def parse_credit_hours(value):
    """
    Convert an Excel-supplied Credit Hour value to a whole number of
    credit hours, or None when it's missing/not a usable number --
    the caller then leaves SubjectMark.credit_hours at its default (4).
    """

    if is_empty(value):
        return None

    try:
        return int(round(float(value)))
    except (TypeError, ValueError):
        return None


def normalize_header(value):
    if value is None:
        return ""

    return re.sub(
        r"\s+",
        " ",
        str(value).strip().lower()
    )


# ============================================================
# IMPORT ERROR
# ============================================================

class ExcelImportError(Exception):

    def __init__(self, errors):
        self.errors = errors

        super().__init__(
            "; ".join(errors)
        )


# ============================================================
# CLASS DETECTION
# ============================================================

CLASS_RE = re.compile(
    r"class\s*:\s*.*?\(?\s*(\d{1,2})\s*\)?",
    re.IGNORECASE
)


def detect_class(ws):
    """
    Detect class from the Excel sheet.

    Examples:

        CLASS: SIX(6)
        CLASS: SEVEN(7)
        CLASS: EIGHT(8)
        CLASS: NINE(9)
        CLASS: NINE(10)
    """

    for row_number in range(
        1,
        min(ws.max_row, 10) + 1
    ):

        for column_number in range(
            1,
            min(ws.max_column, 10) + 1
        ):

            value = ws.cell(
                row_number,
                column_number
            ).value

            if not value:
                continue

            text = str(value)

            match = CLASS_RE.search(text)

            if match:
                return match.group(1)

    # Fallback: sheet name
    sheet_match = re.search(
        r"\d+",
        str(ws.title)
    )

    if sheet_match:
        return sheet_match.group(0)

    return ""


# ============================================================
# HEADER DETECTION
# ============================================================

def find_header_row(ws):
    """
    Find the row containing Symbol No / StudentName.
    """

    for row_number in range(
        1,
        min(ws.max_row, 15) + 1
    ):

        values = [
            normalize_header(
                ws.cell(
                    row_number,
                    column_number
                ).value
            )

            for column_number in range(
                1,
                ws.max_column + 1
            )
        ]

        has_symbol = any(
            value in {
                "symbol no",
                "symbol no.",
                "symbol number",
                "symbool no",
                "symbol"
            }

            for value in values
        )

        has_name = any(
            value in {
                "studentname",
                "student name",
                "fullname",
                "full name",
                "name"
            }

            for value in values
        )

        if has_symbol and has_name:
            return row_number

    return None


# ============================================================
# SPECIAL COLUMNS
# ============================================================

SPECIAL_HEADERS = {
    "gpa",
    "ng",
    "attend",
    "attedn",
    "sec",
    "section",
    "symbol no",
    "symbol no.",
    "symbol number",
    "symbool no",
    "symbol",
    "sn",
    "studentname",
    "student name",
    "fullname",
    "full name",
    "name",
    "class",
    "faculty",
    "stream",
}


# A subject's Credit Hour column is optional -- most Excel ledgers don't
# have one at all, in which case SubjectMark.credit_hours simply keeps its
# model default (4). When a sheet DOES carry one of these headers right
# after a subject's marks/grade/gpa columns, its value is used instead.
CREDIT_HEADERS = {
    "credit",
    "credit hour",
    "credit hours",
    "credit hr",
    "credit hrs",
    "ch",
    "cr",
    "cr.",
    "cr hr",
    "cr hrs",
}


# Same idea for a subject's Compulsory/Optional Type column -- optional,
# and attached to the subject group right before it when present.
TYPE_HEADERS = {
    "type",
    "subject type",
    "category",
}

OPTIONAL_TYPE_VALUES = {
    "optional",
    "opt",
    "opt.",
    "o",
}

COMPULSORY_TYPE_VALUES = {
    "compulsory",
    "comp",
    "comp.",
    "c",
    "mandatory",
}


def infer_subject_type(header_text):
    """
    When Excel doesn't have an explicit Type column, fall back to what
    the subject's own header already implies -- ledgers label their
    optional-subject groups "OPT.I", "OPT.II", etc.
    """

    normalized = normalize_header(header_text)

    if normalized.startswith("opt"):
        return "Optional"

    return "Compulsory"


def normalize_subject_type(raw_value, header_text):
    """
    Turn a Type cell's raw text into "Optional"/"Compulsory". Falls back
    to infer_subject_type() when the cell is blank or unrecognized.
    """

    normalized = normalize_header(raw_value)

    if normalized in OPTIONAL_TYPE_VALUES:
        return "Optional"

    if normalized in COMPULSORY_TYPE_VALUES:
        return "Compulsory"

    return infer_subject_type(header_text)


# ============================================================
# FIND MERGED RANGE
# ============================================================

def merged_range_for_column(ws, row_number, column_number):
    """
    Return the merged range beginning at this column.
    """

    for merged_range in ws.merged_cells.ranges:

        if (
            merged_range.min_row <= row_number
            <= merged_range.max_row
            and
            merged_range.min_col == column_number
        ):
            return merged_range

    return None


# ============================================================
# SUBJECT GROUP DISCOVERY
# ============================================================

def discover_subject_groups(ws, header_row, overall_gpa_column):
    """
    Discover the subject groups from the actual Excel layout.

    Supported structures:

        Subject:
            obtained | grade | gpa

        Optional subject:
            subject-name | obtained | grade | gpa

        Practical/elective:
            obtained | grade
    """

    groups = []

    column = 4  # Subjects start after SN, Name, Symbol

    stop_column = (
        overall_gpa_column
        if overall_gpa_column
        else ws.max_column + 1
    )

    # Some sheets (e.g. Class 10's "OPT.I") put the student's actual
    # chosen subject name in its own blank-header column immediately
    # BEFORE the merged Optional group, instead of inside it. This
    # tracks that column across one loop iteration so it can be
    # attached to the optional group that follows it.
    pending_name_col = None

    while column < stop_column:

        header_value = ws.cell(
            header_row,
            column
        ).value

        header = normalize_header(
            header_value
        )

        name_col = pending_name_col
        pending_name_col = None

        # Empty header
        if not header:

            if name_col is None:

                next_header = ""

                if column + 1 < stop_column:
                    next_header = normalize_header(
                        ws.cell(
                            header_row,
                            column + 1
                        ).value
                    )

                if next_header.startswith("opt"):
                    pending_name_col = column

            column += 1
            continue

        # Special columns
        if header in SPECIAL_HEADERS:
            column += 1
            continue

        # ----------------------------------------------------
        # OPTIONAL CREDIT HOUR COLUMN
        #
        # Not part of the standard layout -- only present when a
        # sheet explicitly adds one after a subject's own columns.
        # Attach it to the subject group just discovered instead of
        # treating it as a new subject.
        # ----------------------------------------------------

        if header in CREDIT_HEADERS:
            if groups:
                groups[-1]["credit_col"] = column
            column += 1
            continue

        # ----------------------------------------------------
        # OPTIONAL TYPE COLUMN (Compulsory / Optional)
        #
        # Same treatment as the Credit Hour column above.
        # ----------------------------------------------------

        if header in TYPE_HEADERS:
            if groups:
                groups[-1]["type_col"] = column
            column += 1
            continue

        # ----------------------------------------------------
        # MERGED SUBJECT
        # ----------------------------------------------------

        merged = merged_range_for_column(
            ws,
            header_row,
            column
        )

        if merged:

            end_column = min(
                merged.max_col,
                stop_column - 1
            )

            groups.append({
                "header": str(header_value).strip(),
                "start": column,
                "end": end_column,
                "name_col": name_col,
            })

            column = end_column + 1

            continue

        # ----------------------------------------------------
        # NON-MERGED REPEATED HEADER
        #
        # Example:
        #
        # CRM | CRM
        # DBMS | DBMS
        #
        # This means:
        #
        # obtained | grade
        # ----------------------------------------------------

        next_header = ""

        if column + 1 < stop_column:
            next_header = normalize_header(
                ws.cell(
                    header_row,
                    column + 1
                ).value
            )

        if next_header == header:

            groups.append({
                "header": str(header_value).strip(),
                "start": column,
                "end": column + 1,
                "name_col": name_col,
            })

            column += 2

            continue

        # ----------------------------------------------------
        # HEADER + TWO EMPTY CELLS
        #
        # Standard:
        #
        # Subject | blank | blank
        #
        # obtained | grade | gpa
        # ----------------------------------------------------

        second_header = ""

        third_header = ""

        if column + 1 < stop_column:
            second_header = normalize_header(
                ws.cell(
                    header_row,
                    column + 1
                ).value
            )

        if column + 2 < stop_column:
            third_header = normalize_header(
                ws.cell(
                    header_row,
                    column + 2
                ).value
            )

        if not second_header and not third_header:

            groups.append({
                "header": str(header_value).strip(),
                "start": column,
                "end": column + 2,
                "name_col": name_col,
            })

            column += 3

            continue

        # ----------------------------------------------------
        # FALLBACK SINGLE COLUMN
        # ----------------------------------------------------

        groups.append({
            "header": str(header_value).strip(),
            "start": column,
            "end": column,
            "name_col": name_col,
        })

        column += 1

    return groups


# ============================================================
# STUDENT ROW DETECTION
# ============================================================

def looks_like_student_row(
    ws,
    row_number,
    symbol_column,
    name_column
):
    """
    A real student row must have both:
        - symbol number
        - student name

    Summary rows such as:

        A+
        A
        B+
        NG
        ABS
        PASS
        %

    do not have these fields and are ignored.
    """

    symbol = ws.cell(
        row_number,
        symbol_column
    ).value

    name = ws.cell(
        row_number,
        name_column
    ).value

    return (
        not is_empty(symbol)
        and
        not is_empty(name)
    )


# ============================================================
# SUBJECT VALUE EXTRACTION
# ============================================================

def extract_subject_value(
    ws,
    row_number,
    group
):
    """
    Read values directly from Excel.

    Absolutely NO calculation is performed.
    """

    start = group["start"]
    end = group["end"]

    header = group["header"]

    width = end - start + 1

    # --------------------------------------------------------
    # 4 COLUMN SUBJECT
    #
    # Example Class 9:
    #
    # OPT.I | obtained | grade | gpa
    #
    # Actual row:
    #
    # OPT.I. ECO | 30 | C | 2
    #
    # The first cell contains the actual optional subject name.
    # --------------------------------------------------------

    if width == 4:

        dynamic_name = clean_value(
            ws.cell(
                row_number,
                start
            ).value
        )

        if dynamic_name and not re.match(
            r"^[0-9.]+$",
            dynamic_name
        ):
            subject_name = dynamic_name
        else:
            subject_name = header

        obtained = clean_value(
            ws.cell(
                row_number,
                start + 1
            ).value
        )

        grade = clean_value(
            ws.cell(
                row_number,
                start + 2
            ).value
        )

        gpa = clean_value(
            ws.cell(
                row_number,
                start + 3
            ).value
        )

    # --------------------------------------------------------
    # 3 COLUMN SUBJECT
    #
    # obtained | grade | gpa
    # --------------------------------------------------------

    elif width >= 3:

        subject_name = header

        obtained = clean_value(
            ws.cell(
                row_number,
                start
            ).value
        )

        grade = clean_value(
            ws.cell(
                row_number,
                start + 1
            ).value
        )

        gpa = clean_value(
            ws.cell(
                row_number,
                start + 2
            ).value
        )

    # --------------------------------------------------------
    # 2 COLUMN SUBJECT
    #
    # obtained | grade
    # --------------------------------------------------------

    elif width == 2:

        subject_name = header

        obtained = clean_value(
            ws.cell(
                row_number,
                start
            ).value
        )

        grade = clean_value(
            ws.cell(
                row_number,
                start + 1
            ).value
        )

        gpa = ""

    # --------------------------------------------------------
    # SINGLE COLUMN
    # --------------------------------------------------------

    else:

        subject_name = header

        obtained = clean_value(
            ws.cell(
                row_number,
                start
            ).value
        )

        grade = ""
        gpa = ""

    # --------------------------------------------------------
    # Dynamic subject name from a separate name column
    #
    # Some sheets (e.g. Class 10's "OPT.I") write the student's
    # actual chosen subject in its own column just before the
    # merged group, rather than inside it (see "name_col" in
    # discover_subject_groups). When present and it holds real
    # text, it replaces the generic group header as the subject
    # name -- exactly like the width==4 case above already does
    # when the name lives inside the group itself.
    # --------------------------------------------------------

    name_col = group.get("name_col")

    if name_col:

        dynamic_name = clean_value(
            ws.cell(
                row_number,
                name_col
            ).value
        )

        if dynamic_name and not re.match(
            r"^[0-9.]+$",
            dynamic_name
        ):
            subject_name = dynamic_name

    # --------------------------------------------------------
    # Ignore subject if completely empty
    # --------------------------------------------------------

    if (
        not obtained
        and not grade
        and not gpa
    ):
        return None

    # --------------------------------------------------------
    # Credit Hour (optional)
    #
    # Only present when the sheet has a dedicated Credit Hour
    # column for this subject (see CREDIT_HEADERS). When absent,
    # "credit_hours" is left out entirely and SubjectMark falls
    # back to its own model default (4).
    # --------------------------------------------------------

    credit_hours = ""

    credit_col = group.get("credit_col")

    if credit_col:
        credit_hours = clean_value(
            ws.cell(
                row_number,
                credit_col
            ).value
        )

    # --------------------------------------------------------
    # Type: Compulsory / Optional (optional column)
    #
    # Uses an explicit Type column when the sheet has one (see
    # TYPE_HEADERS); otherwise it's inferred from the subject's own
    # header (an "OPT.I"/"OPT.II" group is clearly optional).
    # --------------------------------------------------------

    type_col = group.get("type_col")

    if type_col:
        raw_type = clean_value(
            ws.cell(
                row_number,
                type_col
            ).value
        )
        subject_type = normalize_subject_type(raw_type, header)
    else:
        subject_type = infer_subject_type(header)

    return {
        "subject_name": subject_name,
        "obtained_marks": obtained,
        "grade": grade,
        "gpa": gpa,
        "credit_hours": credit_hours,
        "subject_type": subject_type,

        # These are intentionally blank.
        # No theory/practical calculation.

    }


# ============================================================
# PROCESS ONE SHEET
# ============================================================

def parse_sheet(
    ws,
    academic_year,
    exam_name
):
    """
    Parse one class sheet.
    """

    errors = []

    header_row = find_header_row(ws)

    if header_row is None:

        errors.append(
            f"Sheet '{ws.title}': Could not find the student header row."
        )

        return [], errors

    # --------------------------------------------------------
    # Locate important columns
    # --------------------------------------------------------

    symbol_column = None
    name_column = None
    class_column = None
    section_column = None
    faculty_column = None
    overall_gpa_column = None
    ng_column = None

    for column in range(
        1,
        ws.max_column + 1
    ):

        header = normalize_header(
            ws.cell(
                header_row,
                column
            ).value
        )

        if header in {
            "symbol no",
            "symbol no.",
            "symbol number",
            "symbool no",
            "symbol",
        }:
            if symbol_column is None:
                symbol_column = column

        elif header in {
            "studentname",
            "student name",
            "fullname",
            "full name",
            "name",
        }:
            if name_column is None:
                name_column = column

        elif header == "class":
            if class_column is None:
                class_column = column

        elif header in {
            "sec",
            "section",
            "attedn",
            "attend",
        }:
            if section_column is None:
                section_column = column

        elif header in {
            "faculty",
            "stream",
        }:
            if faculty_column is None:
                faculty_column = column

        elif header == "gpa":
            if overall_gpa_column is None:
                overall_gpa_column = column

        elif header == "ng":
            if ng_column is None:
                ng_column = column

    # --------------------------------------------------------
    # Class
    #
    # A sheet's own "Class" column (per-row) takes priority when
    # present -- this is what lets one sheet hold students from
    # several different classes. When there's no such column (the
    # common case, e.g. classes 6-10's one-class-per-sheet ledgers),
    # fall back to the sheet-wide "CLASS: ...(N)" banner / tab name
    # detected by detect_class(), same as before.
    # --------------------------------------------------------

    sheet_class = detect_class(ws)

    if class_column is None and not sheet_class:

        errors.append(
            f"Sheet '{ws.title}': Could not determine class."
        )

        return [], errors

    if symbol_column is None:

        errors.append(
            f"Sheet '{ws.title}': Symbol No column not found."
        )

        return [], errors

    if name_column is None:

        errors.append(
            f"Sheet '{ws.title}': Student Name column not found."
        )

        return [], errors

    # --------------------------------------------------------
    # Find subject groups
    # --------------------------------------------------------

    subject_groups = discover_subject_groups(
        ws,
        header_row,
        overall_gpa_column
    )

    if not subject_groups:

        errors.append(
            f"Sheet '{ws.title}': No subject columns found."
        )

        return [], errors

    parsed_students = []

    # --------------------------------------------------------
    # Process rows
    # --------------------------------------------------------

    for row_number in range(
        header_row + 1,
        ws.max_row + 1
    ):

        # ----------------------------------------------------
        # IMPORTANT:
        #
        # Ignore rows that aren't student rows.
        #
        # This eliminates the exact problem:
        #
        # row 162
        # row 163
        # row 164 A+
        # row 165 A
        # ...
        # ----------------------------------------------------

        if not looks_like_student_row(
            ws,
            row_number,
            symbol_column,
            name_column
        ):
            continue

        symbol_no = clean_value(
            ws.cell(
                row_number,
                symbol_column
            ).value
        )

        student_name = clean_value(
            ws.cell(
                row_number,
                name_column
            ).value
        )

        # ----------------------------------------------------
        # Class
        #
        # Prefer this row's own Class cell when the sheet has a
        # Class column; fall back to the sheet-wide class for rows
        # that leave it blank, and skip the row if neither is set.
        # ----------------------------------------------------

        student_class = ""

        if class_column:

            student_class = clean_value(
                ws.cell(
                    row_number,
                    class_column
                ).value
            )

        if not student_class:
            student_class = sheet_class

        if not student_class:

            errors.append(
                f"Sheet '{ws.title}', row {row_number}: "
                "Class could not be determined."
            )

            continue

        # ----------------------------------------------------
        # Section
        # ----------------------------------------------------

        section = ""

        if section_column:

            section = clean_value(
                ws.cell(
                    row_number,
                    section_column
                ).value
            )

        # ----------------------------------------------------
        # Faculty
        # ----------------------------------------------------

        faculty = ""

        if faculty_column:

            faculty = clean_value(
                ws.cell(
                    row_number,
                    faculty_column
                ).value
            )

        # ----------------------------------------------------
        # Overall GPA
        #
        # DIRECTLY FROM EXCEL.
        #
        # No calculation.
        # ----------------------------------------------------

        overall_gpa = ""

        if overall_gpa_column:

            overall_gpa = clean_value(
                ws.cell(
                    row_number,
                    overall_gpa_column
                ).value
            )

        # ----------------------------------------------------
        # NG count (number of failed subjects)
        #
        # DIRECTLY FROM EXCEL's own "NG" column, when the sheet
        # has one. Result status (PASS/NG) is derived from this
        # count later -- no grade is re-evaluated by Django.
        # ----------------------------------------------------

        ng_count = ""

        if ng_column:

            ng_count = clean_value(
                ws.cell(
                    row_number,
                    ng_column
                ).value
            )

        # ----------------------------------------------------
        # Subjects
        # ----------------------------------------------------

        subjects = []

        for group in subject_groups:

            subject = extract_subject_value(
                ws,
                row_number,
                group
            )

            if subject is None:
                continue

            subjects.append(
                subject
            )

        # ----------------------------------------------------
        # Save parsed student
        # ----------------------------------------------------

        parsed_students.append({

            "sheet": ws.title,

            "excel_row": row_number,

            "academic_year": academic_year,

            "exam_name": exam_name,

            "student_class": student_class,

            "faculty": faculty,

            "section": section,

            "symbol_no": symbol_no,

            "student_name": student_name,

            "gpa": overall_gpa,

            "ng_count": ng_count,

            "subjects": subjects,
        })

    return parsed_students, errors


# ============================================================
# MAIN IMPORT FUNCTION
# ============================================================

def import_excel_file(
    uploaded_file,
    academic_year,
    exam_name
):
    """
    Import the actual Durgalaxmi Excel format.

    IMPORTANT:

        This function NEVER calculates:

        - marks
        - percentage
        - grade
        - GPA
        - theory + practical
        - total

    Everything is taken directly from Excel.
    """

    file_name = uploaded_file.name.lower()

    if not (
        file_name.endswith(".xlsx")
        or file_name.endswith(".xlsm")
    ):

        raise ExcelImportError([
            "Please upload an .xlsx or .xlsm Excel file."
        ])

    try:

        # data_only=True is intentional.
        #
        # If Excel contains formulas, openpyxl receives
        # the cached/displayed result instead of the formula.
        wb = openpyxl.load_workbook(
            uploaded_file,
            data_only=True
        )

    except Exception as exc:

        raise ExcelImportError([
            f"Could not read '{uploaded_file.name}': {exc}"
        ])

    if not wb.sheetnames:

        raise ExcelImportError([
            "The Excel file contains no sheets."
        ])

    all_students = []
    all_errors = []

    # ========================================================
    # PROCESS EVERY SHEET
    # ========================================================

    for sheet_name in wb.sheetnames:

        ws = wb[sheet_name]

        students, errors = parse_sheet(
            ws,
            academic_year,
            exam_name
        )

        all_students.extend(
            students
        )

        all_errors.extend(
            errors
        )

    # ========================================================
    # VALIDATE
    # ========================================================

    if all_errors:

        raise ExcelImportError(
            all_errors
        )

    if not all_students:

        raise ExcelImportError([
            "No student rows were found in the Excel file."
        ])

    # ========================================================
    # CHECK DUPLICATES
    # ========================================================

    seen = set()

    duplicate_errors = []

    for student in all_students:

        key = (
            student["academic_year"],
            student["exam_name"],
            student["student_class"],
            student["faculty"],
            student["symbol_no"].lower(),
        )

        if key in seen:

            duplicate_errors.append(
                (
                    f"Sheet '{student['sheet']}', "
                    f"row {student['excel_row']}: "
                    f"Duplicate Symbol No. "
                    f"{student['symbol_no']} "
                    f"for class {student['student_class']}."
                )
            )

        else:

            seen.add(key)

    if duplicate_errors:

        raise ExcelImportError(
            duplicate_errors
        )

    # ========================================================
    # DATABASE SAVE
    # ========================================================

    created = 0
    updated = 0

    with transaction.atomic():

        for student in all_students:

            obj, was_created = (
                StudentResult.objects.update_or_create(

                    academic_year=student[
                        "academic_year"
                    ],

                    exam_name=student[
                        "exam_name"
                    ],

                    student_class=student[
                        "student_class"
                    ],

                    faculty=student[
                        "faculty"
                    ],

                    symbol_no=student[
                        "symbol_no"
                    ],

                    defaults={

                        "student_name": student[
                            "student_name"
                        ],

                        "section": student[
                            "section"
                        ],

                        # DIRECT FROM EXCEL
                        "gpa": student[
                            "gpa"
                        ],

                        # DIRECT FROM EXCEL's own "NG" column
                        "ng_count": student[
                            "ng_count"
                        ],
                    },
                )
            )

            # Remove old subject records
            obj.subjects.all().delete()

            subject_objects = []

            for subject in student["subjects"]:

                # Credit Hour is optional in Excel. When the sheet
                # provided a usable value, use it; otherwise omit the
                # kwarg entirely so SubjectMark.credit_hours falls
                # back to its model default (4).
                subject_kwargs = {}

                credit_hours = parse_credit_hours(
                    subject.get("credit_hours")
                )

                if credit_hours is not None:
                    subject_kwargs["credit_hours"] = credit_hours

                subject_objects.append(
                    SubjectMark(

                        result=obj,

                        subject_name=subject[
                            "subject_name"
                        ],

                        # DIRECT FROM EXCEL
                        obtained_marks=subject[
                            "obtained_marks"
                        ],

                        # DIRECT FROM EXCEL
                        grade=subject[
                            "grade"
                        ],

                        # DIRECT FROM EXCEL
                        gpa=subject[
                            "gpa"
                        ],

                        # Explicit Type column when present,
                        # otherwise inferred from the subject's
                        # own header (e.g. "OPT.I" -> Optional).
                        subject_type=subject[
                            "subject_type"
                        ],

                        # DIRECT FROM EXCEL when present,
                        # otherwise the model default (4).
                        **subject_kwargs,

                        # theory_marks=subject[
                        #     "theory_marks"
                        # ],

                        # practical_marks=subject[
                        #     "practical_marks"
                        # ],

                        # full_marks=subject[
                        #     "full_marks"
                        # ],

                        # pass_marks=subject[
                        #     "pass_marks"
                        # ],
                    )
                )

            if subject_objects:

                SubjectMark.objects.bulk_create(
                    subject_objects
                )

            if was_created:
                created += 1
            else:
                updated += 1

    return {
        "created": created,
        "updated": updated,
        "total": len(all_students),
    }

