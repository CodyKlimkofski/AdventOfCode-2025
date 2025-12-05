class InventoryManager:
    def __init__(self):
        self.inventory = {}
        self.valid_inventory_ranges = []
    
    def add_item(self, item_name):
        self.inventory[item_name] = 0

    def remove_item(self, item_name):
        if item_name in self.inventory:
            del self.inventory[item_name]

    def has_item_by_name(self, item_name):
        if item_name in self.inventory:
            self.inventory[item_name] = 1
            return True
        return False
        
    def has_item_by_range(self, start, end):
        found = False
        for item_name in self.inventory.keys():
            if int(item_name) >= start and int(item_name) <= end:
                self.inventory[item_name] = 1
                found = True
        return found
    
    def add_valid_inventory_range(self, start, end):
        self.valid_inventory_ranges.append((start, end))

    def merge_overlapping_ranges(self):
        if not self.valid_inventory_ranges:
            return
        
        self.valid_inventory_ranges.sort(key=lambda x: x[0])
        merged_ranges = []
        current_start, current_end = self.valid_inventory_ranges[0]

        for start, end in self.valid_inventory_ranges[1:]:
            if start <= current_end:
                current_end = max(current_end, end)
            else:
                merged_ranges.append((current_start, current_end))
                current_start, current_end = start, end

        merged_ranges.append((current_start, current_end))
        self.valid_inventory_ranges = merged_ranges
    