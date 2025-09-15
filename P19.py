# How many Sundays fell on the first of the month between 1 Jan 1901 to 31 Dec 2000?

import calendar

sum = 0
for year in range(1901, 2001):
    for month in range(1,13):
        weekday = calendar.day_name[calendar.weekday(year, month, 1)]
        if weekday == 'Sunday':
            sum += 1

print(sum)