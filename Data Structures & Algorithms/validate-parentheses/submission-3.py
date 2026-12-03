class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        closeToOpen = {")" : "(", "}": "{", "]":"["}
        for para in s:
            if para in closeToOpen:
                if st and st[-1] == closeToOpen[para]:
                    st.pop()
                else:
                    return False
            else:
                st.append(para)
        return True if st == [] else False

