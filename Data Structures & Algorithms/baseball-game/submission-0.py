class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        count = 0
        for i in operations:
            if i == '+':
                # add
                score.append(str(int(score[count-1])+int(score[count-2])))
                count += 1
            elif i == 'D':
                # double
                score.append(str(int(score[count-1])*2))
                count += 1
            elif i == 'C':
                # null
                score.pop()
                count -= 1
            else:
                score.append(i)
                count += 1
        # print(score)
        score_card = sum(map(int, score))
        return score_card

        