def loginApi(user):
    return {"status":"success","message":f"you just logged in {user}"}

print(loginApi("dayo"))

# define a fuction called checkloging pass in two parameter username and password 

def check_login (username,password):
    user = {"joshua":"1234","dayo":"abcd"}
    if username in user and user [username] == password:
     return{"status":"success","message":f"welcome{username}!"}
    return{"status":"error","message":"invalid username or passworld"}

print(check_login("dayo","abcd"))  

