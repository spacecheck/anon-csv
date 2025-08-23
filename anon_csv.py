import pandas as pd
import argparse
import os

def replace_names(row):
    if pd.isna(row['Patientenname']) or pd.isna(row['text']):
        return row['text']
    words = str(row['Patientenname']).split()
    text = row['text']
    for word in words:
        # Use word boundaries to avoid partial matches
        text = pd.Series(text).str.replace(rf'\b{word}\b', "NAME", regex=True).iloc[0]
    return text

# Function to check if any sub-name is still present in the text
def name_in_text(row):
    if pd.isna(row['Patientenname']) or pd.isna(row['text']):
        return False
    words = str(row['Patientenname']).split()
    text = row['text']
    for word in words:
        if pd.Series(text).str.contains(rf'\b{word}\b', regex=True).iloc[0]:
            return True
    return False

import re

def replace_dates(text):
    # Replace all DD.MM.YYYY dates with 01.01.YYYY, preserving the year
    def repl(match):
        year = match.group(3)
        return f"01.01.{year}"
    return re.sub(r'(\d{2})\.(\d{2})\.(\d{4})', repl, text)

def main():
    parser = argparse.ArgumentParser(description="Anonymize CSV file")
    parser.add_argument('--input', type=str, default="Export_Volltextsuche.csv", help="Input CSV file")
    parser.add_argument('--output', type=str, default="Export_Volltextsuche_anonymized.csv", help="Output CSV file")
    args = parser.parse_args()

    # Check if input file exists
    if not os.path.isfile(args.input):
        print(f"Error: Input file '{args.input}' does not exist.")
        return

    # cant use utf-8, need 32 big endian
    data = pd.read_csv(args.input, encoding='utf-32-be')

    # modify text column, remove all text before first occurrence of Patient
    data['text'] = data['text'].str.replace(r'^.*?Überweisung\ des\ o\.g\.\ Patienten\.\ ', '', regex=True)
    data['text'] = data['text'].str.replace(r'^.*?Überweisung\ der\ o\.g\.\ Patientin\.\ ', '', regex=True)
    data['text'] = data['text'].str.replace(r'^.*?Ihre\ Untersuchung\ in\ unserem\ Haus\.\ ', '', regex=True)
    


    # Replace dates in text column
    data['text'] = data['text'].apply(replace_dates)

    data['text'] = data.apply(replace_names, axis=1)

    # Add new column indicating if any sub-name is still present in text
    #data['name_in_text'] = data.apply(name_in_text, axis=1)

    # drop unnecessary columns
    data = data.drop(columns=['Datum','Patientenname','Quelle','pa_id','an_id'])

    # write
    data.to_csv(args.output, index=False)

if __name__ == "__main__":
    main()
