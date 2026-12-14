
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


    @property
    def email(self):
        return self._email


    @email.setter
    def email(self, value):
        cleaned = value.strip() if isinstance(value, str) else ""
        parts = cleaned.split("@")
        if len(parts) != 2 or not parts[0] or not parts[1]:
            raise ValueError(f"Ogiltig e-post måste innehålla \"@\" med text både före och efter.")
        self._email = cleaned


    @property
    def city(self):
        return self._city


    @city.setter
    def city(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Stad får inte vara tom.")
        self._city = value.strip()


    def get_type(self):
        """Metod som överskuggas i subklasserna för att sklija typerna åt"""
        return "okänd"

    def __str__(self):
        return f"[{self.customer_id}] {self.name} ({self.email}) {self.city}"



class PrivateCustomer(Customer):

    def __init__(self, customer_id, name, email, city, personal_id):
        super().__init__(customer_id, name, email, city)
        if not isinstance(personal_id, str) or not personal_id.strip():
            raise ValueError("Personnummer får inte vara tomt för privatkund.")
        self.personal_id = personal_id.strip()

    def get_type(self):
        return "privat"

    def __str__(self):
        return f"{super().__str__()}  Privat (Personnumnmer: {self.personal_id})"


class CompanyCustomer(Customer):

    def __init__(self, customer_id, name, email, city, företagsnummer):
        super().__init__(customer_id, name, email, city)
        if not isinstance(företagsnummer, str) or not företagsnummer.strip():
            raise ValueError("Företagsnummer får inte vara tomt för organisationen.")
        self.företagsnummer = företagsnummer.strip()

    def get_type(self):
        return "organisationen"

    def __str__(self):
        return f"{super().__str__()} Organisationen (Företagsnummer: {self.företagsnummer})"
    
        

class CustomerRegister:

    Customers = [
        "customer_type"
        "customer_id"
        "name"
        "email"
        "city"
        "personal_id"
        "företagsnummer"


    ]

    def __init__(self):
        self._customers = {}

    def add(self, customer):
        if customer.customer_id in self._customers:
            raise DuplicateCustomerError(customer.customer_id)
        self._customers[customer.customer_id] = customer

    def remove(self, customer_id):
        """Tar bort en kund på id och returnerar True vid träff"""

        if customer_id in self._customers:
            del self._customers[customer_id]
            return True
        return False

    def search_by_name(self, search_text):
        """Returnerar en lista med kunder vars namn innehåller söktexten."""
        query = search_text.strip().lower()
        if not query:
            return []
        return [c for c in self._customers.values() if query in c.name.lower()]

    def list_all(self):
        """Returnerar en lista med alla kunder."""
        return list(self._customers.values())


    

    



    

    



        