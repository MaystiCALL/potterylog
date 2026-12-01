# === Stage 13: Избранное ===
# Project: PotteryLog
class Favorite:
    def __init__(self, item_id):
        self.item_id = item_id
        self.favorited = False

    def toggle(self):
        self.favorited = not self.favorited

    def __repr__(self):
        return f"<Favorite item_id={self.item_id} favorited={self.favorited}>"


class PotteryLog:
    def __init__(self):
        self._favorites = {}

    def add_favorite(self, item_id):
        if item_id in self._favorites:
            self._favorites[item_id].toggle()
        else:
            self._favorites[item_id] = Favorite(item_id)

    def is_favorited(self, item_id):
        return self._favorites.get(item_id, Favorite(item_id)).favorited

    def favorite_list(self):
        return [item_id for item_id, fav in self._favorites.items() if fav.favorited]

    def __repr__(self):
        return f"<PotteryLog favorites={self.favorite_list()}>"
