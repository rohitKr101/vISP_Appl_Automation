import time
from p3270 import P3270Client

from .utils import add_heading, fetch_ExpectedDate
from .Login import Login


def test_case(client: P3270Client, username, password):

    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_Report.html"
        add_heading(
            file_path,
            "testing...",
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

        fetch_ExpectedDate(client, file_path)
        print("<-------------------Test Case executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
