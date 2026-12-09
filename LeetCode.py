#无重复字符串最大长度
#滑动窗口+哈希表
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dic,res,i = {} , 0 , -1
        for j in range(len(s)):
            if s[j] in dic:
                i = max(dic[s[j]],i)
            dic[s[j]] = j
            res = max(res,j - i)
        return res
#动态规划+哈希表
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dic = {}
        res = tmp = 0
        for j in range(len(s)):
            i = dic.get(s[j],-1)
            dic[s[j]]=j
            tmp = tmp + 1 if tmp < j-i else j-i
            res = max(res,tmp)
        return res

#合并两个有序链表
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        cur = dum = ListNode(0)
        while list1 and list2:
            if list1.val < list2.val:
                cur.next , list1 = list1 , list1.next
            else:
                cur.next ,list2 = list2 , list2.next
            cur = cur.next
        cur.next = list1 if list1 else list2
        return dum.next

#反转列表（迭代）
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur , pre = head , None
        while cur:
            tmp = cur.next
            cur.next = pre
            pre = cur
            cur =tmp
        return pre

#反转列表（递归）
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def recur(cur,pre):
            if not cur: return pre
            res = recur(cur.next,cur)
            cur.next = pre
            return res

        return recur(head,None)

#分隔链表
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        sml_dummy,big_dummy = ListNode(0),ListNode(0)
        sml ,big = sml_dummy , big_dummy
        while head:
            if head.val < x:
                sml.next = head
                sml = sml.next
            else:
                big.next = head
                big = big.next
            head = head.next
        sml.next = big_dummy.next
        big.next = None
        return sml_dummy.next

#删除链表中的节点
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def deleteNode(self, node):
        """
        :type node: ListNode
        :rtype: void Do not return anything, modify node in-place instead.
        """
        node.val = node.next.val
        node.next = node.next.next

#随机链表的复制

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return
        dic = {}
        cur = head
        while cur:
            dic[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        while cur:
            dic[cur].next = dic.get(cur.next)
            dic[cur].random = dic.get(cur.random)
            cur = cur.next
        return dic[head]

#有效扩号（hashmap）
class Solution:
    def isValid(self, s: str) -> bool:
        dic = {'{': '}',  '[': ']', '(': ')', '?': '?'}
        stack = ['?']
        for c in s :
            if c in dic:
                stack.append(c)
            elif dic[stack.pop()] !=c:
                return False
        return len(stack) == 1
#最小宅
class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []
    def push(self, x: int) -> None:
        self.stack.append(x)
        if not self.min_stack or x <= self.min_stack[-1]:
            self.min_stack.append(x)

    def pop(self) -> None:
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()
    def top(self) -> int:
        return self.stack[-1]
    def getMin(self) -> int:
        return self.min_stack[-1]

    #用宅实现队列
    class MyQueue:

        def __init__(self):
            self.A, self.B = [], []

        def push(self, x: int) -> None:
            self.A.append(x)

        def pop(self) -> int:
            peek = self.peek()
            self.B.pop()
            return peek

        def peek(self) -> int:
            if self.B: return self.B[-1]
            if not self.A: return -1
            while self.A:
                self.B.append(self.A.pop())
            return self.B[-1]

        def empty(self) -> bool:
            return not self.A and not self.B
#字符串编码 解除 反编码
class Solution:
    def decodeString(self, s: str) -> str:
        stack , res , multi = [] , "" , 0
        for c in s:
            if c == "[":
                stack.append([res,multi])
                res , multi = "" , 0
            elif c == "]":
                last_res, cur_multi = stack.pop()
                res = last_res + cur_multi*res
            elif "0"<=c<="9":
                multi = multi * 10 + int(c)
            else:
                res += c
        return res

#同上 （递归算法）
class Solution:
    def decodeString(self, s: str) -> str:
        def dfs(s,i):
            res, multi = "",0
            while i < len(s):
                if '0'<= s[i] <= "9":
                    multi = multi*10 +int(s[i])
                elif s[i] == "[":
                    i,tmp= dfs(s,i+1)
                    res += multi *tmp
                    multi = 0
                elif s[i]=="]":
                    return i,res
                else:
                    res += s[i]
                i += 1
            return res
        return dfs(s,0)

#用堆找中位数
from heapq import *
class MedianFinder:

    def __init__(self):
        self.A =[]
        self.B =[]

    def addNum(self, num: int) -> None:
        if len(self.A) != len(self.B):
            heappush(self.A,num)
            heappush(self.B,-heappop(self.A))
        else:
            heappush(self.B,-num)
            heappush(self.A,-heappop(self.B))
    def findMedian(self) -> float:
        return self.A[0] if len(self.A) != len(self.B) else (self.A[0]-self.B[0])/2.0

#优化上码
from heapq import *

class MedianFinder:
    def __init__(self):
        self.A = [] # 小顶堆，保存较大的一半
        self.B = [] # 大顶堆，保存较小的一半

    def addNum(self, num: int) -> None:
        if len(self.A) != len(self.B):
            heappush(self.B, -heappushpop(self.A, num))
        else:
            heappush(self.A, -heappushpop(self.B, -num))

    def findMedian(self) -> float:
        return self.A[0] if len(self.A) != len(self.B) else (self.A[0] - self.B[0]) / 2.0

#有效的字母异位字符
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dic = defaultdict(int)
        for c in s:
            dic[c] += 1
        for c in t:
            dic[c] -= 1
        for val in dic.values():
            if val != 0:
                return False
        return True
#字符串中第一个唯一字符
class Solution:
    def firstUniqChar(self, s: str) -> int:
        dic = {}
        for c in s:
            dic[c] = not c in dic
        for i , c in enumerate(s):
            if dic[c] : return i
        return -1
#同构字符串
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s2t, t2s = {}, {}
        for a,b in zip(s,t):
            if a in s2t and s2t[a] != b or b in t2s and t2s[b] != a:
                return False
            s2t[a] , t2s[b] = b, a
        return True
#判断子序列问题
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s: return True
        i = 0
        for c in t:
            if s[i] == c:
                i+=1
                if len(s) == i:
                    return True
        return False

#链表中间节点
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        fast = slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        return slow

#相交链表
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        A,B = headA,headB
        while  A != B:
            A = A.next if A else headB
            B = B.next if B else headA
        return A
#两数之和2 -输入有序数组
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        i,j = 0,len(numbers) - 1
        while i < j :
            s = numbers[i] +numbers[j]
            if s > target: j -=1
            elif s < target: i += 1
            else: return i+1,j+1
        return []

#环形列表2
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        fast , slow = head ,head
        while True:
            if not (fast and fast.next): return
            fast , slow = fast.next.next,slow.next
            if fast == slow:break
        fast = head
        while fast != slow:
            fast,slow = fast.next ,slow.next
        return fast

    #反转字符串中的单词
    class Solution:
        def reverseWords(self, s: str) -> str:
            s = s.strip()
            i = j = len(s) - 1
            res = []
            while i >= 0:
                while i >= 0 and s[i] != " ": i -= 1
                res.append(s[i + 1:j + 1])
                while i >= 0 and s[i] == " ": i -= 1
                j = i
            return ' '.join(res)
#三数之和（双指针）
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res,k = [],0
        for k in range(len(nums) - 2):
            if nums[k] > 0: break
            if k > 0 and nums[k] == nums[k-1]: continue
            i , j = k + 1,len(nums) - 1
            while i < j:
                s = nums[k] + nums[i] + nums[j]
                if s < 0:
                    i += 1
                    while i < j and nums[i] == nums[i -1]: i += 1
                elif s > 0:
                    j -= 1
                    while i < j and nums[j] == nums[j+1]: j -= 1
                else:
                    res.append([nums[k],nums[j],nums[i]])
                    i += 1
                    j -= 1
                    while i < j and nums[i] == nums[i -1]: i += 1
                    while i < j and nums[j] == nums[j+1]: j -= 1
        return res

#滑动窗口最大值
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        deque = collections.deque()
        res , n = [] , len(nums)
        for i ,j in zip(range(1-k,n-k+1),range(n)):
            if i > 0 and deque[0] == nums[i-1]:
                deque.popleft()
            while deque and deque[-1] < nums[j]:
                deque.pop()
            deque.append(nums[j])
            if i >= 0:
                res.append(deque[0])
        return res

#字符串相加
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        res = ''
        i,j,carry = len(num1) - 1 ,len(num2) -1,0
        while i >= 0  or j >= 0:
            n1 = int(num1[i]) if i >= 0 else 0
            n2 = int(num2[j]) if j >= 0 else 0
            tmp = n1 + n2 + carry
            carry = tmp//10
            res = str(tmp % 10) + res
            i,j = i -1 , j-1
        return '1'+ res if carry else res
#旋转字符串
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        return len(s) == len(goal) and s in (goal+goal)

#验证栈序列
class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        stack , i = [] , 0
        for num in pushed:
            stack.append(num)
            while stack and stack[-1] == popped[i]:
                stack.pop()
                i += 1
        return not stack

#z字形变换
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows < 2:
            return s
        res = ["" for _ in range(numRows)]
        i , flag = 0 , -1
        for c in s:
            res[i] += c
            if i == 0 or i == numRows - 1 :
                flag = -flag
            i += flag
        return "".join(res)

#螺旋矩阵
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix:return []
        l,r,t,b,res = 0 ,len(matrix[0]) - 1 ,0,len(matrix) - 1 ,[]
        while True:
            for i in range(l,r+1): res.append(matrix[t][i])
            t += 1
            if t > b: break
            for i in range(t,b+1): res.append(matrix[i][r])
            r -= 1
            if l > r:break
            for i in range(r, l - 1, -1): res.append(matrix[b][i]) # right to left
            b -= 1
            if t > b: break
            for i in range(b, t - 1, -1): res.append(matrix[i][l]) # bottom to top
            l += 1
            if l > r: break
        return res

#螺旋矩阵2
class Solution:
    def generateMatrix(self, n: int) -> [[int]]:
        l, r, t, b = 0, n - 1, 0, n - 1
        mat = [[0 for _ in range(n)] for _ in range(n)]
        num, tar = 1, n * n
        while num <= tar:
            for i in range(l, r + 1): # left to right
                mat[t][i] = num
                num += 1
            t += 1
            for i in range(t, b + 1): # top to bottom
                mat[i][r] = num
                num += 1
            r -= 1
            for i in range(r, l - 1, -1): # right to left
                mat[b][i] = num
                num += 1
            b -= 1
            for i in range(b, t - 1, -1): # bottom to top
                mat[i][l] = num
                num += 1
            l += 1

#旋转图像（拷贝矩阵公式法）
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        # 深拷贝 matrix -> tmp
        tmp = copy.deepcopy(matrix)
        # 根据元素旋转公式，遍历修改原矩阵 matrix 的各元素
        for i in range(n):
            for j in range(n):
                matrix[j][n - 1 - i] = tmp[i][j]
#同上（原地修改）
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n // 2):
            for j in range((n + 1) // 2):
                tmp = matrix[i][j]
                matrix[i][j] = matrix[n - 1 - j][i]
                matrix[n - 1 - j][i] = matrix[n - 1 - i][n - 1 - j]
                matrix[n - 1 - i][n - 1 - j] = matrix[j][n - 1 - i]
                matrix[j][n - 1 - i] = tmp

#字符串转换整数
class Solution:
    def myAtoi(self, s: str) -> int:
        s=s.strip()
        if not s: return 0
        res,i,sign = 0,1,1
        int_max , int_min , bndry = 2 ** 31 - 1,-2 ** 31,2 ** 31 // 10
        if s[0] == "-": sign = -1
        elif s[0] != '+': i = 0
        for c in s[i:]:
            if not "0" <= c <= '9':break
            if res > bndry or res == bndry and c > "7":return int_max if sign == 1 else int_min
            res = 10 * res + ord(c) - ord("0")
        return sign * res

#二分查找
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        i , j = 0 , len(nums) -1
        while i <= j:
            m = (i+j)//2
            if nums[m] < target: i = m+1
            elif nums[m] > target : j = m -1
            else: return m
        return -1
#第一个错误版本
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        i,j = 1,n
        while i <= j:
            m = (i+j)//2
            if isBadVersion(m): j = m - 1
            else: i = m + 1
        return i
#寻找数组的中心下标
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        sum_left , sum_right = 0 , sum(nums)
        for i in range(len(nums)):
            sum_right -= nums[i]
            if sum_left == sum_right:
                return i
            sum_left += nums[i]
        return -1
#寻找重复数
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        i = 0
        while i < len(nums):
            if nums[i] == i:
                i += 1
                continue
            if nums[nums[i]] == nums[i]:
                return nums[i]
            nums[nums[i]], nums[i] = nums[i], nums[nums[i]]
        return -1
#同上
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        def next(i):
            return nums[i]
        slow = fast = 0
        while True:
            slow = next(slow)
            fast = next(next(fast))
            if slow == fast:
                break
        slow = 0
        while slow != fast:
            slow = next(slow)
            fast = next(fast)
        return slow
#寻找旋转排序数组中的最小值 II
class Solution:
    def findMin(self, nums: list[int]) -> int:
        i , j = 0 ,len(nums) - 1
        while i < j:
            m = (i+j) // 2
            if nums[m] > nums[j]:i = m + 1
            elif nums[m] < nums[j]:j = m
            else : j-=1
        return nums[i]
#方法2
class Solution:
    def findMin(self, nums: [int]) -> int:
        i, j = 0, len(nums) - 1
        while i < j:
            m = (i + j) // 2
            if nums[m] > nums[j]: i = m + 1
            elif nums[m] < nums[j]: j = m
            else: return min(nums[i:j])
        return nums[i]
#二叉树层序遍历
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root: return []
        res , queue = [] , collections.deque()
        queue.append(root)
        while queue:
            tmp =[]
            for _ in range(len(queue)):
                node = queue.popleft()
                tmp.append(node.val)
                if node.left: queue.append(node.left)
                if node.right: queue.append(node.right)
            res.append(tmp)
        return res
#二叉树的锯齿形层序遍历
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root: return []
        res, deque = [], collections.deque([root])
        while deque:
            tmp = collections.deque()
            for _ in range(len(deque)):
                node = deque.popleft()
                if len(res) % 2 == 0:
                    tmp.append(node.val)
                else:
                    tmp.appendleft(node.val)
                if node.left: deque.append(node.left)
                if node.right: deque.append(node.right)
            res.append(list(tmp))
        return res
#法二
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        res, deque = [], collections.deque()
        deque.append(root)
        while deque:
            tmp = []
            # 打印奇数层
            for _ in range(len(deque)):
                # 从左向右打印
                node = deque.popleft()
                tmp.append(node.val)
                # 先左后右加入下层节点
                if node.left: deque.append(node.left)
                if node.right: deque.append(node.right)
            res.append(tmp)
            if not deque: break # 若为空则提前跳出
            # 打印偶数层
            tmp = []
            for _ in range(len(deque)):
                # 从右向左打印
                node = deque.pop()
                tmp.append(node.val)
                # 先右后左加入下层节点
                if node.right: deque.appendleft(node.right)
                if node.left: deque.appendleft(node.left)
            res.append(tmp)
        return res
#法三
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        res , queue = [] , collections.deque()
        queue.append(root)
        while queue:
            tmp = []
            for _ in range(len(queue)):
                node = queue.popleft()
                tmp.append(node.val)
                if node.left:queue.append(node.left)
                if node.right: queue.append(node.right)
            res.append(tmp[::-1]if len(res)%2 else tmp)
        return res
#二叉树最近公共祖先
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root == p or root == q: return root
        left = self.lowestCommonAncestor(root.left,p,q)
        right = self.lowestCommonAncestor(root.right,p,q)
        if not left: return right
        if not right: return left
        return root
#二叉搜索树中第k小的元素
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(root):
            if not root: return
            dfs(root.left)
            if self.k == 0: return
            self.k -= 1
            if self.k == 0: self.res = root.val
            dfs(root.right)

        self.k = k
        dfs(root)
        return self.res

#二叉搜索树的最近祖先节点
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root == p or root == q: return root
        left = self.lowestCommonAncestor(root.left,p,q)
        right = self.lowestCommonAncestor(root.right,p,q)
        if not left: return right
        if not right: return left
        return root
#法二
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if root.val < p.val and root.val < q.val:
            return self.lowestCommonAncestor(root.right, p, q)
        if root.val > p.val and root.val > q.val:
            return self.lowestCommonAncestor(root.left, p, q)
        return root

#数组中的第 K 个最大元素
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        return sorted(nums)[len(nums) - k]


#法二 哨兵划分 + 递归
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def quick_select(nums,k):
            pivot =  random.choice(nums)
            big, equal, small = [], [], []
            for num in nums:
                if num > pivot:
                    big.append(num)
                elif num < pivot:
                    small.append(num)
                else:
                    equal.append(num)
            if k <= len(big):
                return quick_select(big,k)
            if k > len(big) + len(equal):
                return quick_select(small,k - len(big) - len(equal))
            else:
                return pivot
        return quick_select(nums,k)

#课程表（广度优先搜索+拓扑排序）
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        edges = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for a, b in prerequisites:
            edges[b].append(a)
            indegree[a] += 1

        queue = collections.deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        taken = 0
        while queue:
            b = queue.popleft()
            taken += 1
            for a in edges[b]:
                indegree[a] -= 1
                if indegree[a] == 0:
                    queue.append(a)
        return taken == numCourses
#法二（深度优先搜索）
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        def dfs(i, adjacency, flags):
            if flags[i] == -1: return True
            if flags[i] == 1: return False
            flags[i] = 1
            for j in adjacency[i]:
                if not dfs(j, adjacency, flags): return False
            flags[i] = -1
            return True

        adjacency = [[] for _ in range(numCourses)]
        flags = [0 for _ in range(numCourses)]
        for cur, pre in prerequisites:
            adjacency[pre].append(cur)
        for i in range(numCourses):
            if not dfs(i, adjacency, flags): return False
        return True

#二叉树的最大深度（dfs）
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root: return 0
        return max(self.maxDepth(root.left),self.maxDepth(root.right)) + 1
#法二（bfs）
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root: return 0
        queue, res = [root], 0
        while queue:
            tmp = []
            for node in queue:
                if node.left: tmp.append(node.left)
                if node.right: tmp.append(node.right)
            queue = tmp
            res += 1
        return res
#路径总和2
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res, path = [], []

        def recur(root, tar):
            if not root: return
            path.append(root.val)
            tar -= root.val
            if tar == 0 and not root.left and not root.right:
                res.append(list(path))
            recur(root.left, tar)
            recur(root.right, tar)
            path.pop()

        recur(root, targetSum)
        return res
#全排列
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        def dfs(x):
            if x  == len(nums) -1:
                res.append(list(nums))
                return
            for i in range(x,len(nums)):
                nums[i] , nums[x] = nums[x] , nums[i]
                dfs(x + 1)
                nums[i] , nums[x] = nums[x] , nums[i]
        res = []
        dfs(0)
        return res
#全排列2
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        def dfs(x):
            if x == len(nums) - 1:
                res.append(list(nums))
                return
            reen = set()
            for i in range(x,len(nums)):
                if nums[i] in reen:
                    continue
                reen.add(nums[i])
                nums[i] ,nums[x] = nums[x] , nums[i]
                dfs(x+1)
                nums[i] ,nums[x] = nums[x] , nums[i]
        res = []
        dfs(0)
        return res

#组合总和
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        def backtrack(state: list[int], target: int,choices:list[int],start: int,res:list[list[int]]):
            if target == 0:
                res.append(list(state))
                return
            for i in range(start,len(choices)):
                if target - choices[i] < 0:
                    break
                state.append(choices[i])
                backtrack(state, target - choices[i], choices, i, res)
                state.pop()

        state = []
        candidates.sort()
        start = 0
        res = []
        backtrack(state, target,candidates,start,res)
        return res
#组合总和2
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        def backtrack(state:list[int],target:int,choice:list[int],start:int,res:list[list[int]]):
            if target == 0:
                res.append(list(state))
                return
            for i in range(start,len(choice)):
                if target - choice[i] < 0:
                    break
                if i > start and choice[i] == choice[i - 1]:
                    continue
                state.append(choice[i])
                backtrack(state, target - choice[i], choice, i + 1, res)
                state.pop()

        state = []
        candidates.sort()
        start = 0
        res = []
        backtrack(state,target,candidates,start,res)
        return res

#单词搜索
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        def dfs(i, j, k):
            if not 0 <= i < len(board) or not 0 <= j < len(board[0]) or board[i][j] != word[k]: return False
            if k == len(word) - 1: return True
            board[i][j] = " "
            res = dfs(i + 1, j, k + 1) or dfs(i - 1, j, k + 1) or dfs(i, j - 1, k + 1) or dfs(i, j + 1, k + 1)
            board[i][j] = word[k]
            return res

        for i in range(len(board)):
            for j in range(len(board[0])):
                if dfs(i, j, 0): return True
        return False

#翻转二叉树（递归）
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: return
        tmp = root.left
        root.left = self.invertTree(root.right)
        root.right = self.invertTree(tmp)
        return root
#法二（队列+交换）
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
         if not root: return
         stack = [root]
         while stack:
            node = stack.pop()
            if node.left: stack.append(node.left)
            if node.right: stack.append(node.right)
            node.left ,node.right = node.right ,node.left
         return root
#对称二叉树
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def muves(L, R):
            if not L and not R: return True
            if not L or not R or L.val != R.val: return False
            return muves(L.left, R.right) and muves(L.right, R.left)

        return not root or muves(root.left, root.right)

#pow（x,n）
class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0.0: return 0.0
        res = 1
        if n < 0: x,n = 1/x , -n
        while n:
            if n & 1: res*=x
            x*=x
            n>>= 1
        return res

#平衡二叉树（后序遍历+剪枝）
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def recur(root):
            if not root: return 0
            left = recur(root.left)
            if left == -1:return -1
            right = recur(root.right)
            if right == -1:return -1
            return max(left,right) + 1 if abs(left - right) <= 1 else -1
        return recur(root) != -1

#法二（先序遍历+深度计算）
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if not root: return True
        return abs(self.depth(root.left) - self.depth(root.right)) <= 1 and self.isBalanced(
            root.left) and self.isBalanced(root.right)

    def depth(self, root):
        if not root: return 0
        return max(self.depth(root.left), self.depth(root.right)) + 1

#从前序与中序遍历序列构造二叉树
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        def recur(root, left, right):
            # root: 当前子树根在 preorder 中的下标；[left, right]: 当前子树在 inorder 中的区间
            if left > right: return
            node = TreeNode(preorder[root])
            i = dic[preorder[root]]                    # 根节点在 inorder 中的位置
            node.left = recur(root + 1, left, i - 1)   # 左子树：preorder 根后一位 + inorder 左区间
            # 左子树长度 = i - left（inorder 中 [left, i-1] 的元素个数）
            # preorder 顺序为 根 → 左子树(i-left 个) → 右子树，故右子树根 = root + (i - left) + 1
            node.right = recur(i - left + root + 1, i + 1, right)
            return node

        dic, preorder = {}, preorder
        for i in range(len(inorder)):
            dic[inorder[i]] = i
        return recur(0, 0, len(inorder) - 1)

#二叉树的序列和反序列
import collections
class Codec:
    def serialize(self, root):
        if not root: return "[]"
        queue = collections.deque()
        queue.append(root)
        res = []
        while queue:
            node = queue.popleft()
            if node:
                res.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else: res.append("null")
        return '[' + ','.join(res) + ']'

    def deserialize(self, data):
        if data == "[]": return
        vals, i = data[1:-1].split(','), 1
        root = TreeNode(int(vals[0]))
        queue = collections.deque()
        queue.append(root)
        while queue:
            node = queue.popleft()
            if vals[i] != "null":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)
            i += 1
            if vals[i] != "null":
                node.right = TreeNode(int(vals[i]))
                queue.append(node.right)
            i += 1
        return root
#斐波那契数列
class Solution:
    def fib(self, n: int) -> int:
        a,b = 0 , 1
        for _ in range(n):
            a,b = b,a+b
        return a
#爬楼梯
class Solution:
    def climbStairs(self, n: int) -> int:
        a ,b = 1,1
        for _ in range(n-1):
            a,b = b,a+b
        return b
#一维数组的动态和
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        dp =[0] * len(nums)
        dp[0] = nums[0]
        for i in range(1,len(nums)):
            dp[i] = dp[i-1] + nums[i]
        return dp
#买卖股票的最佳时机
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cost , profit = float('+inf') , 0
        for price in prices:
            cost = min(cost,price)
            profit = max(profit,price - cost)
        return profit

#最小路径和
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if i == 0 and j == 0: continue
                elif i == 0: grid[i][j] = grid[i][j-1] + grid[i][j]
                elif j == 0: grid[i][j] = grid[i-1][j] + grid[i][j]
                else: grid[i][j] = min(grid[i-1][j],grid[i][j-1]) + grid[i][j]
        return grid[-1][-1]

#最大子数组和
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        for i in range(1,len(nums)):
            nums[i] += max(nums[i-1],0)
        return max(nums)

#打家劫舍
class Solution:
    def rob(self, nums: List[int]) -> int:
        cur, pre = 0, 0
        for num in nums:
            cur, pre = max(pre + num, cur), cur
        return cur
#打家劫舍2
class Solution:
    def rob(self, nums: [int]) -> int:
        def my_rob(nums):
            cur, pre = 0, 0
            for num in nums:
                cur, pre = max(pre + num, cur), cur
            return cur
        return max(my_rob(nums[:-1]),my_rob(nums[1:])) if len(nums) != 1 else nums[0]
#最长递增子数列
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if not nums: return 0
        dp = [1] * len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i]: # 如果要求非严格递增，将此行 '<' 改为 '<=' 即可。
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
#上题优化
class Solution:
    def lengthOfLIS(self, nums: [int]) -> int:
        tails, res = [0] * len(nums), 0
        for num in nums:
            i, j = 0, res
            while i < j:
                m = (i + j) // 2
                if tails[m] < num: i = m + 1 # 如果要求非严格递增，将此行 '<' 改为 '<=' 即可。
                else: j = m
            tails[i] = num
            if j == res: res += 1
        return res
#正则表达式匹配
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m,n = len(s)+1, len(p)+1
        dp = [[False]*n for _ in range(m)]
        dp[0][0] = True
        for j in range(2,n,2):
            dp[0][j] = dp[0][j-2] and p[j-1] == '*'
        for i in range(1,m):
            for j in range(1,n):
                if p[j - 1] == '*':
                    if dp[i][j - 2]: dp[i][j] = True
                    elif dp[i - 1][j] and s[i - 1] == p[j - 2]: dp[i][j] = True
                    elif dp[i - 1][j] and p[j - 2] == '.': dp[i][j] = True        # 3.
                else:
                    if dp[i - 1][j - 1] and s[i - 1] == p[j - 1]: dp[i][j] = True # 1.
                    elif dp[i - 1][j - 1] and p[j - 1] == '.': dp[i][j] = True    # 2.
        return dp[-1][-1]

#丑数2
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        res , a, b, c = [1] * n , 0, 0, 0
        for i in range(1,n):
            n1,n2,n3 = res[a]*2 ,res[b]*3 , res[c]*5
            res[i] = min(n1,n2,n3)
            if res[i] == n1: a+=1
            if res[i] == n2: b+=1
            if res[i] == n3: c+=1
        return res[-1]

#买卖股票的最佳时机 II
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        for i in range(1,len(prices)):
            tmp = prices[i] - prices[i-1]
            if tmp>0: profit+=tmp
        return profit

#搜索二维矩阵2
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i,j = len(matrix) - 1 , 0
        while i >= 0 and j< len(matrix[0]):
            if matrix[i][j] > target: i-=1
            elif matrix[i][j] < target:j+=1
            else : return True
        return False

#成最多水的容器
class Solution:
    def maxArea(self, height: list[int]) -> int:
        i,j,res = 0,len(height)-1,0
        while i<j:
            if height[i] < height[j]:
                res=max(res,height[i]*(j-i))
                i+=1
            else:
                res=max(res,height[j]*(j-i))
                j-=1
        return res

#最大数（贪心+快速排序）
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        def quick_sort(l, r):
            if l >= r: return
            i, j = l, r
            while i < j:
                while i < j and strs[j] + strs[l] >= strs[l] + strs[j]: j -= 1
                while i < j and strs[i] + strs[l] <= strs[l] + strs[i]: i += 1
                strs[i], strs[j] = strs[j], strs[i]

            strs[i], strs[l] = strs[l], strs[i]
            quick_sort(l, i - 1)
            quick_sort(i + 1, r)

        strs = [str(num) for num in nums]
        quick_sort(0, len(strs) - 1)
        if strs[-1] == "0":
            return "0"
        return ''.join(strs[::-1])

#用内置函数
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        def sort_rule(x, y):
            a, b = x + y, y + x
            if a < b:
                return 1
            elif a > b:
                return -1
            else:
                return 0

        strs = [str(num) for num in nums]
        strs.sort(key=cmp_to_key(sort_rule))
        if strs[0] == "0":
            return "0"
        return ''.join(strs)

#分发糖果
class Solution:
    def candy(self, ratings: List[int]) -> int:
        left = [1 for _ in range(len(ratings))]
        right = left[:]
        for i in range(1, len(ratings)):
            if ratings[i] > ratings[i - 1]: left[i] = left[i - 1] + 1
        count = left[-1]
        for i in range(len(ratings) - 2, -1, -1):
            if ratings[i] > ratings[i + 1]: right[i] = right[i + 1] + 1
            count += max(left[i], right[i])
        return count

#最多能完成的排序块
class Solution:
    def maxChunksToSorted(self, arr: list[int]) -> int:
        stack = []
        for num in arr:
            if stack and num < stack[-1]:
                head = stack.pop()
                while stack and num < stack[-1]:stack.pop()
                stack.append(head)
            else:
                stack.append(num)
        return len(stack)

#位一的个数
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            res += n&1
            n>>= 1
        return res

#法二
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            res+=1
            n&=(n-1)
        return res

#二的幂数
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        return  n>0 and n&(n-1) ==0

#两整数编码
class Solution:
    def getSum(self, a: int, b: int) -> int:
        x = 0xffffffff
        a, b = a & x, b & x
        # 循环，当进位为 0 时跳出
        while b != 0:
            # a, b = 非进位和, 进位
            a, b = (a ^ b), (a & b) << 1 & x
        return a if a <= 0x7fffffff else ~(a ^ x)

#只出现一次的数字
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        x = 0
        for num in nums:
            x ^= num
        return x

#只出现一次的数字二
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ones, twos = 0, 0
        for num in nums:
            ones = ones ^ num & ~twos
            twos = twos ^ num & ~ones
        return ones

#除了自身以外数组的乘积
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans , tmp = len(nums)*[1] , 1
        for i in range(1,len(nums)):
            ans[i] = nums[i-1] * ans[i-1]
        for i in range(len(nums)-2,-1,-1):
            tmp *= nums[i+1]
            ans[i] *= tmp
        return ans

#多数元素
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        votes = 0
        for num in nums:
            if votes == 0: x = num
            votes += 1 if num == x else -1
        return x
#整数拆分
class Solution:
    def integerBreak(self, n: int) -> int:
        if n<=3:return n-1
        a,b = n//3 ,n%3
        if b == 1: return int(math.pow(3,a-1)*4)
        if b == 2: return int(math.pow(3,a)*2)
        return int(math.pow(3,a))

#格雷编码
class Solution:
    def grayCode(self, n: int) -> list[int]:
        res, head = [0], 1
        for i in range(n):
            for j in range(len(res) - 1, -1, -1):
                res.append(head + res[j])
            head <<= 1
        return res
#找出游戏获胜者
class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        x = 0
        for i in range(2,n+1):
            x = (x+k)%i
        return x+1

#第n位数字
class Solution:
    def findNthDigit(self, n: int) -> int:
        digit,start,count = 1,1,9
        while n > count:
            n -= count
            digit += 1
            start *= 10
            count = 9*digit*start
        num = start + (n-1) // digit
        return int(str(num)[(n-1)%digit])
#数字1的个数
class Solution:
    def countDigitOne(self, n: int) -> int:
        res = 0
        digit = 1
        while digit <= n:
            high = n // (digit * 10)   # 高位部分
            cur = (n // digit) % 10    # 当前位
            low = n % digit            # 低位部分
            if cur == 0:
                res += high * digit
            elif cur == 1:
                res += high * digit + low + 1
            else:
                res += (high + 1) * digit
            digit *= 10
        return res
#两数之和
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            res = target - nums[i]
            if res in nums[i+1:]:
                return [i,nums[i+1:].index(res)+i+1]

#法二
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        result = {}
        for index,num in enumerate(nums):
            if target - num in result:
                return [result[target-num],index]
            else:
                result[num] = index

#定长字串中元音最大的数目
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        ans = vowel = 0
        for i,c in enumerate(s):
            if c in "aeiou":
                vowel += 1
            left = i-k+1
            if left < 0:
                continue
            ans = max(ans,vowel)
            if ans == k:
                break
            if s[left] in "aeiou":
                vowel -= 1
        return ans
#接雨水
class Solution:
    def trap(self, height: list[int]) -> int:
        ans = pre_max = duf_max = 0
        left , right = 0 ,len(height) - 1
        while left < right:
            pre_max = max(pre_max,height[left])
            duf_max = max(duf_max,height[right])
            if pre_max < duf_max:
                ans += pre_max - height[left]
                left += 1
            else:
                ans += duf_max - height[right]
                right -= 1
        return ans

#回文排列
class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        dic = defaultdict(int)
        for c in s:
            dic[c] += 1
        ood = 0
        for val in dic.values():
            if val % 2 == 1:
                ood += 1
                if ood > 1:
                    return False
        return True
#最长回文串
class Solution:
    def longestPalindrome(self, s: str) -> int:
        counter = collections.defaultdict(int)
        for c in s:
            counter[c] += 1
        res , odd = 0, 0
        for count in counter.values():
            rem = count % 2
            res += count - rem
            if rem == 1:odd = 1
        return res + odd

#将二叉搜索树转化为排序的双向链表
"""
# Definition for a Node.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""


class Solution:
    def treeToDoublyList(self, root: 'Optional[Node]') -> 'Optional[Node]':
        def dfs(cur):
            if not cur: return
            dfs(cur.left)
            if self.pre:
                self.pre.right, cur.left = cur, self.pre
            else:
                self.head = cur
            self.pre = cur
            dfs(cur.right)

        if not root: return
        self.pre = None
        dfs(root)
        self.head.left, self.pre.right = self.pre, self.head
        return self.head

#子数组最大平均数1
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        max_s = -inf
        s = 0
        for i,x in enumerate(nums):
            s+=x
            if i < k-1:
                continue
            max_s = max(max_s,s)
            s -= nums[i-k+1]
        return max_s/k
#大小为 K 且平均值大于等于阈值的子数组数目
class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        add = 0
        c = 0
        for i ,x in enumerate(arr):
            c +=x
            if i < k-1:
                continue
            if c/k >= threshold:
                add += 1
            c -= arr[i-k+1]
        return add

#半径为k的子数组平均值
class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
        avgs = [-1] * len(nums)
        s = 0
        for i, x in enumerate(nums):
            s += x
            if i < k * 2:
                continue
            avgs[i - k] = s // (k * 2 + 1)
            s -= nums[i - k * 2]
        return avgs

#分享k个连续糖果之后独特口味糖果的数量
class Solution:
    def shareCandies(self, candies: List[int], k: int) -> int:
        d = defaultdict(int)
        kinds = 0  # 种类
        ans = 0
        # 统计所有candies 数量, 种类
        for i, num in enumerate(candies):
            if not d[num]: kinds += 1
            d[num] += 1
        for i, num in enumerate(candies):
            # 入, 减去数量, 种类
            d[num] -= 1
            if not d[num]: kinds -= 1
            if i - k + 1 < 0: continue
            # 出
            if i - k + 1 > 0:
                if not d[candies[i - k]]: kinds += 1
                d[candies[i - k]] += 1
            # 更新
            ans = max(ans, kinds)
        return ans

#得到k个黑块的最小涂色次数
class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        add = k
        num = 0
        for i, x in enumerate(blocks):
            if x == "W":
                num += 1
            if i < k - 1:
                continue
            add = min(add, num)

            if blocks[i - k + 1] == "W":
                num -= 1

        return add
#几乎唯一子数组的最大和
class Solution:
    def maxSum(self, nums: List[int], m: int, k: int) -> int:
        ans = s = 0
        cnt = defaultdict(int)
        for i, x in enumerate(nums):
            # 1. 进入窗口
            s += x
            cnt[x] += 1

            left = i - k + 1
            if left < 0:  # 窗口大小不足 k
                continue

            # 2. 更新答案
            if len(cnt) >= m:
                ans = max(ans, s)

            # 3. 离开窗口
            out = nums[left]
            s -= out
            cnt[out] -= 1
            if cnt[out] == 0:
                del cnt[out]  # 保证 len(cnt) 不计入出现 0 次的元素

        return ans
#长度为k的子数组最大和
class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        ans = s = 0
        cnt = defaultdict(int)
        for i, x in enumerate(nums):
            # 1. 进入窗口
            s += x
            cnt[x] += 1

            left = i - k + 1
            if left < 0:  # 窗口大小不足 k
                continue

            # 2. 更新答案
            if len(cnt) == k:
                ans = max(ans, s)

            # 3. 离开窗口
            out = nums[left]
            s -= out
            cnt[out] -= 1
            if cnt[out] == 0:
                del cnt[out]  # 保证 len(cnt) 不计入出现 0 次的元素

        return ans

#可获得的最大点数
class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        n = len(cardPoints)
        m = n - k
        min_s = s = sum(cardPoints[:m])
        for i in range(m,n):
            s += cardPoints[i] - cardPoints[i-m]
            min_s = min(s,min_s)
        return sum(cardPoints) - min_s

#爱生气的书店老板
class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        s = [0, 0]
        max_s = 0

        for i, (c, g) in enumerate(zip(customers, grumpy)):
            s[g] += c
            left = i - minutes + 1
            if left < 0:
                continue
            max_s = max(max_s, s[1])
            if grumpy[left]:
                s[1] -= customers[left]
        return max_s + s[0]

#每个字符最多出现两次的最长子字符串
class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        ans = left = 0
        cut = defaultdict(int)
        for i , x in enumerate(s):
            cut[x] += 1
            while cut[x] > 2:
                cut[s[left]] -= 1
                left += 1
            ans = max(ans,i-left+1)
        return ans
#删掉一个元素以后全为一的子数组
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        ans = cnt0 = left = 0
        for right, x in enumerate(nums):
            cnt0 += 1 - x
            while cnt0 > 1:
                cnt0 -= 1 - nums[left]
                left += 1
            ans = max(ans, right - left)
        return ans

#水果成篮
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        ans = left = 0
        cut = defaultdict(int)
        for right , x in enumerate(fruits):
            cut[x] += 1
            while len(cut) > 2:
                out = fruits[left]
                cut[out] -= 1
                if cut[out] == 0:
                    del cut[out]
                left += 1
            ans = max(ans,right-left+1)
        return ans
#在排序数组中查找元素的第一个和最后一个位置
class Solution:
    def lower_bound(self,nums:list[int],target:int) -> int:
        left , right = 0 , len(nums) - 1
        while left <= right:
            mid = (left+right)//2
            if nums[mid] >= target:
                right = mid - 1
            else:
                left = mid + 1
        return left

    def searchRange(self, nums: list[int], target: int) -> list[int]:
        start = self.lower_bound(nums,target)
        if start == len(nums) or nums[start] != target:
            return [-1,-1]
        end = self.lower_bound(nums,target+1) -1
        return [start,end]

#搜索插入位置
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left , right = 0 , len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] >= target:
                right = mid - 1
            else:
                left = mid + 1
        return left
#两个数组之间的距离值
class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        arr2.sort()
        ans = 0
        for x in arr1:
            i = bisect_left(arr2, x - d)
            if i == len(arr2) or arr2[i] > x + d:
                ans += 1
        return ans
#比较字符串中最小字母出现频率
class Solution:
    def f(self,s):
            minimal = min(s)
            return s.count(minimal)
    def numSmallerByFrequency(self, queries: list[str], words: list[str]) -> list[int]:
        word_fre = []
        ans = []

        for word in words:
            word_fre.append(self.f(word))
        word_fre.sort()

        for query in queries:
            i = bisect_left(word_fre,self.f(query)+1)
            ans.append(len(words)-i)
        return ans

#每日温度
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        ans = [0] * n
        st = []
        for i, x in enumerate(temperatures):
            while st and x > temperatures[st[-1]]:
                j = st.pop()
                ans[j] = i - j
            st.append(i)
        return ans

#商店折扣后的最终价格
class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        st = []
        for i ,x in enumerate(prices):
            while st and prices[st[-1]] >= x:
                j = st.pop()
                prices[j] -= x
            st.append(i)
        return prices

#下一个最大元素1
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        idx = {x:i for i,x in enumerate(nums1)}
        ans = [-1] * len(nums1)
        st = []
        for x in reversed(nums2):
            while st and x >= st[-1]:
                st.pop()
            if st and x in idx:
                ans[idx[x]] = st[-1]
            st.append(x)
        return ans
#法二
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        idx = {x: i for i, x in enumerate(nums1)}
        ans = [-1] * len(nums1)
        st = []
        for x in nums2:
            while st and x > st[-1]:
                ans[idx[st.pop()]] = x
            if x in idx:
                st.append(x)
        return ans

#下一个最大元素2
class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [-1] * n
        st = []
        for i in range(2*n):
            x = nums[i%n]
            while st and x > nums[st[-1]]:
                ans[st.pop()] = x
            if i < n:
                st.append(i)
        return ans
#柱状图中最大矩阵
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        left = [-1] * n
        st = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] >= h:
                st.pop()
            if st:
                left[i] = st[-1]
            st.append(i)

        right = [n] * n
        st.clear()
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while st and heights[st[-1]] >= h:
                st.pop()
            if st:
                right[i] = st[-1]
            st.append(i)

        ans = 0
        for h, l, r in zip(heights, left, right):
            ans = max(ans, h * (r - l - 1))
        return ans
#化简
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        heights.append(-1)
        st = [-1]
        ans = 0
        for right, h in enumerate(heights):
            while len(st) > 1 and heights[st[-1]] >= h:
                i = st.pop()
                left = st[-1]
                ans = max(ans,heights[i]*(right-left-1))
            st.append(right)
        return ans

#子数组的最小值之和
class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)
        st, left = [], [-1] * n
        for i, x in enumerate(arr):
            while st and arr[st[-1]] >= x:
                st.pop()
            if st:
                left[i] = st[-1]
            st.append(i)

        right, st = [n] * n, []
        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] > arr[i]:
                st.pop()
            if st:
                right[i] = st[-1]
            st.append(i)
        ans = 0
        for i, (x, l, r) in enumerate(zip(arr, left, right)):
            ans = ans + (x * (r - i) * (i - l))
        return ans % (10 ** 9 + 7)
#优化
class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        arr.append(-1)
        ans , st = 0 ,[-1]
        for r ,x in enumerate(arr):
            while len(st) > 1 and arr[st[-1]] >= x:
                i = st.pop()
                ans += arr[i] *(i - st[-1]) * (r-i)
            st.append(r)
        return ans %(10**9 +7)

#移除k位数字
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        st = []
        remain = len(num) - k
        for i in num:
            while st and k and st[-1] > i:
                st.pop()
                k-=1
            st.append(i)
        return ''.join(st[:remain]).lstrip('0') or "0"

#找出最具竞争力的子序列
class Solution:
    def mostCompetitive(self, nums: List[int], k: int) -> List[int]:
        st = []
        for i ,x in enumerate(nums):
            while st and x < st[-1] and len(st) + len(nums) - i > k:
                st.pop()
            if len(st) < k:
                st.append(x)
        return st

#岛屿数量
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n, m = len(grid), len(grid[0])

        def dfs(i: int, j: int) -> None:
            if i < 0 or i >= n or j < 0 or j >= m or grid[i][j] != "1":
                return
            grid[i][j] = "0"
            dfs(i, j - 1)
            dfs(i, j + 1)
            dfs(i - 1, j)
            dfs(i + 1, j)

        ans = 0
        for i, x in enumerate(grid):
            for j, d in enumerate(x):
                if d == "1":
                    dfs(i, j)
                    ans += 1
        return ans
#岛屿最大面积
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])

        def dfs(i: int, j: int) -> int:
            area = 1
            grid[i][j] = 0
            for x, y in (i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j):
                if 0 <= x < n and 0 <= y < m and grid[x][y]:
                    area += dfs(x, y)
            return area

        ans = 0
        for i, x in enumerate(grid):
            for j, c in enumerate(x):
                if c:
                    ans = max(ans, dfs(i, j))
        return ans
#水域大小
class Solution:
    def pondSizes(self, land: List[List[int]]) -> List[int]:
        m, n = len(land), len(land[0])

        def dfs(x: int, y: int) -> int:
            cnt0 = 1
            land[x][y] = 1

            for i in range(x - 1, x + 2):
                for j in range(y - 1, y + 2):
                    if 0 <= i < m and 0 <= j < n and land[i][j] == 0:
                        cnt0 += dfs(i, j)
            return cnt0

        ans = []
        for i, x in enumerate(land):
            for j, c in enumerate(x):
                if c == 0:
                    ans.append(dfs(i, j))
        ans.sort()
        return ans

#岛屿数量
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                if x == 0:
                    continue
                if i == 0 or grid[i - 1][j] == 0:  # 上：出界或者是水
                    ans += 1
                if i == m - 1 or grid[i + 1][j] == 0:  # 下：出界或者是水
                    ans += 1
                if j == 0 or row[j - 1] == 0:  # 左：出界或者是水
                    ans += 1
                if j == n - 1 or row[j + 1] == 0:  # 右：出界或者是水
                    ans += 1
        return ans

#迷宫中离入口最近的出口
class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        m ,n = len(maze) , len(maze[0])
        vis = [[False]*n for _ in range(m)]
        sx , sy = entrance
        vis[sx][sy] = True
        q = [(sx,sy)]

        ans = 1
        while q:
            tmp = q
            q = []
            for i,j in tmp:
                for x,y in (i,j-1),(i,j+1) ,(i-1,j) ,(i+1,j):
                    if 0<= x<m and 0<= y< n and maze[x][y] == "." and not vis[x][y]:
                        if x == 0 or x == m-1 or y ==0 or y == n-1:
                            return ans
                        q.append((x,y))
                        vis[x][y] = True

            ans += 1
        return -1

#二级制矩阵中的最短路径
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0]:
            return -1
        n = len(grid)
        grid[0][0] = 1
        q = deque([(0, 0)])
        ans = 1
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                if i == j == n - 1:
                    return ans
                for x in range(i - 1, i + 2):
                    for y in range(j - 1, j + 2):
                        if 0 <= x < n and 0 <= y < n and grid[x][y] == 0:
                            grid[x][y] = 1
                            q.append((x, y))
            ans += 1
        return -1

#腐烂的橘子
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = 0
        q = []
        for i, x in enumerate(grid):
            for j, num in enumerate(x):
                if num == 2:
                    q.append((i, j))
                elif num == 1:
                    fresh += 1
        ans = 0
        while q and fresh:
            ans += 1
            tmp = q
            q = []
            for x, y in tmp:
                for i, j in (x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y):
                    if 0 <= i < m and 0 <= j < n and grid[i][j] == 1:
                        fresh -= 1
                        grid[i][j] = 2
                        q.append((i, j))

        return -1 if fresh else ans

#网络延迟时间
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        g = [[inf for _ in range(n)] for _ in range(n)]
        for x, y, d in times:
            g[x - 1][y - 1] = d

        dis = [inf] * n
        ans = dis[k - 1] = 0
        done = [False] * n
        while True:
            x = -1
            for i, ok in enumerate(done):
                if not ok and (x < 0 or dis[i] < dis[x]):
                    x = i
            if x < 0:
                return ans
            if dis[x] == inf:
                return -1
            ans = dis[x]
            done[x] = True
            for y, d in enumerate(g[x]):
                dis[y] = min(dis[y], dis[x] + d)
#法二
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        g = [[] for _ in range(n)]  # 邻接表
        for x, y, d in times:
            g[x - 1].append((y - 1, d))

        dis = [inf] * n
        dis[k - 1] = 0
        h = [(0, k - 1)]
        while h:
            dx, x = heappop(h)
            if dx > dis[x]:  # x 之前出堆过
                continue
            for y, d in g[x]:
                new_dis = dx + d
                if new_dis < dis[y]:
                    dis[y] = new_dis  # 更新 x 的邻居的最短路
                    heappush(h, (new_dis, y))
        mx = max(dis)
        return mx if mx < inf else -1
#并查集

class UnionFind:
    def __init__(self):
        """
        记录每个节点的父节点
        """
        self.father = {}

    def find(self, x):
        """
        查找根节点
        路径压缩
        """
        root = x

        while self.father[root] != None:
            root = self.father[root]

        # 路径压缩
        while x != root:
            original_father = self.father[x]
            self.father[x] = root
            x = original_father

        return root

    def merge(self, x, y, val):
        """
        合并两个节点
        """
        root_x, root_y = self.find(x), self.find(y)

        if root_x != root_y:
            self.father[root_x] = root_y

    def is_connected(self, x, y):
        """
        判断两节点是否相连
        """
        return self.find(x) == self.find(y)

    def add(self, x):
        """
        添加新节点
        """
        if x not in self.father:
            self.father[x] = None

#省份数量
class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:  # 一路爬到根
                parent[x] = parent[parent[x]]  # 路径减半，顺手把路压平
                x = parent[x]
            return x

        count = n  # 初始假设 n 个城市各自一个省
        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j] == 1:
                    ri, rj = find(i), find(j)
                    if ri != rj:  # 本来不连通才合并，否则会重复减 count
                        parent[ri] = rj
                        count -= 1
        return count

#所有可能的路径
class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        result = []
        path = []
        n = len(graph)

        # x：目前遍历的节点
        def DFS(graph, x):
            if x == n - 1:
                result.append(path[:])
                return

            for i in range(len(graph[x])):
                path.append(graph[x][i])
                DFS(graph, graph[x][i])
                path.pop()

        path.append(0)
        DFS(graph, 0)
        return result
