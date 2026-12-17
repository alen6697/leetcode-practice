class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        intervals.append(newInterval)
        intervals.sort(key = lambda x: x[0])
        output = [intervals[0]]
        for i in range(1, len(intervals)):
            if intervals[i][0] >= output[-1][0] and intervals[i][0] <= output[-1][1]:
                output[-1][1] = max(output[-1][1], intervals[i][1])
            else:
                output.append(intervals[i])

        return output 


class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        originalCount = len(intervals)
        for i in range(len(intervals)):
            if intervals[i][0] > newInterval[0]:
                intervals.insert(i, newInterval)
                break

        if not intervals or len(intervals) == originalCount:
            intervals.append(newInterval)

        output = [intervals[0]]
        for i in range(1, len(intervals)):
            if intervals[i][0] >= output[-1][0] and intervals[i][0] <= output[-1][1]:
                output[-1][1] = max(output[-1][1], intervals[i][1])
            else:
                output.append(intervals[i])

        return output 
