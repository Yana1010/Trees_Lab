
import json
from collections import deque, defaultdict
import sys

sys.setrecursionlimit(100000)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isSameTree(p, q):
    if p is None and q is None:
        return True

    if p is None or q is None:
        return False

    return (
        p.val == q.val
        and isSameTree(p.left, q.left)
        and isSameTree(p.right, q.right)
    )


def isSymmetric(root):
    def check(left, right):
        if left is None and right is None:
            return True

        if left is None or right is None:
            return False

        return (
            left.val == right.val
            and check(left.left, right.right)
            and check(left.right, right.left)
        )

    if root is None:
        return True

    return check(root.left, root.right)


def invertTree(root):
    if root is None:
        return None

    root.left, root.right = invertTree(root.right), invertTree(root.left)

    return root


def kthSmallest(root, k):
    stack = []
    current = root

    while current is not None or stack:
        while current is not None:
            stack.append(current)
            current = current.left

        current = stack.pop()
        k -= 1

        if k == 0:
            return current.val

        current = current.right


class Codec:
    def serialize(self, root):
        if root is None:
            return "[]"

        result = []
        queue = deque([root])

        while queue:
            node = queue.popleft()

            if node is None:
                result.append(None)
                continue

            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)

        while result and result[-1] is None:
            result.pop()

        return json.dumps(result)

    def deserialize(self, data):
        values = json.loads(data)

        if not values:
            return None

        root = TreeNode(values[0])
        queue = deque([root])
        index = 1

        while queue and index < len(values):
            node = queue.popleft()

            if index < len(values) and values[index] is not None:
                node.left = TreeNode(values[index])
                queue.append(node.left)

            index += 1

            if index < len(values) and values[index] is not None:
                node.right = TreeNode(values[index])
                queue.append(node.right)

            index += 1

        return root


def maxPathSum(root):
    max_sum = float("-inf")

    def calculate(node):
        nonlocal max_sum

        if node is None:
            return 0

        left = max(calculate(node.left), 0)
        right = max(calculate(node.right), 0)

        max_sum = max(max_sum, node.val + left + right)

        return node.val + max(left, right)

    calculate(root)

    return max_sum


def minCameraCover(root):
    cameras = 0

    def check(node):
        nonlocal cameras

        if node is None:
            return 1

        left = check(node.left)
        right = check(node.right)

        if left == 0 or right == 0:
            cameras += 1
            return 2

        if left == 2 or right == 2:
            return 1

        return 0

    if check(root) == 0:
        cameras += 1

    return cameras


def verticalTraversal(root):
    if root is None:
        return []

    nodes = []
    queue = deque([(root, 0, 0)])

    while queue:
        node, row, col = queue.popleft()

        nodes.append((col, row, node.val))

        if node.left:
            queue.append((node.left, row + 1, col - 1))

        if node.right:
            queue.append((node.right, row + 1, col + 1))

    nodes.sort()

    result = []
    previous_col = None

    for col, row, value in nodes:
        if col != previous_col:
            result.append([])
            previous_col = col

        result[-1].append(value)

    return result


def recoverFromPreorder(traversal):
    stack = []
    index = 0

    while index < len(traversal):
        depth = 0

        while index < len(traversal) and traversal[index] == "-":
            depth += 1
            index += 1

        value = 0

        while index < len(traversal) and traversal[index].isdigit():
            value = value * 10 + int(traversal[index])
            index += 1

        node = TreeNode(value)

        while len(stack) > depth:
            stack.pop()

        if stack:
            if stack[-1].left is None:
                stack[-1].left = node
            else:
                stack[-1].right = node

        stack.append(node)

    return stack[0] if stack else None


def buildTree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    index = 1

    while queue and index < len(values):
        node = queue.popleft()

        if index < len(values) and values[index] is not None:
            node.left = TreeNode(values[index])
            queue.append(node.left)

        index += 1

        if index < len(values) and values[index] is not None:
            node.right = TreeNode(values[index])
            queue.append(node.right)

        index += 1

    return root


def treeToList(root):
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node is None:
            result.append(None)
            continue

        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)

    while result and result[-1] is None:
        result.pop()

    return result


def main():
    print("1. Те саме дерево")

    p = buildTree([1, 2, 3])
    q = buildTree([1, 2, 3])
    print(isSameTree(p, q))

    print("\n2. Симетричне дерево")

    root = buildTree([1, 2, 2, 3, 4, 4, 3])
    print(isSymmetric(root))

    print("\n3. Інвертувати бінарне дерево")

    root = buildTree([4, 2, 7, 1, 3, 6, 9])
    print(treeToList(invertTree(root)))

    print("\n4. K-й найменший елемент у BST")

    root = buildTree([5, 3, 6, 2, 4, None, None, 1])
    print(kthSmallest(root, 3))

    print("\n5. Серіалізація та десеріалізація")

    root = buildTree([1, 2, 3, None, None, 4, 5])
    codec = Codec()

    serialized = codec.serialize(root)
    print("Серіалізоване дерево:", serialized)

    restored = codec.deserialize(serialized)
    print("Відновлене дерево:", treeToList(restored))

    print("\n6. Максимальна сума шляху")

    root = buildTree([-10, 9, 20, None, None, 15, 7])
    print(maxPathSum(root))

    print("\n7. Камери бінарного дерева")

    root = buildTree([0, 0, None, 0, 0])
    print(minCameraCover(root))

    print("\n8. Вертикальний обхід бінарного дерева")

    root = buildTree([3, 9, 20, None, None, 15, 7])
    print(verticalTraversal(root))

    print("\n9. Відновити дерево після Preorder Traversal")

    root = recoverFromPreorder("1-2--3--4-5--6--7")
    print(treeToList(root))


if __name__ == "__main__":
    main()
