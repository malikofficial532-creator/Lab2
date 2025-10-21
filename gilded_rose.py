# -*- coding: utf-8 -*-

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
    for item in self.items:
        if item.name != "Sulfuras, Hand of Ragnaros":
            # Decrease sell_in for all non-Sulfuras items
            item.sell_in -= 1

            if item.name == "Aged Brie":
                # Aged Brie increases in quality
                if item.quality < 50:
                    item.quality += 1
                    if item.sell_in < 0 and item.quality < 50:
                        item.quality += 1

            elif item.name == "Backstage passes to a TAFKAL80ETC concert":
                # Backstage passes increase in quality as sell_in approaches
                if item.quality < 50:
                    item.quality += 1
                    if item.sell_in < 10 and item.quality < 50:
                        item.quality += 1
                    if item.sell_in < 5 and item.quality < 50:
                        item.quality += 1
                if item.sell_in < 0:
                    # After concert, quality drops to 0
                    item.quality = 0

            else:
                # Normal items degrade in quality
                if item.quality > 0:
                    item.quality -= 1
                    if item.sell_in < 0 and item.quality > 0:
                        item.quality -= 1
