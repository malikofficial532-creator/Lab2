# -*- coding: utf-8 -*-

class Item:
    """DO NOT CHANGE THIS CLASS - as per requirements"""
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality
    
    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class ItemUpdateStrategy:
    """Base strategy for updating items"""
    
    def update(self, item):
        """Update the item's quality and sell_in"""
        self._decrease_sell_in(item)
        self._update_quality(item)
    
    def _decrease_sell_in(self, item):
        """Decrease sell_in by 1"""
        item.sell_in -= 1
    
    def _update_quality(self, item):
        """Override this method in subclasses"""
        raise NotImplementedError
    
    def _increase_quality(self, item, amount=1):
        """Safely increase quality without exceeding 50"""
        item.quality = min(50, item.quality + amount)
    
    def _decrease_quality(self, item, amount=1):
        """Safely decrease quality without going below 0"""
        item.quality = max(0, item.quality - amount)


class NormalItemStrategy(ItemUpdateStrategy):
    """Strategy for normal items that degrade"""
    
    def _update_quality(self, item):
        if item.sell_in >= 0:
            self._decrease_quality(item, 1)
        else:
            # Quality degrades twice as fast after sell_in date
            self._decrease_quality(item, 2)


class AgedBrieStrategy(ItemUpdateStrategy):
    """Strategy for Aged Brie - increases in quality over time"""
    
    def _update_quality(self, item):
        if item.sell_in >= 0:
            self._increase_quality(item, 1)
        else:
            # Quality increases twice as fast after sell_in date
            self._increase_quality(item, 2)


class BackstagePassStrategy(ItemUpdateStrategy):
    """Strategy for Backstage passes - complex quality rules"""
    
    def _update_quality(self, item):
        if item.sell_in < 0:
            # Concert has passed, quality drops to 0
            item.quality = 0
        elif item.sell_in < 5:
            # Less than 5 days: quality increases by 3
            self._increase_quality(item, 3)
        elif item.sell_in < 10:
            # Less than 10 days: quality increases by 2
            self._increase_quality(item, 2)
        else:
            # More than 10 days: quality increases by 1
            self._increase_quality(item, 1)


class SulfurasStrategy(ItemUpdateStrategy):
    """Strategy for Sulfuras - legendary item, never changes"""
    
    def update(self, item):
        # Sulfuras never changes - override entire update method
        pass


class ConjuredItemStrategy(ItemUpdateStrategy):
    """Strategy for Conjured items - degrade twice as fast"""
    
    def _update_quality(self, item):
        if item.sell_in >= 0:
            self._decrease_quality(item, 2)
        else:
            # Quality degrades 4x as fast after sell_in date
            self._decrease_quality(item, 4)


class ItemStrategyFactory:
    """Factory to create appropriate strategy for each item"""
    
    @staticmethod
    def create_strategy(item_name):
        """Return the appropriate strategy based on item name"""
        if item_name == "Aged Brie":
            return AgedBrieStrategy()
        elif item_name == "Backstage passes to a TAFKAL80ETC concert":
            return BackstagePassStrategy()
        elif item_name == "Sulfuras, Hand of Ragnaros":
            return SulfurasStrategy()
        elif item_name.startswith("Conjured"):
            return ConjuredItemStrategy()
        else:
            return NormalItemStrategy()


class GildedRose(object):
    """Main class - DO NOT CHANGE items attribute as per requirements"""
    
    def __init__(self, items):
        self.items = items
        self.strategy_factory = ItemStrategyFactory()
    
    def update_quality(self):
        """Update quality for all items using appropriate strategies"""
        for item in self.items:
            strategy = self.strategy_factory.create_strategy(item.name)
            strategy.update(item)