import random

class TicketGenerator:
    def generate_ticket(self):
        ticket = [[0]*9 for _ in range(3)]

        column_ranges = [
            range(1, 10), range(10, 20), range(20, 30),
            range(30, 40), range(40, 50), range(50, 60),
            range(60, 70), range(70, 80), range(80, 91)
        ]

        for col in range(9):
            nums = random.sample(column_ranges[col], 3)
            for row in range(3):
                ticket[row][col] = nums[row]

        for row in range(3):
            cols = list(range(9))
            random.shuffle(cols)
            for col in cols[5:]:
                ticket[row][col] = 0

        return ticket


class NumberCaller:
    def __init__(self):
        self.remaining = list(range(1, 91))
        random.shuffle(self.remaining)

    def call(self):
        return self.remaining.pop() if self.remaining else None


class TambolaGame:
    def __init__(self):
        self.ticket = TicketGenerator().generate_ticket()
        self.marked = [[False]*9 for _ in range(3)]
        self.called_numbers = set()
        self.caller = NumberCaller()
        self.claimed = set()

    # ------------------ CORE ACTIONS ------------------

    def call_number(self):
        number = self.caller.call()
        if number:
            self.called_numbers.add(number)
        return number

    def mark_number(self, number):
        if number not in self.called_numbers:
            return False

        for i in range(3):
            for j in range(9):
                if self.ticket[i][j] == number:
                    self.marked[i][j] = True
                    return True
        return False

    # ------------------ VALIDATIONS ------------------

    def row_complete(self, row):
        return all(
            self.ticket[row][c] == 0 or self.marked[row][c]
            for c in range(9)
        )

    def total_marked(self):
        return sum(
            self.marked[i][j]
            for i in range(3)
            for j in range(9)
            if self.ticket[i][j] != 0
        )

    def validate_claim(self, claim):
        rules = {
            "Early Five": self.total_marked() >= 5,
            "Top Line": self.row_complete(0),
            "Middle Line": self.row_complete(1),
            "Bottom Line": self.row_complete(2),
            "Full House": self.total_marked() == 15
        }
        if claim in self.claimed:
            return False

        valid = rules.get(claim, False)
        if valid:
            self.claimed.add(claim)
        return valid

    # ------------------ STATE ------------------

    def state(self):
        return {
            "ticket": self.ticket,
            "marked": self.marked,
            "called_numbers": list(self.called_numbers),
            "claimed": list(self.claimed)
        }
