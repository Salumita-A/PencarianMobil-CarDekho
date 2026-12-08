class SearchStrategy:
    def search(self, data, target):
        raise NotImplementedError


class LinearSearch(SearchStrategy):
    def search(self, data, target):
        target = target.strip().lower()
        langkah = 0
        for i in range(len(data)):
            langkah += 1
            if str(data[i]["name"]).strip().lower() == target:
                return data[i], langkah
        return None, langkah


class BinarySearch(SearchStrategy):
    def search(self, data, target):
        return self._rekursif(data, target.strip().lower(), 0, len(data) - 1, 0)

    def _rekursif(self, data, target, low, high, langkah):
        if low > high:
            return None, langkah

        mid = (low + high) // 2
        mid_val = str(data[mid]["name"]).strip().lower()
        langkah += 1

        if mid_val == target:
            return data[mid], langkah
        elif mid_val < target:
            return self._rekursif(data, target, mid + 1, high, langkah)
        else:
            return self._rekursif(data, target, low, mid - 1, langkah)


class ShowroomContext:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def cari(self, data, target):
        return self.strategy.search(data, target)