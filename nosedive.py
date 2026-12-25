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
        da = {"id": sixseven, "username": user, "password": passwd, "isadmin": False}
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
                    return True #, userdata["username"] 


                
            else: return False
        else: return False
        """
        print(cookie["isloggedin"])
        print(cookie["loggedinuser"])
        """
#def

if __name__ == "__main__":
        userPathCheck()
    
        if checklogin():
            hello = input(f"""
            Welcome back, citizen.

            (1) Rate other users
            (2) View own profile
            (3) Quit
            \n""")

        else:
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
