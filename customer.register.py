
class DuplicateCustomerError(Exception):

    def __init__(self, customer_id):
        self.customer_id = customer_id
        super().__init__(f"Kund_id '{customer_id}' finns redan i registret.")


class Customer:

    def __init__(self, customer_id, name, email, city):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.city = city


    @property
    def customer(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Kund_id får inte vara tomt")
        self._customer_id = value.strip()


    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Namn får inte vara tomt.")
        self._name = value.strip()



        