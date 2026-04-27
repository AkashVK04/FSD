import pandas as pd
from .models import Result

REQUIRED_COLUMNS = {'USN', 'Subject', 'Marks', 'SGPA', 'Category', 'Admission Quota'}

def process_csv(file):
    try:
        df = pd.read_csv(file)
    except Exception as e:
        return False, f"Could not read CSV: {e}", 0

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        return False, f"Missing columns: {', '.join(missing)}", 0

    count = 0
    for _, row in df.iterrows():
        Result.objects.create(
            usn             = str(row['USN']).strip(),
            subject_code    = str(row['Subject']).strip(),
            marks           = float(row['Marks']),
            sgpa            = float(row['SGPA']),
            category        = str(row['Category']).strip(),
            admission_quota = str(row['Admission Quota']).strip(),
        )
        count += 1

    return True, f"Successfully uploaded {count} records.", count
