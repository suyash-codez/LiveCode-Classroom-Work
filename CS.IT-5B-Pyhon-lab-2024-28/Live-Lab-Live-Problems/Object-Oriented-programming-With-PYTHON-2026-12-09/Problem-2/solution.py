# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 2 (Personal Introduction)
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Wednesday, December 9, 2026 at 1:31 PM

# Write your Python solution below
class person:
    def __init__(self,name,city):
        self.name = name 
        self.city = city

    def introduce(self):
        print("my name is", self.name, "and i live",self.city)
    
p1 = person("suyash","indore")
p1.introduce()