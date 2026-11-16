if __name__ == "__main__":
    user_groups_dict = {}

    linia = input()
    while linia != "":
        parts = linia.split(":")
        group = parts[0]
        users = parts[3]

        if users != "":
            users_list = users.split(",")

            for u in users_list:
                if u not in user_groups_dict:
                    user_groups_dict[u] = []
                user_groups_dict[u].append(group)
        
        linia = input()

    print(user_groups_dict)