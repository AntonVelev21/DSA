import pytest
from assembly_lines import assign_order, find_batch_pair


def return_assembly_lines():
    return {
       "line-1": {
           "supported_types": {"regular"},
           "capacity": 2,
           "orders": [],
       },
       "line-2": {
           "supported_types": {"regular", "cold"},
           "capacity": 2,
           "orders": [],
       },
    }


def return_order():
    return {
       "id": 101,
       "type": "regular",
       "item_count": 2,
    }


def return_orders():
    return [
        {"id": 201, "item_count": 6},
        {"id": 202, "item_count": 4},
        {"id": 203, "item_count": 8},
    ]


def test_selecting_a_supported_line():
    assembly_lines = return_assembly_lines()
    assembly_lines['line-2']['supported_types'].remove('regular')
    assert assign_order(assembly_lines=assembly_lines, order=return_order()) == 'line-1'


def test_selecting_the_least_busy_line():
    assembly_lines = return_assembly_lines()
    assembly_lines['line-1']['orders'].append(1000)
    assert assign_order(assembly_lines=assembly_lines, order=return_order()) == 'line-2'


def test_alphabetical_tie_breaking():
    assert assign_order(assembly_lines=return_assembly_lines(), order=return_order()) == 'line-1'


def test_full_assembly_lines():
    assembly_lines = return_assembly_lines()
    assembly_lines['line-1']['orders'].append(1000)
    assembly_lines['line-1']['orders'].append(1001)
    assembly_lines['line-2']['orders'].append(1003)
    assembly_lines['line-2']['orders'].append(1004)

    with pytest.raises(ValueError):
        assert assign_order(assembly_lines=assembly_lines, order=return_order())


def test_unsupported_order_types():
    order = return_order()
    order['type'] = 'unknown'

    with pytest.raises(ValueError):
        assert assign_order(assembly_lines=return_assembly_lines(), order=order)


def test_duplicate_order_ids():
    assembly_lines = return_assembly_lines()
    order = return_order()
    assembly_lines['line-1']['orders'].append(order['id'])

    with pytest.raises(ValueError):
        assert assign_order(assembly_lines=assembly_lines, order=order)


def test_no_matching_trolley_pair():
    assert find_batch_pair(orders=return_orders(), target=15) is None


def test_two_orders_with_equal_item_counts():
    orders = return_orders()
    orders[0]['item_count'] = 4

    assert find_batch_pair(orders=orders, target=8) == [201, 202]


def test_the_same_order_is_not_used_twice():
    assert find_batch_pair(orders=return_orders(), target=8) is None