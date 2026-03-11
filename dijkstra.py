import heapq

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous


def reconstruct_path(previous, start, end):
    path = []
    current = end

    while current is not None:
        path.insert(0, current)
        current = previous[current]

    return path if path[0] == start else None


if __name__ == "__main__":

    graph = {
        "Istanbul": [("Kocaeli", 110), ("Tekirdag", 135), ("Yalova", 75), ("Bursa", 155)],
        "Kocaeli": [("Istanbul", 110), ("Sakarya", 40)],
        "Sakarya": [("Kocaeli", 40), ("Bilecik", 100)],
        "Bilecik": [("Sakarya", 100), ("Eskisehir", 80)],
        "Eskisehir": [("Bilecik", 80), ("Afyonkarahisar", 130)],
        "Afyonkarahisar": [("Eskisehir", 130)],
        "Tekirdag": [("Istanbul", 135)],
        "Yalova": [("Istanbul", 75)],
        "Bursa": [("Istanbul", 155)]
    }

    start_city = "Istanbul"
    end_city = "Afyonkarahisar"

    distances, previous = dijkstra(graph, start_city)
    path = reconstruct_path(previous, start_city, end_city)

    print(f"Shortest path from {start_city} to {end_city}: {path}")
    print(f"Total distance: {distances[end_city]} km")