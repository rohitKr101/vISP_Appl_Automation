import time
from tqdm import tqdm

from django.test import client
from p3270 import P3270Client

from .utils import add_heading
from .Login import Login


def test_case_35(client: P3270Client, username, password):
    # SMABatchManager__General Batch Review_Store Number and User
    if client.connect():
        print("Mainframe Connection Successful.")
        time.sleep(7)

        file_path = "Reports/TC_35_Report.html"
        add_heading(
            file_path,
            "TC035_SMABatchManager__General Batch Review_Store Number and User",
        )
        LOGIN = Login(client, username, password)
        LOGIN.login()
        client.sendText("sudo /bin/su - g06949cp1")
        client.sendEnter()
        time.sleep(2)
        # Select Shelf Management Systems
        client.sendKeys("s")
        time.sleep(2)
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


        print("<-------------------Test Case 35 executed------------------->")

    else:
        print("Mainframe Connection Failed.")

    client.disconnect()
    print("Mainframe Disconnected.")
