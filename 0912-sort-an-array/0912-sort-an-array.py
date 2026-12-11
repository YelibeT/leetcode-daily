class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        """
        merge sort-> divide and conquer approach
        twoptr technique to sort >1 elements
        
        n/2^x=1 x=logn is how many time we have to divide to reach a single element
        complexity-> n merges to be performed for logn levels/height=nlogn
        """
        #recursive algorithm
        def merge(arr, l, r):
            if l == r:
                return arr
            m= (l + r) // 2
            merge(arr, l, m)
            merge(arr, m + 1, r)

            #merging

            mergeSort(arr, l, m, r)
            return arr

        def mergeSort(arr, L, M, R):
            left, right = arr[L:M+1], arr[M+1:R+1] #we need copies why?
            #2ptr technique
            i, j, k = L, 0, 0 #the array, left subarray, right subarray

            while j < len(left) and k < len(right):
                if left[j] <= right[k]:
                    arr[i] = left[j]
                    j += 1
                else:
                    arr[i] = right[k]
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
        return merge(nums, 0, len(nums) - 1)