def rotateString(self, s: str, goal: str) -> bool:
    if len(s) != len(goal):
        return False

    return goal in (s + s)                     # check karo aagar string + string me goal hai ki nahi

"""
Time Complexity: O(1)
Space Complexity: O(1)
"""