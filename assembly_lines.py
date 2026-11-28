from math import inf


def assign_order(assembly_lines: dict, order: dict) -> str:
    suitable_assembly_lines_names = set()

    for line, data in assembly_lines.items():
        if order['id'] in data['orders']:
            raise ValueError

        if order['type'] in data['supported_types'] and data['capacity'] > len(data['orders']):
            suitable_assembly_lines_names.add(line)

    if len(suitable_assembly_lines_names) > 1:
        suitable_assembly_lines = {line: data for line, data in assembly_lines.items() if line in suitable_assembly_lines_names}
        winners = []
        min_order_count = inf

        for line, data in suitable_assembly_lines.items():
            if len(data['orders']) < min_order_count:
                min_order_count = len(data['orders'])
                winners = [line]
            elif len(data['orders']) == min_order_count:
                winners.append(line)

        winner = sorted(winners)[0]
        assembly_lines[winner]['orders'].append(order['id'])
        return winner

    elif len(suitable_assembly_lines_names) == 1:
        winner = suitable_assembly_lines_names.pop()
        assembly_lines[winner]['orders'].append(order['id'])
        return winner

    else:
        raise ValueError



def find_batch_pair(orders, target):
    orders_and_items = {}

    for order in orders:
        item_count = order['item_count']
        missing_count = target - item_count
        if missing_count in orders_and_items:
            return [orders_and_items[missing_count], order['id']]
        if item_count not in orders_and_items:
            orders_and_items[item_count] = order['id']

    return None

