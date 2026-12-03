class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        for para in s:
            if para == '[' or para == '(' or para == '{':
                st.append(para)
            elif para == '}':
                if st != [] and st.pop() == '{':
                    continue
                else:
                    return False
            elif para == ')':
                if st != [] and st.pop() == '(':
                    continue
                else:
                    return False
            elif para == ']':
                if st != [] and st.pop() == '[':
                    continue
                else:
                    return False
        return True if st == [] else False

