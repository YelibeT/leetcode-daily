class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        """
        get the smallest number that can form the pair
        i,j
        3  [9,10,13,15]
        3,9,10,13
        [1,3,2,3,1]
        left subarray vals > 2*right subarray vals->division
        [1,3,2] and [3, 1]
        [1,3] [2]   [3], [1]
        [6,5,8,4,3]
        """
        def merge(l, r):

            if l == r:
                return 0

            m = (l + r) // 2

            count = merge(l, m)#left 
            count += merge(m + 1, r)#right 3

            j = m + 1
            for i in range(l, m + 1):
                while j <= r and nums[i] > 2 * nums[j]:
                    j += 1
                count += j - (m + 1)

            #merging

            left, right = nums[l:m+1], nums[m+1:r+1]
            #2ptr technique
            i, j, k = l, 0, 0 #the array, left subarray, right subarray

            while j < len(left) and k < len(right):
                if left[j] <= right[k]:
                    nums[i] = left[j]
                    j += 1
                else:
                    nums[i] = right[k]
                    k += 1
                i += 1
            while j < len(left):
                nums[i] = left[j]
                j += 1
                i += 1
            while k < len(right):
                nums[i] = right[k]
                k += 1
                i += 1

            return count

        return merge(0, len(nums) - 1)

        
