

from customer_register import (
    CustomerRegister,
    PrivateCustomer,
    DuplicateCustomerError,
    CompanyCustomer,

)

Csv_file = "customers.csv"


def main():
    register = CustomerRegister()
    register.load_from_csv(Csv_file)

    while True:
        print("\n Kundregister:")
        print("1. Lägg till kund")
        print("2. Ta bort kund")
        print("3. Sök kund på namn")
        print("4. Lista alla kunder")
        print("5. Spara och avsluta")

        choice = input("Välj: ").strip()

        if choice == "1":
            customer_type = input("Ange kundtyp (privat/organisationen): ").strip().lower()
            customer_id = input("Ange kund-ID: ")
            name = input("Ange namn: ")
            email = input("Ange e-post: ")
            city = input("Ange stad: ")

        
        try:
            if customer_type == "privat":
                personal_id = input("Ange personnummer: ")
                customer = PrivateCustomer(customer_id, name, email, city, personal_id)
            elif customer_type == "organisationen":
                företagsnummer = input("Ange företagsnummer: ")
                customer = CompanyCustomer(customer_id, name, email, city, företagsnummer)
            else:
                print("Ogiltig kundtyp. Välj 'privat' eller 'organisationen'.")
                continue

            register.add(customer)
            print(f"Lade till: {customer}")
        except (ValueError, DuplicateCustomerError) as error:
            print(f"Kunde inte lägga till kund: {error}")

        