class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False
        return str(x) == str(x)[::-1]


# ---------- Execute in VS Code ----------
if __name__ == "__main__":
    x = int(input("Enter an integer: "))
    result = Solution().isPalindrome(x)
    print("Palindrome:", result)
