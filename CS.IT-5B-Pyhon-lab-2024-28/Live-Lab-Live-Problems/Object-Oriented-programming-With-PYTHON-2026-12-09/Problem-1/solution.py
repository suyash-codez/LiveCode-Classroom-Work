# LiveCode Classroom - Solution
# Batch: CS.IT 5B Pyhon lab 2024-28
# Category: Live Lab Problems
# Question: Problem 1 (Book Information)
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Wednesday, December 9, 2026 at 1:26 PM

# Write your Python solution below

class book:
  def __init__(self,title, author, price):
    self.title = title
    self.author= author
    self.price= price

  def display (self):
    print("title:",self.title)
    print('author:',self.author)
    print("price:",self.price)
    print()

b1 = book("python",'guido',500)
b2 = book("java","james",600)

b1.display()
b2.display()