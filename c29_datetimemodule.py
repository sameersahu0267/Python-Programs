# Date-Time Module
import datetime as dt

print(dt.datetime.now())                    # Prints Current Date & Time

print(dt.date.today())                      # Prints Current Date

print(dt.date(2025,12,31))                  # Prints Custom Date (YYYY,MM,DD)

print(dt.datetime(2025,12,31,10,30,20))     # Prints Custom Date & Time (YYYY,MM,DD,HH,MM,SS)

d1 = dt.datetime(2025,1,1)
d2 = dt.datetime.now()
diff = d2 - d1
print(diff)                                 # Prints Difference Btw Dates in Days
