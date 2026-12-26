import configparser

config = configparser.ConfigParser()
config.read("config.ini", encoding="utf-8")
TAX_RATE = config.getfloat("tax", "rate")
