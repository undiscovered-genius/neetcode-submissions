class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # Approach 1
        # count = 0
        # while count != len(students):
        #     if sandwiches[0] == students[0]:
        #         sandwiches.pop(0)
        #         students.pop(0)
        #         count = 0
        #     else:
        #         students.append(students[0])
        #         students.pop(0)
        #         count += 1
        #     # print(sandwiches, students)
        # return count

        # Approach 2
        l = len(students)
        dic = {0:0, 1:0}
        for i in students:
            if i in dic:
                dic[i] += 1
            else:
                dic[i] = 1
        for i in sandwiches:
            if dic[i] > 0:
                dic[i] -= 1
                l -= 1
            else:
                break
        return l
        