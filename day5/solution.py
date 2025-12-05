from inventory_manager import InventoryManager

input = open('day5/input.txt', 'r').read().splitlines()

empty_index = input.index('')
ranges = input[:empty_index]
items = input[empty_index + 1:]

inventory_manager = InventoryManager()

for item in items:
    inventory_manager.add_item(item)

for r in ranges:
    parts = r.split('-')
    start = int(parts[0])
    end = int(parts[1])
    inventory_manager.has_item_by_range(start, end)
    inventory_manager.add_valid_inventory_range(start, end)

inventory_manager.merge_overlapping_ranges()

print(sum(inventory_manager.inventory.values()))
print(sum(end - start + 1 for start, end in inventory_manager.valid_inventory_ranges))