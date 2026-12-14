import os
import time

from dotenv import load_dotenv
from p3270 import P3270Client

from TestCases.Login import Login

from TestCases.TC import test_case
from TestCases.TC_02 import test_case_2
from TestCases.TC_03_05 import test_case_3_5
from TestCases.TC_04_06 import test_case_4_6
from TestCases.TC_07_08_10 import test_case_7_8_10
from TestCases.TC_09_11 import test_case_9_11
from TestCases.TC_12 import test_case_12
from TestCases.TC_13 import test_case_13
from TestCases.TC_14 import test_case_14
from TestCases.TC_15 import test_case_15
from TestCases.TC_16 import test_case_16
from TestCases.TC_17 import test_case_17
from TestCases.TC_18 import test_case_18
from TestCases.TC_19 import test_case_19
from TestCases.TC_20 import test_case_20
from TestCases.TC_21 import test_case_21
from TestCases.TC_22 import test_case_22
from TestCases.TC_23 import test_case_23
from TestCases.TC_24 import test_case_24
from TestCases.TC_25 import test_case_25
from TestCases.TC_26 import test_case_26
from TestCases.TC_27 import test_case_27
from TestCases.TC_28 import test_case_28
from TestCases.TC_29_30 import test_case_29_30
from TestCases.TC_31 import test_case_31
from TestCases.TC_32 import test_case_32
from TestCases.TC_33_34 import test_case_33_34
from TestCases.TC_35 import test_case_35
from TestCases.TC_36 import test_case_36
from TestCases.TC_45 import test_case_45
from TestCases.TC_52_53 import test_case_52_53
from TestCases.TC_54 import test_case_54
from TestCases.TC_55 import test_case_55
from TestCases.TC_57 import test_case_57
from TestCases.TC_58 import test_case_58
from TestCases.TC_59 import test_case_59
from TestCases.TC_60 import test_case_60
from TestCases.TC_61 import test_case_61
from TestCases.TC_73 import test_case_73
from TestCases.TC_74 import test_case_74
from TestCases.TC_75 import test_case_75
from TestCases.TC_76 import test_case_76
from TestCases.TC_77 import test_case_77
from TestCases.TC_78 import test_case_78
from TestCases.TC_79 import test_case_79
from TestCases.TC_80 import test_case_80
from TestCases.TC_81 import test_case_81
from TestCases.TC_82 import test_case_82
from TestCases.TC_83 import test_case_83
from TestCases.TC_84 import test_case_84
from TestCases.TC_85 import test_case_85
from TestCases.TC_86 import test_case_86
from TestCases.TC_87 import test_case_87
from TestCases.TC_88 import test_case_88
from TestCases.TC_89 import test_case_89
from TestCases.TC_90 import test_case_90
from TestCases.TC_91 import test_case_91
from TestCases.TC_92 import test_case_92

load_dotenv(
    override=True
)  # load the .env file and override existing system environment variables if they exist

Hostname = os.getenv("HOSTNAME")
Username = os.getenv("USERNAME")
Password = os.getenv("PASSWORD")


def main():
    my_client = P3270Client(hostName=Hostname)

    # test_case(my_client, Username, Password)
    # test_case_2(my_client, Username, Password)
    # test_case_3_5(my_client, Username, Password)
    # test_case_4_6(my_client, Username, Password)
    # test_case_7_8_10(my_client, Username, Password)
    # test_case_9_11(my_client, Username, Password)
    # test_case_12(my_client, Username, Password)
    # test_case_13(my_client, Username, Password)
    # test_case_14(my_client, Username, Password)
    # test_case_15(my_client, Username, Password)
    # test_case_16(my_client, Username, Password)
    # test_case_17(my_client, Username, Password)
    # test_case_18(my_client, Username, Password)
    # test_case_19(my_client, Username, Password)
    # test_case_20(my_client, Username, Password)
    test_case_21(my_client, Username, Password)
    # test_case_22(my_client, Username, Password)
    # test_case_23(my_client, Username, Password)
    # test_case_24(my_client, Username, Password)
    # test_case_25(my_client, Username, Password)
    # test_case_26(my_client, Username, Password)
    # test_case_27(my_client, Username, Password)
    # test_case_28(my_client, Username, Password)
    # test_case_29_30(my_client, Username, Password)
    # test_case_31(my_client, Username, Password)
    # test_case_32(my_client, Username, Password)
    # test_case_33_34(my_client, Username, Password)
    # test_case_35(my_client, Username, Password)
    # test_case_36(my_client, Username, Password)
    # test_case_45(my_client, Username, Password)
    # test_case_52_53(my_client, Username, Password)
    # test_case_54(my_client, Username, Password)
    # test_case_55(my_client, Username, Password)
    # test_case_57(my_client, Username, Password)
    # test_case_58(my_client, Username, Password)
    # test_case_59(my_client, Username, Password)
    # test_case_60(my_client, Username, Password)
    # test_case_61(my_client, Username, Password)
    # test_case_73(my_client, Username, Password)
    # test_case_74(my_client, Username, Password)
    # test_case_75(my_client, Username, Password)
    # test_case_76(my_client, Username, Password)
    # test_case_77(my_client, Username, Password)
    # test_case_78(my_client, Username, Password)
    # test_case_79(my_client, Username, Password)
    # test_case_80(my_client, Username, Password)
    # test_case_81(my_client, Username, Password)
    # test_case_82(my_client, Username, Password)
    # test_case_83(my_client, Username, Password)
    # test_case_84(my_client, Username, Password)
    # test_case_85(my_client, Username, Password)
    # test_case_86(my_client, Username, Password)
    # test_case_87(my_client, Username, Password)
    # test_case_88(my_client, Username, Password)
    # test_case_89(my_client, Username, Password)
    # test_case_90(my_client, Username, Password)
    # test_case_91(my_client, Username, Password)
    # test_case_92(my_client, Username, Password)


if __name__ == "__main__":
    main()
