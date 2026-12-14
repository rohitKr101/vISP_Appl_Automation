# TC 6 : List all applications
import time
from xmlrpc import client

from TestCases.utils import add_heading


def test_case_6(my_client):
    """TC 6 : List all applications"""
    save_path = "Reports/TC6_Report.html"
    add_heading(save_path, "NxtMssg TC 6 : List all applications")

    my_client.sendKeys("l")
    time.sleep(2)

    my_client.saveScreen(save_path, dataType="txt")

    my_client.sendEnter()
    time.sleep(7)

    # for i in range(1, 5):
    i = 1
    while "Permission" in my_client.getScreen():
        my_client.saveScreen(save_path, dataType="txt")

        my_client.sendEnter()
        time.sleep(7)
        i += 1

    print("<---------------TC 06 - PASSED-------------->")
