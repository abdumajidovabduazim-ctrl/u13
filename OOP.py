class User:
    def __init__(self,name,username,email):
        self.name=name
        self.username=username
        self.email=email


    def get_info(self):
        return f"talaba nomi {self.name} usernamesi {self.username} emaili {email}"

a= User ("")
print(a)