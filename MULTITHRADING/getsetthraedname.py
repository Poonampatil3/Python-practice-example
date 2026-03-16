from threading import Thread

def disp():
    pass

t = Thread(target=disp)
print("Default", t.name)             # old method is t.getName() but now this method is deprecated from new python version
                                       # so we use t.name() instead of t.getName()

t.name = "MyThread"                    # old method is t.setName() but now this method is deprecated from new python version
                                       # so we use t.name() instead of t.getName()
print("New", t.name)

