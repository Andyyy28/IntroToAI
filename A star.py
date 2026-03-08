#SOLOMON, RUBY JEAN B.
#BSCS-3A
# A* ALGORITHM

import heapq

def a_star(graph, start, goal, heuristic):

    open_list = []
    heapq.heappush(open_list, (0, start))

    g_cost = {start: 0}
    parent = {start: None}

    while open_list:

        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for neighbor, cost in graph[current]:

            new_cost = g_cost[current] + cost

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                f_cost = new_cost + heuristic[neighbor]
                heapq.heappush(open_list, (f_cost, neighbor))
                parent[neighbor] = current

    return None


# EXAMPLE 1: City Navigation

print("=" * 55)
print("A* EXAMPLE 1: City Navigation")
print("=" * 55)

city_graph = {
    'Home': [('School', 2), ('Market', 5)],
    'School': [('Library', 4)],
    'Market': [('Library', 1)],
    'Library': []
}

heuristic1 = {
    'Home': 6,
    'School': 4,
    'Market': 2,
    'Library': 0
}

path1 = a_star(city_graph, 'Home', 'Library', heuristic1)

print("Shortest path:", path1)


# EXAMPLE 2: Game Map Pathfinding

print("\n" + "=" * 55)
print("A* EXAMPLE 2: Game Character Pathfinding")
print("=" * 55)

game_graph = {
    'Start': [('A', 1), ('B', 4)],
    'A': [('C', 2)],
    'B': [('C', 1)],
    'C': [('Goal', 3)],
    'Goal': []
}

heuristic2 = {
    'Start': 6,
    'A': 4,
    'B': 3,
    'C': 2,
    'Goal': 0
}

path2 = a_star(game_graph, 'Start', 'Goal', heuristic2)

print("Shortest path:", path2)