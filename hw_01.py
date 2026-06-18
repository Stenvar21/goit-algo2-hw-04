import networkx as nx


def main():
    # Створюємо орієнтований граф
    G = nx.DiGraph()

    # 1. Додаємо зв'язки від віртуального Супер-джерела до Терміналів
    G.add_edge("SuperSource", "Термінал 1", capacity=float("inf"))
    G.add_edge("SuperSource", "Термінал 2", capacity=float("inf"))

    # 2. Зв'язки: Термінали -> Склади
    edges_terminals_warehouses = [
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),
    ]
    for u, v, c in edges_terminals_warehouses:
        G.add_edge(u, v, capacity=c)

    # 3. Зв'язки: Склади -> Магазини
    edges_warehouses_stores = [
        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магазин 3", 20),
        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),
        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),
        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]
    for u, v, c in edges_warehouses_stores:
        G.add_edge(u, v, capacity=c)

    # 4. З'єднуємо всі Магазини з віртуальним Супер-стоком
    for i in range(1, 15):
        G.add_edge(f"Магазин {i}", "SuperSink", capacity=float("inf"))

    # Розрахунок максимального потоку алгоритмом Едмондса-Карпа
    flow_value, flow_dict = nx.maximum_flow(
        G, "SuperSource", "SuperSink", flow_func=nx.algorithms.flow.edmonds_karp
    )

    print(f"Загальний максимальний потік мережі: {flow_value} одиниць\n")


if __name__ == "__main__":
    main()
