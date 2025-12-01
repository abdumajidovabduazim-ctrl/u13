class User:
    def __init__(self,first_name,last_name,username,email,phone=None,bio=None):
        self.first_name=first_name
        self.last_name=last_name
        self.username=username
        self.email=email
        self.phone=phone
        self.bio=bio
    def get_full_name(self):
        return f'{self.last_name},{self.first_name}'


    def get_info(self):
        return f'{self.first_name},{self.last_name},{self.username},{self.email},{self.phone},{self.bio}'

    def update_email(self ,new_email):
        self.email=new_email
        print('email update qlndi')
    def update_phone(self, new_phone):
        self.phone=new_phone
user1=User('aziz','valiyev','ali123','ali123@gmail.com','771232323','a')
print( user1.get_info())
user1.update_phone(2133123)
print( user1.get_info())

