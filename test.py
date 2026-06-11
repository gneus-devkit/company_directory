from company_dir import directory

def main():
    company_directory = directory()
    while True:
        print("1. Create employee\n2. Print directory\n3. Save directory\n4. Load directory\n5. Encrypt directory\n6. Decrypt directory\n7. Delete employee\n8. Update employee\n9. Exit")
        choice = input("Enter your choice:")
        if choice == "1":
            company_directory.create_employee()
        elif choice == "2":
            company_directory.print_dir()
        elif choice == "3":
            company_directory.save()
        elif choice == "4":
            company_directory.load()
        elif choice == "5":
            company_directory.encrypt()
        elif choice == "6":
            company_directory.decrypt()
        elif choice == "7":
            emp_id = int(input("Enter employee ID to delete:"))
            company_directory.delete_employee(emp_id)
        elif choice == "8":
            emp_id = int(input("Enter employee ID to update:"))
            company_directory.update_employee(emp_id)
        elif choice == "9":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")
            
if __name__ == "__main__":
    main()

    