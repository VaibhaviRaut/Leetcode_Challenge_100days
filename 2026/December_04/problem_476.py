# 476. Number Complement


class Solution:
    def findComplement(self, num: int) -> int:
        comp=""
        while num>0:
            print("num: ", num)
            digit=num%2
            print("digit: ", digit)
            if digit==0:
                digit=1
            else:
                digit=0
            # print(digit)
            comp+=str(digit)
            print("comp: ", comp,"\n")
            num=num//2

        comp=comp[::-1]
        print("-- comp: ",comp)
        print("int(comp, 2): ", int(comp, 2))
        return int(comp, 2)
        


# class Solution:
#     def findComplement(self, num: int) -> int:
#         # First convert the number to binary
#         # then complement the binary number
#         # then convert the complemented binary number back to actual number
#         # return the actual number

#         def to_binary(num):
#             if num == 0:
#                 return "0"
            
#             bits = []
            
#             while num > 0:
#                 remainder = num % 2
#                 bits.append(str(remainder))
#                 num //= 2
#             return bits[::-1]
        
#         def binary_array_powers(bits):
#             total = 0
#             power = 1  # Represents 2^0, 2^1, 2^2, etc.

#             # Iterate from the last element to the first
#             for bit in bits[::-1]:
#                 # print(f"before if: power: {power}")
#                 # print(f"bit: {bit}")
#                 if bit == '1':
#                     # print("1 found.")
#                     total += power
#                     # print(f"total: {total}")
#                 power *= 2
#                 # print(f"power: {power}\n----\n")

#             return total

#         bits = to_binary(num)

#         print(f"bits: {bits}")
        
#         # complement number
#         for i in range(len(bits)):
#             if bits[i] == "0":
#                 bits[i] = "1"
#             elif bits[i] == "1":
#                 bits[i] = "0"

#         print(f"Complement: bits: {bits}")
#         output = binary_array_powers(bits)
#         return output


   
