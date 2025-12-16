def announce(func): # decorater it improves the readability and automation
    def wrapper(*args, **kwargs): # args(non-keyword argument) allows function to multiply without knowing how many ,its is a tuple
        print("\nGenerating multiplication tables...\n") # kwargs (keyword argumet) allows function to take named arguments,its a dict
        return func(*args, **kwargs) # return function is used to return the result to original function
    return wrapper #this is to return the modified function
