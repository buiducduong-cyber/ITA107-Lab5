# Bài 1 - Graph Traversal cơ bản
from collections import deque
print("========== BÀI 1 - GRAPH TRAVERSAL CƠ BẢN ==========")
def build_graph(edges, directed=False):
    """
    Xây dựng đồ thị từ danh sách cạnh

    Input:
        edges: list các tuple (u, v)
        directed: True nếu đồ thị có hướng, False nếu vô hướng

    Output:
        graph: dictionary biểu diễn đồ thị
    """

    graph = {}

    # Duyệt qua từng cạnh
    for u, v in edges:

        # Khởi tạo đỉnh nếu chưa tồn tại
        if u not in graph:
            graph[u] = []

        if v not in graph:
            graph[v] = []

        # Thêm cạnh u -> v
        graph[u].append(v)

        # Nếu là đồ thị vô hướng, thêm cạnh ngược lại
        if not directed:
            graph[v].append(u)

    return graph


# Test hàm build_graph
print("========== HÀM 1: BUILD GRAPH ==========")

# Test 1: Đồ thị vô hướng
edges1 = [
    ('A', 'B'),
    ('A', 'C'),
    ('B', 'D'),
    ('C', 'D'),
    ('D', 'E')
]

graph1 = build_graph(edges1)

print("Test 1 - Đồ thị vô hướng:")
for vertex, neighbors in graph1.items():
    print(f"{vertex}: {neighbors}")

# Test 2: Đồ thị có hướng
graph2 = build_graph(edges1, directed=True)

print("\nTest 2 - Đồ thị có hướng:")
for vertex, neighbors in graph2.items():
    print(f"{vertex}: {neighbors}")


# HÀM 2 - BFS (BREADTH FIRST SEARCH)
def bfs(graph, start):
    """
    BFS - Duyệt đồ thị theo chiều rộng

    Chiến lược:
    1. Dùng Queue để lưu đỉnh cần thăm
    2. Dùng visited để tránh thăm lại
    3. Lấy phần tử đầu queue và duyệt lần lượt theo lớp

    Input:
        graph: dictionary đồ thị
        start: đỉnh bắt đầu

    Output:
        result: danh sách thứ tự duyệt
    """

    visited = set()
    queue = deque([start])

    visited.add(start)
    result = []

    while queue:

        # FIFO - lấy phần tử đầu queue
        vertex = queue.popleft()
        result.append(vertex)

        # Duyệt các đỉnh kề
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


# Test BFS
print("\n========== HÀM 2: BFS ==========")

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Test 1
result = bfs(graph, 'A')
print("Test 1 - BFS từ A:", result)

# Test 2
result2 = bfs(graph, 'D')
print("Test 2 - BFS từ D:", result2)


# HÀM 3 - DFS RECURSIVE
def dfs_recursive(graph, start, visited=None, result=None):
    """
    DFS - Duyệt đồ thị theo chiều sâu bằng đệ quy

    Chiến lược:
    1. Đánh dấu đỉnh hiện tại đã thăm
    2. Thêm vào kết quả
    3. Gọi đệ quy cho từng đỉnh kề chưa thăm

    Input:
        graph: dictionary đồ thị
        start: đỉnh bắt đầu

    Output:
        result: thứ tự duyệt DFS
    """

    # Khởi tạo lần gọi đầu tiên
    if visited is None:
        visited = set()

    if result is None:
        result = []

    # Đánh dấu đã thăm
    visited.add(start)
    result.append(start)

    # Gọi đệ quy cho neighbor chưa thăm
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, result)

    return result


# Test DFS
print("\n========== HÀM 3: DFS RECURSIVE ==========")

# Test 1
dfs1 = dfs_recursive(graph, 'A')
print("Test 1 - DFS từ A:", dfs1)

# Test 2
dfs2 = dfs_recursive(graph, 'C')
print("Test 2 - DFS từ C:", dfs2)



# HÀM 4 - CONNECTED COMPONENTS
def count_connected_components(graph):
    """
    Đếm số thành phần liên thông trong đồ thị

    Chiến lược:
    1. Duyệt tất cả các đỉnh
    2. Nếu đỉnh chưa visited:
        - Chạy BFS từ đỉnh đó
        - Toàn bộ đỉnh tìm được là 1 component
    3. Mỗi lần BFS = 1 component mới

    Input:
        graph: dictionary đồ thị

    Output:
        count: số lượng components
        components: danh sách các component
    """

    visited = set()
    components = []

    # BFS helper
    def bfs_component(start):

        queue = deque([start])
        visited.add(start)
        component = []

        while queue:

            vertex = queue.popleft()
            component.append(vertex)

            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return component

    # Duyệt tất cả đỉnh
    for vertex in graph:
        if vertex not in visited:
            component = bfs_component(vertex)
            components.append(component)

    return len(components), components


# Test Connected Components
print("\n========== HÀM 4: CONNECTED COMPONENTS ==========")

# Test 1: 1 component
graph_cc1 = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A'],
    'D': ['B']
}

count1, comps1 = count_connected_components(graph_cc1)

print("Test 1 - 1 component")
print("Số components:", count1)

for i, comp in enumerate(comps1, 1):
    print(f"Component {i}: {comp}")


# Test 2: 3 components
graph_cc2 = {
    'A': ['B'],
    'B': ['A'],
    'C': ['D', 'E'],
    'D': ['C'],
    'E': ['C'],
    'F': []
}

count2, comps2 = count_connected_components(graph_cc2)

print("\nTest 2 - 3 components")
print("Số components:", count2)

for i, comp in enumerate(comps2, 1):
    print(f"Component {i}: {comp}")



# Bài 2 - Cycle Detection
import heapq
print("\n========== BÀI 2 - CYCLE DETECTION ==========")
# PHẦN A - PHÁT HIỆN CHU TRÌNH ĐỒ THỊ VÔ HƯỚNG
def has_cycle_undirected(graph):
    """
    Phát hiện chu trình trong đồ thị vô hướng

    Chiến lược:
    - Dùng DFS với biến parent
    - Nếu gặp đỉnh đã visited và không phải parent
      => tồn tại chu trình

    Tại sao cần parent?
    Vì đồ thị vô hướng có cạnh 2 chiều.
    Ví dụ A-B nghĩa là A→B và B→A.
    Khi đi từ A sang B, nếu B nhìn thấy A thì
    không được coi là chu trình vì đó là cạnh vừa đi qua.
    """

    visited = set()

    def dfs(vertex, parent):

        # Đánh dấu đã thăm
        visited.add(vertex)

        # Duyệt các đỉnh kề
        for neighbor in graph[vertex]:

            # Nếu chưa thăm thì tiếp tục DFS
            if neighbor not in visited:
                if dfs(neighbor, vertex):
                    return True

            # Nếu đã thăm và không phải đỉnh cha
            elif neighbor != parent:
                return True

        return False

    # Kiểm tra tất cả component (đồ thị có thể không liên thông)
    for vertex in graph:
        if vertex not in visited:
            if dfs(vertex, None):
                return True

    return False


# TEST PHẦN A
print("========== PHẦN A: UNDIRECTED GRAPH ==========")

# Test 1: Có chu trình
graph1 = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

print("Test 1 (có chu trình):", has_cycle_undirected(graph1))

# Test 2: Không có chu trình
graph2 = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1]
}

print("Test 2 (không có chu trình):", has_cycle_undirected(graph2))

# Test 3: Nhiều component, có chu trình
graph3 = {
    0: [1],
    1: [0],
    2: [3, 4],
    3: [2, 4],
    4: [2, 3]
}

print("Test 3 (multiple components):", has_cycle_undirected(graph3))



# PHẦN B - PHÁT HIỆN CHU TRÌNH ĐỒ THỊ CÓ HƯỚNG
def has_cycle_directed(graph):
    """
    Phát hiện chu trình trong đồ thị có hướng

    Three-color approach

    WHITE = chưa thăm
    GRAY = đang xử lý (recursion stack)
    BLACK = xử lý xong

    Nếu gặp GRAY => có back edge => có chu trình
    """

    WHITE, GRAY, BLACK = 0, 1, 2

    # Ban đầu tất cả đều chưa thăm
    color = {vertex: WHITE for vertex in graph}

    def dfs(vertex):

        # Đang xử lý
        color[vertex] = GRAY

        # Duyệt neighbor
        for neighbor in graph[vertex]:

            # Nếu đang GRAY -> có chu trình
            if color[neighbor] == GRAY:
                return True

            # Nếu chưa thăm
            if color[neighbor] == WHITE:
                if dfs(neighbor):
                    return True

        # Xử lý xong
        color[vertex] = BLACK

        return False

    # Kiểm tra tất cả đỉnh
    for vertex in graph:
        if color[vertex] == WHITE:
            if dfs(vertex):
                return True

    return False


# TEST PHẦN B
print("\n========== PHẦN B: DIRECTED GRAPH ==========")

# Test 1: Có chu trình
graph_d1 = {
    'A': ['B'],
    'B': ['C'],
    'C': ['A']
}

print("Test 1 (A→B→C→A):", has_cycle_directed(graph_d1))

# Test 2: DAG
graph_d2 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D'],
    'D': []
}

print("Test 2 (DAG):", has_cycle_directed(graph_d2))

# Test 3: Cross edge
graph_d3 = {
    'A': ['B'],
    'B': ['C'],
    'C': [],
    'D': ['C']
}

print("Test 3 (cross edge):", has_cycle_directed(graph_d3))



# PHẦN C - SO SÁNH HAI PHƯƠNG PHÁP
def compare_cycle_detection():
    """
    So sánh cycle detection giữa đồ thị
    vô hướng và có hướng
    """

    print("\n" + "=" * 60)
    print("SO SÁNH CYCLE DETECTION")
    print("=" * 60)

    # -----------------------------------
    print("\n[1] ĐỒ THỊ VÔ HƯỚNG")

    undirected = {
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C': ['A', 'D'],
        'D': ['B', 'C']
    }

    print("Có chu trình:", has_cycle_undirected(undirected))

    # -----------------------------------
    print("\n[2] ĐỒ THỊ CÓ HƯỚNG")

    directed = {
        'A': ['B'],
        'B': ['C'],
        'C': ['D'],
        'D': ['B']
    }

    print("Có chu trình:", has_cycle_directed(directed))

    # -----------------------------------
    print("\n[3] SO SÁNH")

    print("Đồ thị vô hướng:")
    print("- Kiểm tra neighbor != parent")
    print("- Tránh nhầm cạnh quay lại cha là chu trình")

    print("\nĐồ thị có hướng:")
    print("- Dùng 3 trạng thái WHITE/GRAY/BLACK")
    print("- Nếu gặp đỉnh GRAY => back edge => chu trình")

    print("\nGiống nhau:")
    print("- Đều dùng DFS")
    print("- Độ phức tạp O(V + E)")


# Chạy phần so sánh
compare_cycle_detection()




# Bài 3 - Topological Sort
print("\n========== BÀI 3 - TOPOLOGICAL SORT ==========")
# HÀM KIỂM TRA CHU TRÌNH ĐỒ THỊ CÓ HƯỚNG
# (dùng lại từ bài trước)

def has_cycle_directed(graph):

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {vertex: WHITE for vertex in graph}

    def dfs(vertex):

        color[vertex] = GRAY

        for neighbor in graph[vertex]:

            if color[neighbor] == GRAY:
                return True

            if color[neighbor] == WHITE:
                if dfs(neighbor):
                    return True

        color[vertex] = BLACK
        return False

    for vertex in graph:
        if color[vertex] == WHITE:
            if dfs(vertex):
                return True

    return False



# PHẦN A - TOPOLOGICAL SORT BẰNG DFS
def topological_sort_dfs(graph):
    """
    Topological Sort bằng DFS (Post-order)

    Chiến lược:
    1. Kiểm tra chu trình
    2. DFS từng đỉnh chưa thăm
    3. Sau khi xử lý hết neighbors thì push vào stack
    4. Đảo ngược stack
    """

    # Chỉ DAG mới topo sort được
    if has_cycle_directed(graph):
        return None

    visited = set()
    stack = []

    def dfs(vertex):

        # Đánh dấu visited
        visited.add(vertex)

        # Duyệt neighbors
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                dfs(neighbor)

        # Post-order: thêm sau cùng
        stack.append(vertex)

    # DFS toàn bộ đồ thị
    for vertex in graph:
        if vertex not in visited:
            dfs(vertex)

    # Đảo ngược
    return stack[::-1]


# TEST PHẦN A
print("========== PHẦN A: TOPO SORT DFS ==========")

graph1 = {
    'A': ['C'],
    'B': ['C', 'D'],
    'C': ['E'],
    'D': ['F'],
    'E': ['H', 'F'],
    'F': ['G'],
    'G': [],
    'H': []
}

print("Topo Sort DFS:", topological_sort_dfs(graph1))



# PHẦN B - TOPOLOGICAL SORT KAHN ALGORITHM
def topological_sort_kahn(graph):
    """
    Topological Sort bằng Kahn Algorithm

    Chiến lược:
    1. Tính in-degree
    2. Đưa các đỉnh in-degree = 0 vào queue
    3. BFS
    4. Nếu chưa duyệt hết => có chu trình
    """

    # Tính in-degree
    in_degree = {vertex: 0 for vertex in graph}

    for vertex in graph:
        for neighbor in graph[vertex]:
            in_degree[neighbor] += 1

    # Queue chứa các đỉnh bậc vào = 0
    queue = deque()

    for vertex in in_degree:
        if in_degree[vertex] == 0:
            queue.append(vertex)

    result = []

    # BFS
    while queue:

        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph[vertex]:
            in_degree[neighbor] -= 1

            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # Nếu chưa duyệt hết -> cycle
    if len(result) != len(graph):
        return None

    return result


# TEST PHẦN B
print("\n========== PHẦN B: KAHN ALGORITHM ==========")

print("Topo Sort Kahn:", topological_sort_kahn(graph1))



# PHẦN C - COURSE SCHEDULE

# Bài toán 1 - Có học hết được không?
def can_finish(num_courses, prerequisites):
    """
    Kiểm tra có thể hoàn thành tất cả môn học không

    prerequisites [a,b]
    nghĩa là phải học b trước a
    """

    # Tạo đồ thị
    graph = {i: [] for i in range(num_courses)}

    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # Nếu có cycle -> không học hết được
    return not has_cycle_directed(graph)



# Bài toán 2 - Tìm thứ tự học hợp lệ
def find_order(num_courses, prerequisites):
    """
    Tìm thứ tự học hợp lệ

    Nếu có chu trình -> return []
    """

    # Tạo đồ thị
    graph = {i: [] for i in range(num_courses)}

    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # Topological sort
    result = topological_sort_kahn(graph)

    if result is None:
        return []

    return result



# TEST COURSE SCHEDULE
print("\n========== PHẦN C: COURSE SCHEDULE ==========")

# Test 1: Có thể học hết
n1 = 4
prereqs1 = [
    [1, 0],
    [2, 0],
    [3, 1],
    [3, 2]
]

print("Test 1")
print("Can finish:", can_finish(n1, prereqs1))
print("Order:", find_order(n1, prereqs1))


# Test 2: Có chu trình
n2 = 2
prereqs2 = [
    [1, 0],
    [0, 1]
]

print("\nTest 2")
print("Can finish:", can_finish(n2, prereqs2))
print("Order:", find_order(n2, prereqs2))