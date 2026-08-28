class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ['+','-','*','/']
        s = []
        
        for token in tokens:
            if token in operators:
                terms = []

                for _ in range(2):
                    terms.append(s.pop())

                total = 0
                if token == '+':
                    total = terms[1] + terms[0]
                if token == '-': 
                    total = terms[1] - terms[0]
                if token == '*': 
                    total = terms[1] * terms[0]
                if token == '/': 
                    total = int(terms[1] / terms[0])
                
                s.append(total)  
            else:
                s.append(int(token))

        return sum(s)