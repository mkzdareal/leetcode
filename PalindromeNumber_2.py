class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        copy = int(x)
        result = 0
        while copy != 0:
            result = 10 * result + copy % 10
            copy = int(copy / 10)
        return result == x