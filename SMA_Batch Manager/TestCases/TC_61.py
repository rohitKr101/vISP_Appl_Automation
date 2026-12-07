import time
from p3270 import P3270Client

from .utils import add_heading, fetch_ExpectedDate
from .Login import Login


def test_case_61(client: P3270Client, username, password):

    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_Report_61.html"
        add_heading(
            file_path,
            "TC061_SMABatchManager_General Batch Review_By Effective Date_Detail Review_View or Edit UOM",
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

        client.sendPF(12)
        time.sleep(3)
        client.saveScreen(file_path, dataType="txt")

        # Fetch date and search for the batch
        fetch_ExpectedDate(client, file_path)  # DD/MM/YY format

        # Select Date
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select Detail Review
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Select View or Edit Item
        client.sendPF(7)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Edit UOM
        client.sendPF(4)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Change UOM
        client.sendPF(2)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Process
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Save/Exit
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Update
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        print("<-------------------Test Case 61 executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
