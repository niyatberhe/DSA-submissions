class Solution:
    def dayOfYear(self, date: str) -> int:
        ymd=date.split('-')
        days=[31,28,31,30,31,30,31,31,30,31,30,31]
        leaps=[1904, 1908, 1912, 1916, 1920, 1924, 1928, 1932, 1936, 1940, 1944, 1948, 1952, 1956, 1960, 1964, 1968, 1972, 1976, 1980, 1984, 1988, 1992, 1996,2000, 2004, 2008, 2012, 2016]
        res=0
        for i in range(int(ymd[1])-1):
            res+=days[i]
        if int(ymd[0]) in leaps and int(ymd[1])>2:
            res+=1
        res+=int(ymd[2])
        return res