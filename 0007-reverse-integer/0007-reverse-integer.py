class Solution:
    def reverse(self, x: int) -> int:

        if x < 0:
            result = str(x)[1:][::-1]
            limit = "2147483648"
        else:
            result = str(x)[::-1]
            limit = "2147483647"

        result = result.lstrip("0") or "0"

        if len(result) > 10:
            return 0

        if len(result) == 10 and result > limit:
            return 0

        if x < 0:
            return int("-" + result)

        return int(result)
