class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []
    
    @property
    def password(self) -> str:
        return "********"
    
    @password.setter
    def password(self, new_password: str):
        if len(new_password) < 6:
            raise ValueError('Password is too short. It must be at least 6 characters.')
        self.__password = new_password

    @property
    def plan(self):
        return self.__plan
    
    @staticmethod
    def validate_email(email: str) -> bool:
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print('Đã đạt giới hạn số người xem')
        else:
            self.profiles.append(profile_name)
            print('Đã thêm thành công')
    
    def upgrade_plan(self, new_plan):
        list_plan = [ "Basic", "Standard", "Premium"]    
        if new_plan in list_plan:
            self.__plan = new_plan
            print('Nâng cấp gói cước thành công!')
        else:
            print('Gói cước không hợp lệ')
        
    def display_info(self):
        """In thông tin chi tiết của tài khoản hiện tại."""
        print("\n--- ACCOUNT INFORMATION ---")
        print(f"Platform: {self.platform_name}")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}") # Gọi thông qua property, trả về ********
        print(f"Current Plan: {self.plan}")
        print(f"Profiles List: {self.profiles} ({len(self.profiles)}/{NetflixAccount.max_profiles})")
        print("---------------------------")
    

def main():
    current_account = None
    option = ''
    while option != '6':
        print('===== NETFLIX ACCOUNT MANAGER =====')
        print('1. Đăng ký tài khoản mới')
        print('2. Xem thông tin tài khoản')
        print('3. Thêm người xem')
        print('4. Nâng cấp gói cước')
        print('5. Cập nhật chính sách Netflix')
        print('6. Thoát chương trình')
        print('===================================')

        option = input('Nhập lựa chọn của bạn: ')

        match option:
            case '1':
                print()
                email_input = input('Nhập vào email của bạn: ').strip()
                if not NetflixAccount.validate_email(email_input):
                    print('Email không hợp lệ, vui lòng nhập lại!')
                    continue
                
                input_password = input('Nhập mật khẩu(tối thiểu 6 kí tự): ')
                try:
                    account = NetflixAccount(email_input)
                    account.password = input_password  # Kích hoạt setter kiểm tra lỗi
                    current_account = account
                    print("[+] Đăng ký tài khoản thành công!")
                except ValueError as e:
                    print(f"[-] Lỗi bảo mật: {e}")
            case "2" | "3" | "4" if current_account is None:
                print("[-] Vui lòng đăng ký tài khoản trước (Chức năng 1).")

            case "2":  # Chức năng 2: Xem thông tin tài khoản
                current_account.display_info()

            case "3":  # Chức năng 3: Thêm người xem
                profile_name = input("Nhập tên người xem mới: ").strip()
                current_account.add_profile(profile_name)

            case "4":  # Chức năng 4: Nâng cấp gói cước
                print("Các gói cước hiện có: Basic, Standard, Premium")
                new_plan = input("Nhập gói cước muốn đổi: ").strip()
                current_account.upgrade_plan(new_plan)

            case "5":  # Chức năng 5: Cập nhật chính sách toàn hệ thống
                try:
                    new_limit = int(input("Nhập số lượng Profile tối đa mới cho toàn hệ thống: "))
                    if new_limit < 0:
                        print("[-] Số lượng giới hạn không được âm.")
                        continue
                    # Gọi Class Method để cập nhật giá trị cấp lớp
                    NetflixAccount.update_max_profiles(new_limit)
                    print(f"[+] Đã cập nhật giới hạn Profile toàn hệ thống thành [{new_limit}].")
                except ValueError:
                    print("[-] Vui lòng nhập một số nguyên hợp lệ.")
            case '6':
                print('Đã thoát chương trình')
            case _:
                print('Lựa chọn của bạn không hợp lệ, vui lòng chọn chức năng 1-6!')
            
if __name__ == "__main__":
    main()
      
