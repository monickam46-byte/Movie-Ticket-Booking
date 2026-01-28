class User:
    users = []
    user_id_counter = 1

    def register_user(self, name, email):
        for user in User.users:
            if user["email"] == email:
                print(" Email already exists")
                return

        user = {
            "user_id": User.user_id_counter,
            "name": name,
            "email": email
        }
        User.users.append(user)
        User.user_id_counter += 1
        print(" User registered successfully")

    def get_user_by_email(self, email):
        for user in User.users:
            if user["email"] == email:
                return user
        return None
