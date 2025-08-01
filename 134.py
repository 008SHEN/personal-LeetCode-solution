class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """

        curr_station=0
        curr_tank=0
        if sum(gas)<sum(cost):
            return -1
        # so if total gas is less than cost no way it can reach back the gas station 
        for i in range(len(gas)):
            curr_tank+=gas[i]-cost[i]
            if curr_tank<0:
                curr_station = i+1 # rest move to next 
                curr_tank=0
        return curr_station 
            
        class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        curr_station = 0
        curr_tank = 0

        if sum(gas) < sum(cost):
            return -1

        for i in range(len(gas)):
            curr_tank += gas[i] - cost[i]
            print(f"Station {i}: gas = {gas[i]}, cost = {cost[i]}, curr_tank = {curr_tank}")

            if curr_tank < 0:
                curr_station = i + 1 # if you dont +1 it will be 0   is add the gas station number # if like is startpoint 0 station then it stay 0
                # if not that loop i vaule + 1 to next station if still not add to next 
                curr_tank = 0
                print(f"  → Not enough gas. Reset start to station {curr_station}")
        
        return curr_station
gas  = [5, 1, 9]
# do quesiton like those do not need like 2 loop use math mind set to find out the best solution 


cost = [3, 4, 5]
# | i | gas\[i] | cost\[i] | curr\_tank | curr\_station |
# | - | ------- | -------- | ---------- | ------------- |
# | 0 | 5       | 3        | 2          | 0             |
# | 1 | 1       | 4        | -1 ❌       | 2             |
# | 2 | 9       | 5        | 4          | 2             |
# nce the loop finishes, the last location we saved is guaranteed to be a valid starting point because:

# We already confirmed total gas >= total cost.

# We skipped all bad starts (where gas runs out early).

# So the remaining portion (from location to end, then wrap back to location) will succeed.