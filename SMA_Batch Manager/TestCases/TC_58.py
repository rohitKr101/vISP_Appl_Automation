import time
from p3270 import P3270Client

from .utils import add_heading, fetch_ExpectedDate
from .Login import Login


def test_case_58(client: P3270Client, username, password):

    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_Report_58.html"
        add_heading(
            file_path,
            "TC058_SMABatchManager_General Batch Review_By Effective Date_Detail Review_Change Print Quantity for all items in a batch",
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
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select General Batch Review
        client.sendEnter()
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select By Effective Date
        # client.moveTo(10, 72)
        # time.sleep(7)
        # client.saveScreen(file_path, dataType="txt")

        client.sendPF(12)
        time.sleep(3)
        client.saveScreen(file_path, dataType="txt")

        # Fetch date and search for the batch
        fetch_ExpectedDate(client, file_path, "18/11/2026")  # DD/MM/YY format

        # Select Date
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select Detail Review
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Change Print Quantity for all items in a batch
        client.sendPF(8)
        time.sleep(1)
        client.sendText("3")
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Process
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        print("<-------------------Test Case 58 executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
