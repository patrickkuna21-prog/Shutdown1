def shutdown(user_input):
    if user_input=="Yes":
        print("shutting down")
    elif user_input=="No":
        print("abort shut down")
    else:
        print("sorry")
user=input("Do you want to shutdown? Yes/No:")
shutdown(user)