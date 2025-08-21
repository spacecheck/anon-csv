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
    
    #data['text'] = data.apply(replace_names, axis=1)

    # drop unnecessary columns
    data = data.drop(columns=['Datum','Patientenname','Quelle','pa_id'])

    # write
    data.to_csv(args.output, index=False)

if __name__ == "__main__":
    main()