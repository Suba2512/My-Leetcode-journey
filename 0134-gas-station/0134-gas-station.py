class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """
        gt=ct=0
        for i in range(len(gas)):
            gt+=gas[i]
            ct+=cost[i]
        if gt<ct:
            return -1
        start=0
        tank=0
        for i in range(len(gas)):
            tank+=gas[i]-cost[i]
            if tank<0:
                tank=0
                start=i+1
        return start

            
        