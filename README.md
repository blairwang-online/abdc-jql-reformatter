# abdc-jql-reformatter

## Rationale

Once every few years, the **Australian Business Deans Council (ABDC)** publishes its **Journal Quality List (JQL)**. This is a list of academic journals according to its rank:

- A* ("A star") - top tier ⭐️
- A
- B
- C

The list is very important for helping Business School academics (research fellows, teaching & research lecturers, professors, PhD students) understand how a particular journal is perceived in their profession. In particular, there is often great reward in publishing in A and A* journals.

The ABDC officially publishes their list as an Excel workbook on their website: see https://abdc.edu.au/abdc-journal-quality-list/ and refer to the _"ABDC Journal Quality List (xls file, includes 2025, 2019, 2016, 2013 and 2010 lists: see corresponding sheets)"_ in the Downloads section. This format is quite useful but what could be even more useful is the same information in some other formats:

1. A single web page format, which can be bookmarked in a web browser, and quickly searched and filtered.
2. A CSV file, for use in other applications.

## Usage

1. Download the ABDC list as an Excel file using the [ABDC website](https://abdc.edu.au/abdc-journal-quality-list/). Make a note of the path ("address") of where you saved it. For example, on macOS and Linux, in the default Downloads folder, it might be the following:

    ```
    ~/Downloads/ABDC-JQL-2025-v1-260326.xlsx
    ```

2. Clone this repository to your computer.

3. Use pip to install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

4. Run `program.py` followed by the path to the Excel file as per step 1. For example:

    ```bash
    python3 program.py ~/Downloads/ABDC-JQL-2025-v1-260326.xlsx
    ```

5. You will now be able to view `outputs/ABDC-List.html` and `outputs/ABDC-List.csv`

