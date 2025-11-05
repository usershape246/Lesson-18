#Activty #1
from datetime import datetime, time, date
import random
import time

y = date.today()
x = datetime.now()
print(x)
print("Current date", y)
print("Date components", y.year, y.month, y.day)

#Activity #2

def getRandomDate(startDate, endDate):
    print("Printing random date between", startDate, "and", endDate)
    randomGenerator = random.random()
    dateFormat = '%m/%d/%Y'

    startTime = time.mktime(time.strptime(startDate, dateFormat))
    endTime = time.mktime(time.strptime(endDate, dateFormat))

    randomTime = startTime +randomGenerator * (endTime - startTime)
    randomDate = time.strftime(dateFormat, time.localtime(randomTime))
    return randomDate

print("Random Date =", getRandomDate("1/1/2016", "12/12/2018"))

#Activity #3

import calendar

yy = 2067
mm = 11

print(calendar.month(yy, mm))