from datetime import datetime
class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        fmt="%H:%M:%S"
        t1=datetime.strptime(startTime,fmt)
        t2=datetime.strptime(endTime,fmt)
        diff=t2-t1
        return int(diff.total_seconds())
        