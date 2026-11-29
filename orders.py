from dataclasses import dataclass


class AlreadyShipped(ValueError):
    pass


@dataclass
class Order:
    status: str

    def cancel(self):
        if self.status == "shipped":
            raise AlreadyShipped("Order has already shipped")
        self.status = "canceled"
