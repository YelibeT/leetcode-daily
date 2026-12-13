class Solution:
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:
        """
        -2, 5, -1
        
        prefix
        0, -2,
         3, 2 
        
        """
        prefix = [0]

        for num in nums:
            prefix.append(prefix[-1] + num)

        def merge(l, r):

            if l >= r:
                return 0

            mid = (l + r) // 2

            count = merge(l, mid)#left 
            count += merge(mid + 1, r)#right 3

            start = end = mid + 1

            for i in range(l, mid + 1):

                
                while start <= r and prefix[start] - prefix[i] < lower:
                    start += 1

                while end <= r and prefix[end] - prefix[i] <= upper:
                    end += 1

                count += end - start

            left, right = prefix[l:mid+1], prefix[mid+1:r+1]
            #2ptr technique
            i, j, k = l, 0, 0 #the array, left subarray, right subarray

            while j < len(left) and k < len(right):
                if left[j] <= right[k]:
                    prefix[i] = left[j]
                    j += 1
                else:
                    prefix[i] = right[k]
                    k += 1
                i += 1
            while j < len(left):
                prefix[i] = left[j]
                j += 1
                i += 1
            while k < len(right):
                prefix[i] = right[k]
                k += 1
                i += 1
            return count
        return merge(0, len(prefix) - 1)