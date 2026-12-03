import time
from p3270 import P3270Client

from .utils import add_heading
from .Login import Login


def test_case_54(client: P3270Client, username, password):

    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_Report_54.html"
        add_heading(
            file_path,
            "TC054_SMABatchManager_General Batch Review_By Effective Date_F3 Exit",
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
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # Process
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        # F3 Exit
        client.sendPF(3)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        print("<-------------------Test Case 54 executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
