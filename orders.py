from dataclasses import dataclass


class AlreadyShipped(ValueError):
    pass


@dataclass
class Order:
    status: str

    def cancel(self):
        self.status = "canceled"
