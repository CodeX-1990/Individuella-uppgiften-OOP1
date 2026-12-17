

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
            customer_type = input("Ange kundtyp (privat/organisation): ").strip().lower()
            customer_id = input("Ange kund-ID: ")
            name = input("Ange namn: ")
            email = input("Ange e-post: ")
            city = input("Ange stad: ")

        
            try:
                if customer_type == "privat":
                    personal_id = input("Ange personnummer: ")
                    customer = PrivateCustomer(customer_id, name, email, city, personal_id)
                elif customer_type == "organisation":
                    företagsnummer = input("Ange företagsnummer: ")
                    customer = CompanyCustomer(customer_id, name, email, city, företagsnummer)
                else:
                    print("Ogiltig kundtyp. Välj 'privat' eller 'organisation'.")
                    continue

                register.add(customer)
                print(f"Lade till: {customer}")
            except (ValueError, DuplicateCustomerError) as error:
                print(f"Kunde inte lägga till kund: {error}")

    
    
        elif choice == "2":
            customer_id = input("Ange kund-id för att ta bort: ").strip()
            if register.remove(customer_id):
                print(f"Kund '{customer_id}' togs bort.")
            else:
                print(f"Kund '{customer_id}' saknas i registret.")

        elif choice == "3":
            query = input("Sök på namn: ")
            matches = register.search_by_name(query)
            if not matches:
                print("Inga träffar.")
            else:
                for customer in matches:
                    print(customer)


        elif choice == "4":
            customers = register.list_all()
            if not customers:
                print("Registret är tomt.")
            else:
                for customer in customers:
                    print(customer)


        elif choice == "5":
            register.save_to_csv(Csv_file)
            print(f"Registret sparades till '{Csv_file}'.")
            break
        elif choice == "6":
            register.load_from_csv(Csv_file)

        elif choice == "0":
            break
        else:
            print("Ogiltigt val.")


if __name__ == "__main__":
    main()