import pytest 
from inventory_manager import InventoryManager

@pytest.fixture()
def inventory_manager():
    return InventoryManager()

def test_add_item(inventory_manager):
    inventory_manager.add_item('sword')
    assert inventory_manager.inventory['sword'] == 0

def test_remove_item(inventory_manager):
    inventory_manager.add_item('shield')
    inventory_manager.remove_item('shield')
    assert 'shield' not in inventory_manager.inventory

def test_has_item_by_name(inventory_manager):
    inventory_manager.add_item('potion')
    assert inventory_manager.has_item_by_name('potion') == True
    inventory_manager.remove_item('potion')
    assert inventory_manager.has_item_by_name('potion') == False

def test_has_item_by_range(inventory_manager):
    inventory_manager.add_item('4')
    assert inventory_manager.has_item_by_range(3, 5) == True

def test_add_valid_inventory_range(inventory_manager):
    inventory_manager.add_valid_inventory_range(1, 5)
    assert inventory_manager.valid_inventory_ranges == [(1, 5)]

def test_merge_overlapping_ranges(inventory_manager):
    inventory_manager.add_valid_inventory_range(1, 5)
    inventory_manager.add_valid_inventory_range(4, 8)
    inventory_manager.add_valid_inventory_range(10, 12)
    inventory_manager.merge_overlapping_ranges()
    assert inventory_manager.valid_inventory_ranges == [(1, 8), (10, 12)]