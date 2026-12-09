import time
from django.test import client
from p3270 import P3270Client

from .utils import add_heading
from .Login import Login


def test_case_78(client: P3270Client, username, password):

    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_Report_78.html"
        add_heading(
            file_path,
            "TC078_SMABatchManager_General Batch Review_By Print Status_Printed",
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

        # Select By Print Status
        client.sendTab()
        time.sleep(0.5)
        client.sendTab()
        time.sleep(3)
        client.saveScreen(file_path, dataType="txt")

        # Select by print status (Printed)
        if "Not Printed - Future effective dates" in client.getScreen():
            client.sendPF(12)
            time.sleep(1)
            client.sendTab()
            time.sleep(0.5)
            client.sendTab()
            time.sleep(0.5)
            client.sendTab()
            time.sleep(2)
            client.saveScreen(file_path, dataType="txt")
        else:
            client.sendPF(12)
            time.sleep(1)
            client.sendTab()
            time.sleep(0.5)
            client.sendTab()
            time.sleep(2)
            client.saveScreen(file_path, dataType="txt")

        # Process
        client.sendPF(12)
        time.sleep(2)
        client.saveScreen(file_path, dataType="txt")

        print("<-------------------Test Case 78 executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
