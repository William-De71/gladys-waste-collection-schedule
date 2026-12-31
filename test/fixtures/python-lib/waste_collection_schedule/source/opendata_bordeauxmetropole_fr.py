import datetime

TITLE = "Bordeaux Métropole"
DESCRIPTION = "Test source: several towns, listed once"
URL = None


class Entry:
    def __init__(self, date, type, icon=None):
        self.date = date
        self.type = type
        self.icon = icon


class Source:
    def __init__(self, address, city):
        self._described = f"{address};{city}"

    def fetch(self):
        # The arguments it got, as the waste type: the tests read them back.
        return [Entry(datetime.date(2026, 10, 16), self._described)]
