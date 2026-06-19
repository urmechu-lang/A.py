from abc import ABC, abstractmethod
class Abs(ABC):
    def print(self,x):
        print("pass only", x)
    def Tusk(self):
        print("We are inside Class Class")
class o(Abs):
    def Tusk(self):
       print("We are inside Class Class 2")

s_nape=o
s_nape.Tusk
s_nape.print(s_nape,19)

