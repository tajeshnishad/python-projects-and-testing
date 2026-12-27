from datetime import datetime
first_date = datetime.strptime("2021-07-04","%Y-%m-%d")
print(first_date.strftime('%A'))
print(first_date.strftime("%B %d, %Y"))
print(first_date.strftime("%D"))
print(first_date.strftime("%Y/%m/%d"))
print(first_date.strftime("%a, %d %B %y"))
print(first_date.strftime("%m-%Y"))

second_date = datetime.strptime("2021-07-06","%Y-%m-%d")
print(second_date)