class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        start = intervals[0][0]
        end = intervals[0][1]
        combined_intervals = []

        for i in intervals:
            curStart = i[0]
            curEnd = i[1]
            if curStart > end:
                combined_intervals.append([start, end])
                start = curStart
                end = curEnd
                continue
            if curStart < start:
                start = curStart
            if curEnd > end:
                end = curEnd
        combined_intervals.append([start, end])
        return combined_intervals
        