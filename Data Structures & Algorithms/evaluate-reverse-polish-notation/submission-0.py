class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        numerators = []
        if len(tokens) == 1:
            return int(tokens[0])
        for token in tokens:
            try:
                num = int(token)
                numerators.append(num)
            except ValueError:
                a = numerators.pop()
                b = numerators.pop()
                match token:
                    case "+":
                        result = b + a 
                    case "-":
                        result = b - a
                    case "*":
                        result = b * a
                    case "/":
                        result = int(b / a)
                numerators.append(result)
        return result
