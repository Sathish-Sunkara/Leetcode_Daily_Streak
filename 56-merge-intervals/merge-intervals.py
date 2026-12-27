class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        #sort the intervals the  here one thing ocnfirmed that merged intervals cmes continoues 

        # logic here is we start ne by one and it its not overlap that means its starting value greater then the current interval in ans list ending value

        # the start vaue of the current interval is inside means less than end in the ans list then merge it means find max value of ends and add

        intervals.sort(key = lambda x : x[0])

        merged = []

        for interval in intervals :
            if not merged :
                merged.append(interval)

            if interval[0] > merged[-1][1] :
                merged.append(interval)

            if interval[0] <= merged[-1][1] :
                merged[-1][1] = max(merged[-1][1] , interval[1])
        return merged