class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        res = []
        i = 0
        n = len(currentState)
        while i < n - 1:
            if currentState[i] == "+" and currentState[i+1] == "+":
                res.append(currentState[:i] + "--" + currentState[i+2:])
            i += 1

        return res
