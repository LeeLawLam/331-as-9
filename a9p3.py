#!/usr/bin/env python3

# ---------------------------------------------------------------
#
# CMPUT 331 Student Submission License
# Version 1.0
# Copyright 2026 <<Insert your name here>>
#
# Redistribution is forbidden in all circumstances. Use of this software
# without explicit authorization from the author is prohibited.
#
# This software was produced as a solution for an assignment in the course
# CMPUT 331 - Computational Cryptography at the University of
# Alberta, Canada. This solution is confidential and remains confidential
# after it is submitted for grading.
#
# Copying any part of this solution without including this copyright notice
# is illegal.
#
# If any portion of this software is included in a solution submitted for
# grading at an educational institution, the submitter will be subject to
# the sanctions for plagiarism at that institution.
#
# If this software is found in any public website or public repository, the
# person finding it is kindly requested to immediately report, including
# the URL or other repository locating information, to the following email
# address:
#
#          gkondrak <at> ualberta.ca
#
# ---------------------------------------------------------------

"""
CMPUT 331 Assignment 9 Problem 3 Student Solution 
March 2026 
Author: <Your name here>
"""


from sys import flags
from typing import List


SYMBOLS = "AEIOGNLTSR"


def NSizeHack(blocks: List[int], n: int) -> str:
    """
    Hack RSA knowing block size is 6, e is 3, and that none of the words end in the letter A 
    """
    message = ""
    base = len(SYMBOLS)

    for block in blocks:
        low = 0
        high = n
        blockInt = 0

        while low <= high:
            mid = (low + high) // 2
            cube = mid * mid * mid

            if cube == block:
                blockInt = mid
                break
            elif cube < block:
                low = mid + 1
            else:
                high = mid - 1

        blockMessage = []
        for i in range(5, -1, -1):
            charIndex = blockInt // (base ** i)
            blockInt = blockInt % (base ** i)
            blockMessage.insert(0, SYMBOLS[charIndex])

        message += ''.join(blockMessage)

    return message.rstrip(SYMBOLS[0])


def test():
    "Run tests"
    n = 14118956157108293655346808051133433894091646039538312006923399735362493605263203702497585893776717003286326229134304078204210728995962809448233282087726441833718356477474042405336332872075207334696535304102256981804931805888502587515310873257966538377740407422137907772437613376342940374815839154897315760145075243071401233858428232725214391295151698044147558454184807105787419519119343953276836694146614061330872356766933442169358208953710231872729486994792595105820069351163066330362191163434473421951082966346860965671789280887020440983279967498480147232734401682910892741619433374703999689201536556462802829353073
    blocks = [140932729664]
    assert NSizeHack(blocks, n) == "GAIN"
    blocks = [2744000]
    assert NSizeHack(blocks, n) == "AGE"
    blocks = [80286111144000, 2744]
    assert NSizeHack(blocks, n) == "AGEOGAGE"
    # TODO: test thoroughly by writing your own regression tests
    # This function is ignored in our marking


if __name__ == '__main__' and not flags.interactive:
    test()
