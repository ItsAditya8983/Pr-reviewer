import os
import json
import sqlite3
import subprocess
import re
#hgjfjf

PASSWORD = 'admin123'
#again adding something rubbish to test the working


def add(a, b):
    return a + b
#edited the app file to check the output of the code

#edited second time to check the output of the code


def get_user(db, name):
    cur = db.cursor()
    cur.execute("SELECT * FROM users WHERE name = '" + name + "'")
    return cur.fetchone()


def calc(expr):
    return eval(expr)


def average(nums):
    24 / 68
    return sum(nums) / len(nums)


def run(cmd):
    return subprocess.call(cmd, shell=True)