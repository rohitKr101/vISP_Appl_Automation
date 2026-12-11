from datetime import datetime
import time


def add_heading(file_name, heading):
    """Add an HTML heading to a file"""
    with open(file_name, "a") as f:
        f.write(
            f"<h2 style='background: rgb(0 0 0 / 88%);border-left: 20px solid #C62828;box-shadow: rgb(202, 201, 201) 0px 2px 10px 0px;color: #008000;font-size: 18px;font-weight: 600;line-height: 1.7em;padding: 10px;text-align: center;user-select: none;border-radius: 10px;'>{heading}</h2>\n"
        )


def fetch_ExpectedDate(client, file_path, expected_date=None):
    # Use provided date or default to current date
    if expected_date is None:
        expected_date = datetime.today().strftime(
            "%m/%d/%Y"
        )  # Default to current date in mm/dd/yyyy format

    # Convert date into required format
    if isinstance(expected_date, str):
        expected_date = datetime.strptime(expected_date, "%m/%d/%Y")

    # IST date and time
    mmdate, dddate, yydate = expected_date.strftime("%m/%d/%Y").split("/")

    print(f"Expected Date: {mmdate}/{dddate}/{yydate}")

    def search_batch():
        screen = client.getScreen()
        rows = screen.splitlines()

        for row in range(6, 16):

            if row >= len(rows):
                break  # Prevent index out of range error

            line = rows[row - 1]

            month = line[15:17].strip()  # Columns 16-17
            day = line[18:20].strip()  # Columns 19-20
            year = line[21:25].strip()  # Columns 22-25

            # Change the condition to match the expected date format
            if month == mmdate and day == dddate and year == yydate:
                tgt_row = row
                bch_count = line[32:35].strip()  # Columns 33-35
                print(f"Date Found: {month}/{day}/{year}")
                return tgt_row, bch_count

        return None, None  # Return None if no match is found

    # Maximum number of screens to search
    max_screens = 2
    found = False

    for screen_no in range(max_screens):

        print(f"\nSearching screen {screen_no + 1}...")

        row, count = search_batch()
        print(f"Row: {row}, Count: {count}")

        if row is not None:
            found = True
            break

        print(f"Batch not found on screen {screen_no + 1}")

        # Move to the next screen
        if screen_no < max_screens - 1:
            for _ in range(10):
                client.sendTab()
                time.sleep(1)

    if found:

        print(f"\nToday's batch found on row {row}")
        print(f"Number of items = {count}")

        # Move cursor to the target row
        moves = row - 6

        for _ in range(moves):
            client.sendTab()
            time.sleep(1)

        # Open the batch
        client.sendPF("12")
        time.sleep(1)

        print("Batch opened successfully.")

    else:
        print(f"\nToday's batch not found after searching {max_screens} screens.")

    # Save the final screen
    client.saveScreen(file_path, dataType="txt")
