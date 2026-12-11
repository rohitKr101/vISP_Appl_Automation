import time
from datetime import datetime

from p3270 import P3270Client

from .utils import add_heading
from .Login import Login


def test_case_88(client: P3270Client, username, password):

    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_Report_88.html"
        add_heading(
            file_path,
            "TC088_SMABatchManager_Price Change Report_By Date Range_Print Page and Report",
        )
        LOGIN = Login(client, username, password)
        LOGIN.login()
        client.sendText("sudo /bin/su - g06946cp1")
        client.sendEnter()
        time.sleep(2)

        # Select Shelf Management Systems
        client.sendKeys("s")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        client.sendEnter()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select Store Batch Manager
        client.sendEnter()
        time.sleep(1)
        client.sendKeys("p")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select Price Change Report
        client.sendEnter()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select By Current Date
        client.sendKeys("1")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select Dates for report
        client.sendEnter()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Process date range
        start_date = "12/08/2026"
        end_date = "12/10/2026"
        client.sendText(start_date)
        time.sleep(2)
        client.sendText(end_date)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Process Selection
        client.sendEnter()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Price Change Report
        while True:
            if f"Dates {start_date} thru {end_date}" in client.getScreen():
                break
            time.sleep(1)
        client.saveScreen(file_path, dataType="txt")

        # Print Page
        client.sendKeys("p")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Print Report
        client.sendKeys("r")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        print("<-------------------Test Case 88 executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
