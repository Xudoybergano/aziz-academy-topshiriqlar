base = input()
class A:
    def greet(self):
        return base
class B(A):
    def greet(self):
        return super().greet() + "-B"
class C(B):
    def greet(self):
        return super().greet() + "-C"
print(C().greet())