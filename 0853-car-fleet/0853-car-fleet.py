class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        fleet=[]
        pos=sorted(zip(position,speed),reverse=True)
        for i,j in pos:
            sp=(target-i)/j
            if not fleet or sp>fleet[-1]:
                fleet.append(sp)
        return len(fleet)
        