# Variable Length Argument

# def student(*args):
#     print(args)
#     for i in args:
#         print(i)

# student("Sameer","Sumeet","Siddharth","Akash","Gopal")


def marks(**kwargs):
    print(kwargs)
    for i,j in kwargs.items():
        print(i,j)

m = {"Sameer":98, "Sumeet":96, "Siddharth" : 91, "Akash":93, "Gopal":92}
marks(**m)
