#!/usr/bin/env python3

import argparse
import pandas as pd
import datetime

TIMESTAMP_FORMAT = "%d/%m/%Y %H.%M.%S"

def parse_arguments():
    parser = argparse.ArgumentParser(description="Generate member numbers from a timestamp column in a CSV file.")
    parser.add_argument('input_csv', help='Path to the input CSV file containging the timestamp column.')
    parser.add_argument('timestamp_column', help='Name of the timestamp column in the CSV file.')
    parser.add_argument('output_csv', help='Path to the output CSV file with generated member numbers.')
    return parser.parse_args()

def generate_member_numbers(df: pd.DataFrame, timestamp_column: str):
    df['member_number_base'] = df[timestamp_column].apply(lambda timestamp: datetime.datetime.strptime(timestamp, TIMESTAMP_FORMAT).strftime("%Y%m%d"))
    df['member_number'] = df['member_number_base'] + df.groupby('member_number_base').cumcount().add(1).astype(str).str.zfill(2)

def main():
    args = parse_arguments()

    df = pd.read_csv(args.input_csv)
    generate_member_numbers(df, args.timestamp_column)
    df.to_csv(args.output_csv, index=False)

if __name__ == "__main__":
    main()
