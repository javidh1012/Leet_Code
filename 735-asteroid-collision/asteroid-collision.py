class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for asteroid in asteroids:
            while stack and asteroid < 0 and stack[-1] > 0:
                if stack[-1] > abs(asteroid):
                    break
                if stack[-1] == abs(asteroid):
                    stack.pop()
                    break
                else:
                    stack.pop()
            else:
                stack.append(asteroid)
        return stack
        