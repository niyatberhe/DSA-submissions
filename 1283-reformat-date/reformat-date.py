class Solution:
    def reformatDate(self, date: str) -> str:
        monthnums={
            "Jan":'01', 
            "Feb":'02', 
            "Mar":'03', 
            "Apr":'04', 
            "May":'05', 
            "Jun":'06', 
            "Jul":'07', 
            "Aug":'08', 
            "Sep":'09', 
            "Oct":'10', 
            "Nov":'11', 
            "Dec":'12'
        }
        dmy=date.split(' ')
        day=''
        for char in dmy[0]:
            if char.isnumeric():
                day+=char
        if int(day)<10:
            day='0'+day
        ymd=[]
        ymd.append(dmy[-1])
        ymd.append(monthnums[dmy[-2]])
        ymd.append(day)

        return "-".join(ymd)