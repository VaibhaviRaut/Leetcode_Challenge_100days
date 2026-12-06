class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        
        if num <= 1:
            return False
        
        divs = set()
        res = 1
        i = 2
        while i*i <= num:
            if num % i == 0:
                # print(f"i: {i}")
                # print(f"num//i: {num//i}")
                if i not in divs:
                    divs.add(i)
                    res+=i
                    if num//i not in divs:
                        divs.add((num//i))
                        res+=(num//i)
                        
                # print(f"divs: {divs}")
            i += 1

        # print(f"res: {res}")
        return True if num == res else False



        
        

