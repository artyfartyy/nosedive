import json, os, time
Obama = True
def createUser():
    err = False
    user = input("username: ").upper()
    passwd = input("password: ")
    for i in os.listdir("users"):
        if f"{user}.json" == i:
            err = True
    if err == True:
        print("ERROR: user already exists o algo")
    else:
        sixseven = len(os.listdir("users"))
        da = {"id": sixseven, "username": user, "password": passwd, "rating": 4.0, "ratings": 0, "isadmin": False}
        with open(f"users/{user}.json", "w") as a:
            json.dump(da, a, indent=3)

        print("user created")

def login():
    global Obama
    user = input("Enter your username: ").upper()
    password = input("Enter your password: ")
    if f"{user}.json" in os.listdir("users"):
        with open(f"users/{user}.json", "r") as maslow:
            if password == json.load(maslow)["password"]:
                print("login success!")
                
                with open("session.json", "w") as schweinefleisch:
                    aaa = {"isloggedin": True, "loggedinuser": user, "password": password}
                    json.dump(aaa, schweinefleisch, indent=3)
                
                Obama = False
            else:
                print("error: wrong password")

    else:
        print("error: user does not exist")



def userPathCheck():
    #Checking whether or not the users path exists.
    pathdebug=False
    if os.path.isdir("users")==True:
        if pathdebug==True:
            print("the path already exists")
    else:
        if pathdebug==True:
            print("false")
        os.mkdir("users")
        if os.path.isdir("users")==True and pathdebug==True:
            print("created the path")
        elif pathdebug==True:
            print("error creating the path")

def checklogin():
    with open("session.json", "r") as x:
        cookie = json.load(x)
        
        if cookie["isloggedin"] == True:
            userfile = f"users/{cookie['loggedinuser']}.json"
            with open(userfile, "r") as a:
                userdata = json.load(a)
                #users = os.listdir("users")

            #if userfile in users: # pseudocybersikkerhed
            if cookie["password"] == userdata["password"]:
                    return True, userdata["username"], userdata["isadmin"]


                
            else: return False, None, False
        else: return False, None, False
        """
        print(cookie["isloggedin"])
        print(cookie["loggedinuser"])
        """
def giverating(targetuser, targetrating, yourrating):
    # dette stykke udregner target-brugerens nye rating
    # udfra den rating, han er blevet givet
    # og giver-brugerens rating
    # og mængden af gange han allerede er blevet ratet
    with open(targetuser, "r") as ra9:
        intel = json.load(ra9)
    amt = min(intel["ratings"], 9)
    currentrating = intel["rating"]
    multiplier = yourrating/5 # hvor meget giver-brugerens rating vægter
    
    newrating = ((currentrating*amt) + (targetrating*multiplier))/(amt+multiplier)
   # newrating = ((amt*currentrating) + targetrating) / ((amt*currentrating) + 1)
    # how??? find a wayyyy

    with open(targetuser, "w") as ra8:
        intel["rating"] = newrating
        intel["ratings"] += 1
        json.dump(intel, ra8, indent=3)
    print(f"{intel['username']}'s new rating: {newrating}")

if __name__ == "__main__":
        userPathCheck()
        logdin, citizen, isadmin = checklogin()

        if logdin: # user interface (logged in)

            with open(f"users/{citizen}.json", "r") as spqr:
                stats = json.load(spqr)
            hello = input(f"""
            Welcome back, {citizen}.

            (1) Rate other users
            (2) View own profile
            (3) Quit
            \n""")
            match hello:
                case "1":
                    usersnearby = []
                    print("")
                    print("Users nearby:")
                    for i in os.listdir("users"):
                        if i[-5:] == ".json":
                            if i != f"{citizen}.json":
                                usersnearby.append(i)
                            
                    for u in usersnearby:
                        with open(f"users/{u}", "r") as rocket:
                            rat = json.load(rocket)["rating"]

                        print(f'{usersnearby.index(u)}. {u[:-5]}. Rating: {round(rat, 3)}')
                    
                    print("")
                    print("Which user do you want to rate? Enter user index:")
                    while True:
                        try:
                            us = int(input(""))
                        except ValueError:
                            print("Index, not username.")
                        else:
                            break
                    print("")
                    print("Which rating? 1-5")
                    while True:
                        try:
                            ra = int(input(""))
                        except ValueError:
                            print("Input an integer value please.")
                        else:
                            break

                    if 1 <= ra <= 5:
                        giverating(f"users/{usersnearby[us]}", ra, stats["rating"])
                    else: print("Rating not given. Try again.")

                case "2":
                    

                    print(f'''
                    Name: {stats["username"]}
                    ID: {stats["id"]}
                    Rating: {stats["rating"]}
                    Amount of ratings recieved: {stats["ratings"]}
                    \n''')

                case "admin":
                    if isadmin:
                        print("welcome to the administrator menu")
                    else:
                        print("You do not have the permission for that.")

                case _: exit()

        else: # user interface (not logged in yet)
            with open("introcookie.json", "r") as abc:
                beenherebefore = json.load(abc)["beenherebefore"]

            if beenherebefore == False:
                print("")
                time.sleep(1)
                print("""welcome to NOSEDIVE""")
                time.sleep(2)
                print("""\nan algorithm which shall relieve World State of any and all deception and fraud.""")
                time.sleep(3)
                print("")
                with open("introcookie.json", "w") as cba:
                    json.dump({"beenherebefore": True}, cba, indent=3)

            hello = input("""
            (1) CREATE USER
            (2) LOGIN
            (3) EXIT
            \n""")
            if hello == "1":
                createUser()
            elif hello == "2":
                login()
            elif hello == "3":
                print("Come back later.")
                
            else:
                print("Bro, you had ONE JOB!")





# ich liebe RINDFLEISCH!!!11!
