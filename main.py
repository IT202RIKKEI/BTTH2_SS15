atm_vault_balance = 50000000
user_account_balance = 10000000

def main():
    global atm_vault_balance
    global user_account_balance
    
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        try:
            choice = int(input("Vui lòng chọn giao dịch (1-4): "))

            if choice < 1 or choice > 4:
                print("-> LỖI: Giao dịch không hợp lệ. Vui lòng chọn từ 1 đến 4!")
                continue

            match choice:
                case 1:
                    display_balances()
                    
                case 2:
                    while True:
                        try:
                            amount = float(input("Nhập số tiền muốn nạp: "))
                            
                            if amount <= 0:
                                print("Không được nhập vào số âm!")
                                continue
                            
                            deposit_money(amount)
                            break
                            
                        except ValueError:
                            print("Dữ liệu không hợp lệ!")
                
                case 3:
                    while True:
                        try:
                            amount = float(input("Nhập số tiền cần rút: "))
                            
                            if amount <= 0:
                                print("Không được nhập vào số âm!")
                                continue
                            
                            # gọi hàm để xem status trả về gì
                            status = check_withdrawal_rules(amount)
                            
                            if status == "INSUFFICIENT_FUNDS":
                                print("Giao dịch thất bại: Số dư tài khoản không đủ.")
                                break
                            elif status == "ATM_OUT_OF_CASH":
                                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                                break
                            elif status == "OK":
                                fee = 1100
                                total_deduction = amount + fee
                                
                                # thực thi trừ tiền
                                execute_withdrawal(total_deduction, amount)
                                
                            break
                            
                        except ValueError:
                            print("Dữ liệu không hợp lệ!")
                    
                case 4:
                    break

        except ValueError:
            print("-> LỖI: Định dạng không hợp lệ. Vui lòng nhập số (1, 2, 3 hoặc 4)!")
    

# Chức năng 1: Xem số dư tài khoản
def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


# Chức năng 2: Nạp tiền vào tài khoản
def deposit_money(amount: float) -> bool:
    global atm_vault_balance
    global user_account_balance
    
    # cập nhật tiền
    atm_vault_balance += amount
    user_account_balance += amount
    
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True


# Chức năng 3: Rút tiền
def check_withdrawal_rules(amount: float):
    fee = 1100
    
    actual_amount_deposit = amount + fee
    
    # Hàm sẽ kiểm tra các điều kiện và return 1 trong 3 trạng thái:
    
    # Nếu tổng tiền bị trừ vượt quá user_account_balance.
    if actual_amount_deposit > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    elif actual_amount_deposit > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    else:
        return "OK"

# execute_withdrawal dựa vào reason từ thằng trên trả về mà tính toán
def execute_withdrawal(total_deduction, amount_to_dispense):
    global atm_vault_balance
    global user_account_balance
    user_account_balance -= total_deduction     # Tài khoản người dùng trừ cả tiền rút + phí
    atm_vault_balance -= amount_to_dispense     # Khay tiền ATM chỉ trừ đi lượng tiền mặt nhả ra
    
    # In biên lai thành công theo mẫu
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,.0f} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,.0f} VND.")
    
    

    
    
    
    
if __name__ == "__main__":
    main()