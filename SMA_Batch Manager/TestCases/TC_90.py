import time

from p3270 import P3270Client

from .utils import add_heading
from .Login import Login


def test_case_90(client: P3270Client, username, password):

    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_Report_90.html"
        add_heading(
            file_path,
            "TC090_SMABatchManager_By Batch Number_ Starting and Ending batch number",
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
        client.sendKeys("2")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select Dates for report
        client.sendEnter()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Start Batch
        client.sendText("179315")
        time.sleep(0.5)
        client.sendTab()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # End Batch
        client.sendText("179321")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Process Report
        client.sendEnter()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Print Page
        client.sendKeys("p")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Print Report
        client.sendKeys("r")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        print("<-------------------Test Case 90 executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
