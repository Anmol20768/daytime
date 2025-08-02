import random
import time

def getrandomdate(startdate , enddate):
    random1=random.random()
    dateformat="%m/%d/%Y"
    starttime=time.mktime(time.strptime(startdate,dateformat))
    print(starttime)
    endtime=time.mktime(time.strptime(enddate,dateformat))
    print(endtime)
    randomtime=starttime + random1*(endtime-starttime)
    print(randomtime)
    randomdate=time.strftime(dateformat,time.localtime(randomtime))
    return randomdate

print(getrandomdate("1/1/2000","12/12/2010"))