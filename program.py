# Constants - can be updated for future ABDC releases
# (TODO: or we could refactor to support multiple versions?)
ABDCFILE_SKIP_ROWS=7     # as of ABDC List 2025 version
ABDC_COLUMN_RANGE="B:H"  # as of ABDC List 2025 version
OUTPUT_FILE_PATTERN="outputs/ABDC-List.html"

# Imports
import sys
import pandas as pd
import df2tables

# User specifies location of ABDC file (provided separately)
file_location = sys.argv[1]

# Read Excel file and write to CSV
df = pd.read_excel(file_location, skiprows=ABDCFILE_SKIP_ROWS, usecols=ABDC_COLUMN_RANGE)
csv_output_location = OUTPUT_FILE_PATTERN + ".csv"
df.to_csv(csv_output_location)

# Write to webpage
html_output_location = OUTPUT_FILE_PATTERN + ".html"
df2tables.render(
	df,
	to_file=html_output_location,
	title="ABDC List (2025)",
	startfile=False,
)
