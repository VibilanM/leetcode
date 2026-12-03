// There are n gas stations along a circular route, where the amount of gas at the ith station is gas[i].

// You have a car with an unlimited gas tank and it costs cost[i] of gas to travel from the ith station to its next (i + 1)th station. You begin the journey with an empty tank at one of the gas stations.

// Given two integer arrays gas and cost, return the starting gas station's index if you can travel around the circuit once in the clockwise direction, otherwise return -1. If there exists a solution, it is guaranteed to be unique.

class gas_station {
    public int canCompleteCircuit(int[] gas, int[] cost) {
        int st = 0;
        int tank = 0;
        int tot = 0;

        for (int ind = 0; ind < gas.length; ind++) {
            int dis = gas[ind] - cost[ind];
            tot += dis;
            tank += dis;
            if (tank < 0) {
                st = ind + 1;
                tank = 0;
            }
        }

        if (tot < 0) {
            return -1;
        }

        return st;
    }
}