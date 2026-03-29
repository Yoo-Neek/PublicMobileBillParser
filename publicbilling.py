#! bin/python3#!/usr/bin/env python3

#Simple script to get monthly usage stats from Public Mobile history

import pandas as pd
from datetime import datetime

def MB2num(x):
  suff=x[-2:]
  if suff == "GB":
    mult=1000000000
  elif suff == "MB":
    mult=1000000
  elif suff == "KB":
    mult=1000
  else:
    mult=1
  num=int(float(x[:-3])*mult)
  return(str(num)) #The Usage Column in the DF is str
   
def pretty(x):
  if x >= 1000000000:
    return str(f"{x/1000000000:.2f} GB")
  elif x >= 1000000:
    return str(f"{x/1000000:.2f} MB")
  elif x >= 1000:
    return str(f"{x/1000:.2f} KB")
  else:
    return str(x)+" B"

#Let's just make sure this works for now
#We'll turn this into an input later   
DataFile='UsageHistory.xlsx'
BillDay=6

#Add some error checking here
df = pd.read_excel(DataFile)

df.rename(columns={'Date/Time': 'Date', 'Usage Type': 'Type', 'Duration/Data Usage': 'Usage'}, inplace=True)

Datas = df.loc[df['Type']=="Data",["Date","Type","Usage"]]
Datas['Usage'] = Datas['Usage'].apply(MB2num)
Datas['Usage'] = Datas['Usage'].apply(pd.to_numeric)
Datas['Date'] = Datas['Date'].apply(pd.to_datetime)

Firstday = Datas['Date'].iloc[0]
Bday=Firstday.replace(day=BillDay,hour=0,minute=0,second=0)
Eday = Bday + pd.DateOffset(months=1)
Eday = Eday.replace(hour=0,minute=0,second=0)
Lastday = Datas['Date'].iloc[-1]

Datas.sort_values(by=["Date"],inplace=True)
Datas.set_index('Date',inplace=True)
print()
print("Date Range:  "+Firstday.strftime("%Y.%M.%d")+"-"+Lastday.strftime("%Y.%M.%d"))
while Bday < Lastday:
  MonthUsage = Datas.loc[Bday:Eday,'Usage'].sum()
  print(Bday.strftime("%b")+": "+pretty(MonthUsage))
  Bday = Bday + pd.DateOffset(months=1)
  Eday = Bday + pd.DateOffset(months=1)
print()

