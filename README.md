# anon_csv

## Setup

```
pip install -r requirements.txt
```

## Run

```
python anon_csv.py
```

## Specify input and output CSV files

You can specify which CSV file to anonymize and the output file name using command line arguments:

```
python anon_csv.py --input your_input.csv --output your_output.csv
```

If not specified, the default input is `Export_Volltextsuche.csv` and the default output is `Export_Volltextsuche_anonymized.csv`.
