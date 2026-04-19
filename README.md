# PF Foto Generate Member Numbers

Generate member numbers from a timestamp column in a CSV file.
This is useful after adding many members to the memberlist at once from the new signups form.
The timestamp column comes from the sheet connected to the signup form.

A number is automatically added in the end of the member number to make all numbers unique.

The format of a member number is
```
YYYYMMDD##
```
where "YYYYMMDD" is the date of signup and "##" is a number added to make sure all member numbers are unique even if multiple people sign up on the same day.
"##" is usually two digits, but it technically doesn't matter if it's one or two digits.

## Usage

Run the program:
```sh
./generate_member_numbers.py input_csv timestamp_column output_csv
```
with the positional arguments:
* **input_csv**: Path to the input CSV file containging the timestamp column.
* **timestamp_column**: Name of the timestamp column in the CSV file.
* **output_csv**: Path to the output CSV file with generated member numbers.


Show the help page for the program:
```sh
/generate_member_numbers.py -h
```

## TODO
* Add example of CSV file for better usage illustration.
