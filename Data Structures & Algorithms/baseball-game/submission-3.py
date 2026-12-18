class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        count = 0
        for i in operations:
            if i == '+':
                # add
                score.append(score[count-1]+score[count-2])
                count += 1
            elif i == 'D':
                # double
                score.append(score[count-1]*2)
                count += 1
            elif i == 'C':
                # null
                score.pop()
                count -= 1
            else:
                score.append(int(i))
                count += 1
        # print(score)
        score_card = sum( score)
        return score_card

        