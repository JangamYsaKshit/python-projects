
# Project 3: Bank Transaction & Fraud Monitoring System
# Project Goal:- Manage bank accounts, transactions and basic fraud monitoring.


# DB
Accounts = []
Transactions = []
Fraud_Alerts = []


# Generate Unique ID
unique_account_id = 1000
unique_transaction_id = 5000
unique_alert_id = 9000


# Menu
while True:
    print()
    print("========================================")
    print(" BANK TRANSACTION & FRAUD MONITORING")
    print("========================================")
    print()
    print("1.  Create Bank Account")
    print("2.  View All Accounts")
    print("3.  Search Account")
    print("4.  Update Account")
    print("5.  Delete Account")
    print()
    print("6.  Deposit Money")
    print("7.  Withdraw Money")
    print("8.  Check Account Balance")
    print("9.  Transfer Money")
    print()
    print("10. View All Transactions")
    print("11. Search Transaction")
    print("12. Filter Transactions by Account")
    print("13. Filter Transactions by Type")
    print("14. Sort Transactions")
    print()
    print("15. Detect Large Transactions")
    print("16. Detect Repeated Large Transactions")
    print("17. View Fraud Alerts")
    print("18. Review Fraud Alert")
    print()
    print("19. Account Statistics")
    print("20. Transaction Statistics")
    print("21. Fraud Statistics")
    print()
    print("22. Generate Bank Report")
    print("23. Exit")
    print()
    print("========================================")

    # User Menu Choice
    while True:
        try:
            user_menu_choice = int(input("Enter Menu Option: "))

            if user_menu_choice >= 1 and user_menu_choice <= 23:
                break
            else:
                print("Invalid Menu Option, Enter Again.")

        except ValueError:
            print("Invalid Input, Enter Numbers Only.")


    # 1. Create Bank Account
    if user_menu_choice == 1:

        print()
        print("========== CREATE BANK ACCOUNT ==========")

        # Customer Name
        while True:
            customer_name = input("Enter Your Name: ").strip().title()

            if len(customer_name) > 0:
                break

            print("Error, Invalid Name, Enter Again.")

        # Account Type
        while True:
            account_type = input("Enter Account Type (Savings | Current): ").strip().title()

            if account_type == "Savings" or account_type == "Current":
                break

            print("Error, Invalid Account Type, Enter Again.")

        # Initial Deposit
        while True:
            try:
                initial_deposit = float(input("Enter Initial Deposit: "))

                if initial_deposit >= 0:
                    break

                print("Invalid Deposit, Enter Again.")

            except ValueError:
                print("Enter Numbers Only.")

        # Generate Account ID
        unique_account_id += 1

        # Store Account Details
        Accounts.append({
            "Account_ID": unique_account_id,
            "Customer_Name": customer_name,
            "Account_Type": account_type,
            "Balance": initial_deposit,
            "Account_Status": "Active"
        })

        print()
        print("Account Created Successfully!")
        print("Account ID:", unique_account_id)
        print("Customer Name:", customer_name)
        print("Account Type:", account_type)
        print("Initial Balance: €", round(initial_deposit, 2))
        print("Account Status: Active")


    # 2. View All Accounts
    elif user_menu_choice == 2:

        if len(Accounts) == 0:
            print("No Data Exist.")

        else:
            print()
            print("========== ALL BANK ACCOUNTS ==========")

            for view_accounts in Accounts:
                print()
                print("Account ID:", view_accounts["Account_ID"])
                print("Account Name:", view_accounts["Customer_Name"])
                print("Account Type:", view_accounts["Account_Type"])
                print("Balance: €", round(view_accounts["Balance"], 2))
                print("Account Status:", view_accounts["Account_Status"])
                print("---------------------------------------")

            print("Total Accounts:", len(Accounts))


    # 3. Search Account
    elif user_menu_choice == 3:

        if len(Accounts) == 0:
            print("No Data Exist.")

        else:
            print()
            print("========== SEARCH BANK ACCOUNT ==========")

            while True:
                try:
                    search_account_id = int(input("Enter Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            account_found = False

            for search_account in Accounts:
                if search_account["Account_ID"] == search_account_id:

                    account_found = True

                    print()
                    print("Account Found!")
                    print("Account ID:", search_account["Account_ID"])
                    print("Account Name:", search_account["Customer_Name"])
                    print("Account Type:", search_account["Account_Type"])
                    print("Balance: €", round(search_account["Balance"], 2))
                    print("Account Status:", search_account["Account_Status"])

                    break

            if account_found == False:
                print("Account Not Found.")


    # 4. Update Account
    elif user_menu_choice == 4:

        if len(Accounts) == 0:
            print("No Data Exist.")

        else:
            print()
            print("========== UPDATE BANK ACCOUNT ==========")

            while True:
                try:
                    update_account_id = int(input("Enter Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            account_found = False

            for update_account in Accounts:
                if update_account["Account_ID"] == update_account_id:

                    account_found = True

                    print()
                    print("Account Found!")
                    print("Account ID:", update_account["Account_ID"])
                    print("Customer Name:", update_account["Customer_Name"])
                    print("Account Type:", update_account["Account_Type"])
                    print("Balance: €", round(update_account["Balance"], 2))
                    print("Account Status:", update_account["Account_Status"])

                    # Update Options
                    while True:
                        print()
                        print("What Would You Like To Update?")
                        print("1. Update Customer Name")
                        print("2. Update Account Type")
                        print("3. Update Account Status")
                        print("4. Back to Main Menu")

                        try:
                            update_choice = int(input("Enter Your Choice: "))
                        except ValueError:
                            print("Invalid Input.")
                            continue

                        # 1. Update Customer Name
                        if update_choice == 1:

                            while True:
                                new_customer_name = input("Enter New Customer Name: ").strip().title()

                                if len(new_customer_name) > 0:
                                    update_account["Customer_Name"] = new_customer_name
                                    print("Customer Name Updated Successfully!")
                                    break

                                print("Invalid Name, Enter Again.")

                        # 2. Update Account Type
                        elif update_choice == 2:

                            while True:
                                new_account_type = input("Enter Account Type (Savings | Current): ").strip().title()

                                if new_account_type == "Savings" or new_account_type == "Current":
                                    update_account["Account_Type"] = new_account_type
                                    print("Account Type Updated Successfully!")
                                    break

                                print("Invalid Account Type, Enter Again.")

                        # 3. Update Account Status
                        elif update_choice == 3:

                            while True:
                                new_account_status = input("Enter Account Status (Active | Inactive): ").strip().title()

                                if new_account_status == "Active" or new_account_status == "Inactive":
                                    update_account["Account_Status"] = new_account_status
                                    print("Account Status Updated Successfully!")
                                    break

                                print("Invalid Account Status, Enter Again.")

                        # 4. Back to Main Menu
                        elif update_choice == 4:
                            print("Back to Main Menu.")
                            break

                        else:
                            print("Invalid Update Option.")

                    break

            if account_found == False:
                print("Account Not Found.")


    # 5. Delete Account
    elif user_menu_choice == 5:

        if len(Accounts) == 0:
            print("No Bank Accounts Found.")

        else:
            print()
            print("========== DELETE BANK ACCOUNT ==========")

            while True:
                try:
                    delete_account_id = int(input("Enter Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            account_found = False

            for delete_account in Accounts:
                if delete_account["Account_ID"] == delete_account_id:

                    account_found = True

                    print()
                    print("Account Found!")
                    print("Account ID:", delete_account["Account_ID"])
                    print("Customer Name:", delete_account["Customer_Name"])
                    print("Account Type:", delete_account["Account_Type"])
                    print("Balance: €", round(delete_account["Balance"], 2))
                    print("Account Status:", delete_account["Account_Status"])

                    # Check Account Balance
                    if delete_account["Balance"] > 0:
                        print("Account Cannot Be Deleted Because It Has Remaining Balance.")

                    else:
                        # Check Transaction History
                        transaction_exists = False

                        for check_transaction in Transactions:
                            if check_transaction["Account_ID"] == delete_account_id:
                                transaction_exists = True
                                break

                            if check_transaction["Transaction_Type"] == "Transfer":
                                if check_transaction["Receiver_Account_ID"] == delete_account_id:
                                    transaction_exists = True
                                    break

                        if transaction_exists == True:
                            print("Account Cannot Be Deleted Because Transaction History Exists.")

                        else:
                            while True:
                                print()
                                print("Are You Sure You Want To Delete This Account?")
                                print("1. Yes, Delete Account")
                                print("2. No, Cancel")

                                try:
                                    delete_choice = int(input("Enter Your Choice: "))
                                except ValueError:
                                    print("Invalid Input.")
                                    continue

                                if delete_choice == 1:
                                    Accounts.remove(delete_account)
                                    print("Account Deleted Successfully.")
                                    break

                                elif delete_choice == 2:
                                    print("Account Deletion Cancelled.")
                                    break

                                else:
                                    print("Invalid Delete Option.")

                    break

            if account_found == False:
                print("Account Not Found.")


    # 6. Deposit Money
    elif user_menu_choice == 6:

        if len(Accounts) == 0:
            print("No Bank Accounts Found.")

        else:
            print()
            print("========== DEPOSIT MONEY ==========")

            while True:
                try:
                    deposit_account_id = int(input("Enter Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            account_found = False

            for deposit_account in Accounts:
                if deposit_account["Account_ID"] == deposit_account_id:

                    account_found = True

                    print("Account Found!")
                    print("Customer Name:", deposit_account["Customer_Name"])
                    print("Current Balance: €", round(deposit_account["Balance"], 2))

                    if deposit_account["Account_Status"] == "Inactive":
                        print("Inactive Account, Deposit Not Allowed.")

                    else:
                        while True:
                            try:
                                deposit_amount = float(input("Enter Deposit Amount: "))

                                if deposit_amount > 0:
                                    break

                                print("Invalid Deposit Amount.")

                            except ValueError:
                                print("Enter Numbers Only.")

                        previous_balance = deposit_account["Balance"]
                        deposit_account["Balance"] += deposit_amount

                        # Generate Transaction ID
                        unique_transaction_id += 1

                        # Store Transaction
                        Transactions.append({
                            "Transaction_ID": unique_transaction_id,
                            "Transaction_Type": "Deposit",
                            "Account_ID": deposit_account_id,
                            "Receiver_Account_ID": None,
                            "Amount": deposit_amount,
                            "Transaction_Status": "Successful"
                        })

                        print()
                        print("Deposit Successful!")
                        print("Previous Balance: €", round(previous_balance, 2))
                        print("Deposited Amount: €", round(deposit_amount, 2))
                        print("Updated Balance: €", round(deposit_account["Balance"], 2))
                        print("Transaction ID:", unique_transaction_id)

                    break

            if account_found == False:
                print("Account Not Found.")


    # 7. Withdraw Money
    elif user_menu_choice == 7:

        if len(Accounts) == 0:
            print("No Bank Accounts Found.")

        else:
            print()
            print("========== WITHDRAW MONEY ==========")

            while True:
                try:
                    withdraw_account_id = int(input("Enter Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            account_found = False

            for withdraw_account in Accounts:
                if withdraw_account["Account_ID"] == withdraw_account_id:

                    account_found = True

                    print("Account Found!")
                    print("Customer Name:", withdraw_account["Customer_Name"])
                    print("Current Balance: €", round(withdraw_account["Balance"], 2))

                    if withdraw_account["Account_Status"] == "Inactive":
                        print("Inactive Account, Withdrawal Not Allowed.")

                    else:
                        while True:
                            try:
                                withdraw_amount = float(input("Enter Withdrawal Amount: "))

                                if withdraw_amount > 0:
                                    break

                                print("Invalid Withdrawal Amount.")

                            except ValueError:
                                print("Enter Numbers Only.")

                        if withdraw_amount > withdraw_account["Balance"]:
                            print("Insufficient Balance.")

                        else:
                            previous_balance = withdraw_account["Balance"]
                            withdraw_account["Balance"] -= withdraw_amount

                            unique_transaction_id += 1

                            Transactions.append({
                                "Transaction_ID": unique_transaction_id,
                                "Transaction_Type": "Withdrawal",
                                "Account_ID": withdraw_account_id,
                                "Receiver_Account_ID": None,
                                "Amount": withdraw_amount,
                                "Transaction_Status": "Successful"
                            })

                            print()
                            print("Withdrawal Successful!")
                            print("Previous Balance: €", round(previous_balance, 2))
                            print("Withdrawn Amount: €", round(withdraw_amount, 2))
                            print("Updated Balance: €", round(withdraw_account["Balance"], 2))
                            print("Transaction ID:", unique_transaction_id)

                    break

            if account_found == False:
                print("Account Not Found.")


    # 8. Check Account Balance
    elif user_menu_choice == 8:

        if len(Accounts) == 0:
            print("No Bank Accounts Found.")

        else:
            print()
            print("========== CHECK ACCOUNT BALANCE ==========")

            while True:
                try:
                    balance_account_id = int(input("Enter Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            account_found = False

            for balance_account in Accounts:
                if balance_account["Account_ID"] == balance_account_id:

                    account_found = True

                    print()
                    print("Account Found!")
                    print("Account ID:", balance_account["Account_ID"])
                    print("Customer Name:", balance_account["Customer_Name"])
                    print("Account Type:", balance_account["Account_Type"])
                    print("Account Balance: €", round(balance_account["Balance"], 2))
                    print("Account Status:", balance_account["Account_Status"])
                    break

            if account_found == False:
                print("Account Not Found.")


    # 9. Transfer Money
    elif user_menu_choice == 9:

        if len(Accounts) < 2:
            print("At Least Two Accounts Are Required For Transfer.")

        else:
            print()
            print("========== TRANSFER MONEY ==========")

            while True:
                try:
                    sender_account_id = int(input("Enter Sender Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            sender_found = False
            receiver_found = False

            for sender_account in Accounts:
                if sender_account["Account_ID"] == sender_account_id:
                    sender_found = True
                    break

            if sender_found == False:
                print("Sender Account Not Found.")

            else:
                while True:
                    try:
                        receiver_account_id = int(input("Enter Receiver Account ID: "))
                        break
                    except ValueError:
                        print("Invalid Account ID, Enter Numbers Only.")

                for receiver_account in Accounts:
                    if receiver_account["Account_ID"] == receiver_account_id:
                        receiver_found = True
                        break

                if receiver_found == False:
                    print("Receiver Account Not Found.")

                elif sender_account_id == receiver_account_id:
                    print("Sender And Receiver Cannot Be The Same.")

                elif sender_account["Account_Status"] == "Inactive":
                    print("Sender Account Is Inactive.")

                elif receiver_account["Account_Status"] == "Inactive":
                    print("Receiver Account Is Inactive.")

                else:
                    print("Sender:", sender_account["Customer_Name"])
                    print("Sender Balance: €", round(sender_account["Balance"], 2))
                    print("Receiver:", receiver_account["Customer_Name"])

                    while True:
                        try:
                            transfer_amount = float(input("Enter Transfer Amount: "))

                            if transfer_amount > 0:
                                break

                            print("Invalid Transfer Amount.")

                        except ValueError:
                            print("Enter Numbers Only.")

                    if transfer_amount > sender_account["Balance"]:
                        print("Insufficient Balance.")

                    else:
                        sender_account["Balance"] -= transfer_amount
                        receiver_account["Balance"] += transfer_amount

                        unique_transaction_id += 1

                        Transactions.append({
                            "Transaction_ID": unique_transaction_id,
                            "Transaction_Type": "Transfer",
                            "Account_ID": sender_account_id,
                            "Receiver_Account_ID": receiver_account_id,
                            "Amount": transfer_amount,
                            "Transaction_Status": "Successful"
                        })

                        print()
                        print("Transfer Successful!")
                        print("Transfer Amount: €", round(transfer_amount, 2))
                        print("Sender Updated Balance: €", round(sender_account["Balance"], 2))
                        print("Receiver Updated Balance: €", round(receiver_account["Balance"], 2))
                        print("Transaction ID:", unique_transaction_id)


    # 10. View All Transactions
    elif user_menu_choice == 10:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== ALL TRANSACTIONS ==========")

            for view_transaction in Transactions:
                print()
                print("Transaction ID:", view_transaction["Transaction_ID"])
                print("Transaction Type:", view_transaction["Transaction_Type"])
                print("Account ID:", view_transaction["Account_ID"])

                if view_transaction["Receiver_Account_ID"] != None:
                    print("Receiver Account ID:", view_transaction["Receiver_Account_ID"])

                print("Amount: €", round(view_transaction["Amount"], 2))
                print("Status:", view_transaction["Transaction_Status"])
                print("---------------------------------------")

            print("Total Transactions:", len(Transactions))


    # 11. Search Transaction
    elif user_menu_choice == 11:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== SEARCH TRANSACTION ==========")

            while True:
                try:
                    search_transaction_id = int(input("Enter Transaction ID: "))
                    break
                except ValueError:
                    print("Invalid Transaction ID, Enter Numbers Only.")

            transaction_found = False

            for search_transaction in Transactions:
                if search_transaction["Transaction_ID"] == search_transaction_id:

                    transaction_found = True

                    print()
                    print("Transaction Found!")
                    print("Transaction ID:", search_transaction["Transaction_ID"])
                    print("Transaction Type:", search_transaction["Transaction_Type"])
                    print("Account ID:", search_transaction["Account_ID"])
                    print("Amount: €", round(search_transaction["Amount"], 2))
                    print("Status:", search_transaction["Transaction_Status"])

                    if search_transaction["Receiver_Account_ID"] != None:
                        print("Receiver Account ID:", search_transaction["Receiver_Account_ID"])

                    break

            if transaction_found == False:
                print("Transaction Not Found.")


    # 12. Filter Transactions By Account
    elif user_menu_choice == 12:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== FILTER TRANSACTIONS BY ACCOUNT ==========")

            while True:
                try:
                    filter_account_id = int(input("Enter Account ID: "))
                    break
                except ValueError:
                    print("Invalid Account ID, Enter Numbers Only.")

            transaction_found = False

            for filter_transaction in Transactions:

                if filter_transaction["Account_ID"] == filter_account_id or filter_transaction["Receiver_Account_ID"] == filter_account_id:

                    transaction_found = True

                    print()
                    print("Transaction ID:", filter_transaction["Transaction_ID"])
                    print("Transaction Type:", filter_transaction["Transaction_Type"])
                    print("Account ID:", filter_transaction["Account_ID"])
                    print("Amount: €", round(filter_transaction["Amount"], 2))
                    print("Status:", filter_transaction["Transaction_Status"])
                    print("---------------------------------------")

            if transaction_found == False:
                print("No Transactions Found For This Account.")


    # 13. Filter Transactions By Type
    elif user_menu_choice == 13:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== FILTER TRANSACTIONS BY TYPE ==========")
            print("1. Deposit")
            print("2. Withdrawal")
            print("3. Transfer")

            while True:
                try:
                    filter_type_choice = int(input("Enter Your Choice: "))

                    if filter_type_choice >= 1 and filter_type_choice <= 3:
                        break

                    print("Invalid Choice.")

                except ValueError:
                    print("Enter Numbers Only.")

            if filter_type_choice == 1:
                selected_transaction_type = "Deposit"

            elif filter_type_choice == 2:
                selected_transaction_type = "Withdrawal"

            else:
                selected_transaction_type = "Transfer"

            transaction_found = False

            for filter_transaction in Transactions:
                if filter_transaction["Transaction_Type"] == selected_transaction_type:

                    transaction_found = True

                    print()
                    print("Transaction ID:", filter_transaction["Transaction_ID"])
                    print("Transaction Type:", filter_transaction["Transaction_Type"])
                    print("Account ID:", filter_transaction["Account_ID"])
                    print("Amount: €", round(filter_transaction["Amount"], 2))
                    print("Status:", filter_transaction["Transaction_Status"])
                    print("---------------------------------------")

            if transaction_found == False:
                print("No Transactions Found For This Type.")


    # 14. Sort Transactions
    elif user_menu_choice == 14:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== SORT TRANSACTIONS ==========")
            print("1. Sort By Amount (Low To High)")
            print("2. Sort By Amount (High To Low)")
            print("3. Sort By Transaction ID")

            while True:
                try:
                    sort_choice = int(input("Enter Your Choice: "))

                    if sort_choice >= 1 and sort_choice <= 3:
                        break

                    print("Invalid Choice.")

                except ValueError:
                    print("Enter Numbers Only.")

            # Create a separate list for sorting
            sorted_transactions = Transactions.copy()

            if sort_choice == 1:
                sorted_transactions.sort(key=lambda transaction: transaction["Amount"])

            elif sort_choice == 2:
                sorted_transactions.sort(key=lambda transaction: transaction["Amount"], reverse=True)

            else:
                sorted_transactions.sort(key=lambda transaction: transaction["Transaction_ID"])

            for sort_transaction in sorted_transactions:
                print()
                print("Transaction ID:", sort_transaction["Transaction_ID"])
                print("Transaction Type:", sort_transaction["Transaction_Type"])
                print("Account ID:", sort_transaction["Account_ID"])
                print("Amount: €", round(sort_transaction["Amount"], 2))
                print("---------------------------------------")


    # 15. Detect Large Transactions
    elif user_menu_choice == 15:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== DETECT LARGE TRANSACTIONS ==========")

            while True:
                try:
                    large_transaction_limit = float(input("Enter Large Transaction Limit: "))

                    if large_transaction_limit > 0:
                        break

                    print("Enter Amount Greater Than Zero.")

                except ValueError:
                    print("Enter Numbers Only.")

            large_transaction_found = False

            for large_transaction in Transactions:
                if large_transaction["Amount"] >= large_transaction_limit:

                    large_transaction_found = True

                    # Check Existing Alert
                    alert_exists = False

                    for check_alert in Fraud_Alerts:
                        if check_alert["Transaction_ID"] == large_transaction["Transaction_ID"]:
                            alert_exists = True
                            break

                    if alert_exists == False:
                        unique_alert_id += 1

                        Fraud_Alerts.append({
                            "Alert_ID": unique_alert_id,
                            "Transaction_ID": large_transaction["Transaction_ID"],
                            "Account_ID": large_transaction["Account_ID"],
                            "Amount": large_transaction["Amount"],
                            "Alert_Type": "Large Transaction",
                            "Alert_Status": "Pending"
                        })

                    print()
                    print("Large Transaction Detected!")
                    print("Transaction ID:", large_transaction["Transaction_ID"])
                    print("Amount: €", round(large_transaction["Amount"], 2))
                    print("Account ID:", large_transaction["Account_ID"])

            if large_transaction_found == False:
                print("No Large Transactions Found.")


    # 16. Detect Repeated Large Transactions
    elif user_menu_choice == 16:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== DETECT REPEATED LARGE TRANSACTIONS ==========")

            while True:
                try:
                    repeated_amount_limit = float(input("Enter Large Transaction Amount: "))

                    if repeated_amount_limit > 0:
                        break

                    print("Enter Amount Greater Than Zero.")

                except ValueError:
                    print("Enter Numbers Only.")

            while True:
                try:
                    repeated_transaction_limit = int(input("Enter Minimum Number Of Transactions: "))

                    if repeated_transaction_limit >= 2:
                        break

                    print("Enter At Least 2.")

                except ValueError:
                    print("Enter Numbers Only.")

            repeated_transaction_found = False

            # Check Transactions For Each Account
            for repeated_account in Accounts:

                repeated_count = 0

                for repeated_transaction in Transactions:
                    if repeated_transaction["Account_ID"] == repeated_account["Account_ID"]:

                        if repeated_transaction["Amount"] >= repeated_amount_limit:
                            repeated_count += 1

                if repeated_count >= repeated_transaction_limit:

                    repeated_transaction_found = True

                    print()
                    print("Repeated Large Transactions Detected!")
                    print("Account ID:", repeated_account["Account_ID"])
                    print("Customer Name:", repeated_account["Customer_Name"])
                    print("Number Of Large Transactions:", repeated_count)

                    # Check Existing Alert
                    alert_exists = False

                    for check_alert in Fraud_Alerts:
                        if check_alert["Account_ID"] == repeated_account["Account_ID"] and check_alert["Alert_Type"] == "Repeated Large Transactions":
                            alert_exists = True
                            break

                    if alert_exists == False:
                        unique_alert_id += 1

                        Fraud_Alerts.append({
                            "Alert_ID": unique_alert_id,
                            "Transaction_ID": None,
                            "Account_ID": repeated_account["Account_ID"],
                            "Amount": repeated_amount_limit,
                            "Alert_Type": "Repeated Large Transactions",
                            "Alert_Status": "Pending"
                        })

            if repeated_transaction_found == False:
                print("No Repeated Large Transactions Found.")


    # 17. View Fraud Alerts
    elif user_menu_choice == 17:

        if len(Fraud_Alerts) == 0:
            print("No Fraud Alerts Found.")

        else:
            print()
            print("========== ALL FRAUD ALERTS ==========")

            for view_alert in Fraud_Alerts:
                print()
                print("Alert ID:", view_alert["Alert_ID"])
                print("Transaction ID:", view_alert["Transaction_ID"])
                print("Account ID:", view_alert["Account_ID"])
                print("Amount: €", round(view_alert["Amount"], 2))
                print("Alert Type:", view_alert["Alert_Type"])
                print("Alert Status:", view_alert["Alert_Status"])
                print("---------------------------------------")


    # 18. Review Fraud Alert
    elif user_menu_choice == 18:

        if len(Fraud_Alerts) == 0:
            print("No Fraud Alerts Found.")

        else:
            print()
            print("========== REVIEW FRAUD ALERT ==========")

            while True:
                try:
                    review_alert_id = int(input("Enter Alert ID: "))
                    break
                except ValueError:
                    print("Invalid Alert ID, Enter Numbers Only.")

            alert_found = False

            for review_alert in Fraud_Alerts:
                if review_alert["Alert_ID"] == review_alert_id:

                    alert_found = True

                    print()
                    print("Alert Found!")
                    print("Alert ID:", review_alert["Alert_ID"])
                    print("Account ID:", review_alert["Account_ID"])
                    print("Alert Type:", review_alert["Alert_Type"])
                    print("Alert Status:", review_alert["Alert_Status"])

                    if review_alert["Alert_Status"] == "Reviewed":
                        print("This Alert Has Already Been Reviewed.")

                    else:
                        while True:
                            print()
                            print("1. Mark As Reviewed")
                            print("2. Cancel")

                            try:
                                review_choice = int(input("Enter Your Choice: "))
                            except ValueError:
                                print("Invalid Input.")
                                continue

                            if review_choice == 1:
                                review_alert["Alert_Status"] = "Reviewed"
                                print("Alert Reviewed Successfully.")
                                break

                            elif review_choice == 2:
                                print("Review Cancelled.")
                                break

                            else:
                                print("Invalid Choice.")

                    break

            if alert_found == False:
                print("Alert Not Found.")


    # 19. Account Statistics
    elif user_menu_choice == 19:

        if len(Accounts) == 0:
            print("No Bank Accounts Found.")

        else:
            print()
            print("========== ACCOUNT STATISTICS ==========")

            total_accounts = len(Accounts)
            savings_accounts = 0
            current_accounts = 0
            total_account_balance = 0

            highest_balance = Accounts[0]["Balance"]
            lowest_balance = Accounts[0]["Balance"]

            highest_balance_account = Accounts[0]
            lowest_balance_account = Accounts[0]

            for statistics_account in Accounts:

                total_account_balance += statistics_account["Balance"]

                if statistics_account["Account_Type"] == "Savings":
                    savings_accounts += 1

                elif statistics_account["Account_Type"] == "Current":
                    current_accounts += 1

                if statistics_account["Balance"] > highest_balance:
                    highest_balance = statistics_account["Balance"]
                    highest_balance_account = statistics_account

                if statistics_account["Balance"] < lowest_balance:
                    lowest_balance = statistics_account["Balance"]
                    lowest_balance_account = statistics_account

            print("Total Accounts:", total_accounts)
            print("Savings Accounts:", savings_accounts)
            print("Current Accounts:", current_accounts)
            print("Total Money Held: €", round(total_account_balance, 2))
            print("Highest Balance: €", round(highest_balance, 2))
            print("Highest Balance Account:", highest_balance_account["Customer_Name"])
            print("Lowest Balance: €", round(lowest_balance, 2))
            print("Lowest Balance Account:", lowest_balance_account["Customer_Name"])


    # 20. Transaction Statistics
    elif user_menu_choice == 20:

        if len(Transactions) == 0:
            print("No Transactions Found.")

        else:
            print()
            print("========== TRANSACTION STATISTICS ==========")

            total_transactions = len(Transactions)
            total_deposits = 0
            total_withdrawals = 0
            total_transfer_volume = 0
            total_transaction_amount = 0

            highest_transaction = Transactions[0]
            lowest_transaction = Transactions[0]

            for statistics_transaction in Transactions:

                total_transaction_amount += statistics_transaction["Amount"]

                if statistics_transaction["Transaction_Type"] == "Deposit":
                    total_deposits += statistics_transaction["Amount"]

                elif statistics_transaction["Transaction_Type"] == "Withdrawal":
                    total_withdrawals += statistics_transaction["Amount"]

                elif statistics_transaction["Transaction_Type"] == "Transfer":
                    total_transfer_volume += statistics_transaction["Amount"]

                if statistics_transaction["Amount"] > highest_transaction["Amount"]:
                    highest_transaction = statistics_transaction

                if statistics_transaction["Amount"] < lowest_transaction["Amount"]:
                    lowest_transaction = statistics_transaction

            average_transaction_amount = total_transaction_amount / total_transactions

            print("Total Transactions:", total_transactions)
            print("Total Deposit Amount: €", round(total_deposits, 2))
            print("Total Withdrawal Amount: €", round(total_withdrawals, 2))
            print("Total Transfer Volume: €", round(total_transfer_volume, 2))
            print("Average Transaction Amount: €", round(average_transaction_amount, 2))
            print("Highest Transaction: €", round(highest_transaction["Amount"], 2))
            print("Lowest Transaction: €", round(lowest_transaction["Amount"], 2))


    # 21. Fraud Statistics
    elif user_menu_choice == 21:

        total_fraud_alerts = len(Fraud_Alerts)
        reviewed_alerts = 0
        pending_alerts = 0

        for statistics_alert in Fraud_Alerts:

            if statistics_alert["Alert_Status"] == "Reviewed":
                reviewed_alerts += 1

            elif statistics_alert["Alert_Status"] == "Pending":
                pending_alerts += 1

        print()
        print("========== FRAUD STATISTICS ==========")
        print("Total Fraud Alerts:", total_fraud_alerts)
        print("Reviewed Alerts:", reviewed_alerts)
        print("Pending Alerts:", pending_alerts)


    # 22. Generate Bank Report
    elif user_menu_choice == 22:

        print()
        print("========================================")
        print("           FINAL BANK REPORT")
        print("========================================")

        # Account Summary
        total_accounts = len(Accounts)
        savings_accounts = 0
        current_accounts = 0
        total_account_balance = 0

        for report_account in Accounts:

            total_account_balance += report_account["Balance"]

            if report_account["Account_Type"] == "Savings":
                savings_accounts += 1

            elif report_account["Account_Type"] == "Current":
                current_accounts += 1

        print()
        print("========== ACCOUNT SUMMARY ==========")
        print("Total Accounts:", total_accounts)
        print("Savings Accounts:", savings_accounts)
        print("Current Accounts:", current_accounts)
        print("Total Account Balance: €", round(total_account_balance, 2))

        # Transaction Summary
        total_deposits = 0
        total_withdrawals = 0
        total_transfer_volume = 0

        for report_transaction in Transactions:

            if report_transaction["Transaction_Type"] == "Deposit":
                total_deposits += report_transaction["Amount"]

            elif report_transaction["Transaction_Type"] == "Withdrawal":
                total_withdrawals += report_transaction["Amount"]

            elif report_transaction["Transaction_Type"] == "Transfer":
                total_transfer_volume += report_transaction["Amount"]

        print()
        print("========== TRANSACTION SUMMARY ==========")
        print("Total Transactions:", len(Transactions))
        print("Total Deposits: €", round(total_deposits, 2))
        print("Total Withdrawals: €", round(total_withdrawals, 2))
        print("Total Transfer Volume: €", round(total_transfer_volume, 2))

        # Fraud Summary
        reviewed_alerts = 0
        pending_alerts = 0

        for report_alert in Fraud_Alerts:

            if report_alert["Alert_Status"] == "Reviewed":
                reviewed_alerts += 1

            elif report_alert["Alert_Status"] == "Pending":
                pending_alerts += 1

        print()
        print("========== FRAUD MONITORING SUMMARY ==========")
        print("Total Fraud Alerts:", len(Fraud_Alerts))
        print("Reviewed Alerts:", reviewed_alerts)
        print("Pending Alerts:", pending_alerts)

        print()
        print("========================================")
        print("          END OF BANK REPORT")
        print("========================================")


    # 23. Exit
    elif user_menu_choice == 23:

        print()
        print("Thank You For Using Bank Transaction & Fraud Monitoring System.")
        print("Exiting Application...")
        break
