from collections import deque

def tree_by_levels(node):
    if node is None:
        return []
    result = []
    queue = deque([node])

    while queue:
        current_node = queue.popleft()
        result.append(current_node.value)
        if current_node.left is not None:
            queue.append(current_node.left)
        if current_node.right is not None:
            queue.append(current_node.right)
    return result
