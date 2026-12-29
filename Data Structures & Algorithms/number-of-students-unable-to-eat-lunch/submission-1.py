class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        count = 0
        while count != len(students):
            if sandwiches[0] == students[0]:
                sandwiches.pop(0)
                students.pop(0)
                count = 0
            else:
                students.append(students[0])
                students.pop(0)
                count += 1
            # print(sandwiches, students)
        return count
        