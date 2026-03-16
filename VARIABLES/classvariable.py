class Mobile:
    fp = 'yes'            # class variable
   
    @classmethod
    def is_fp(cls):
        print(cls.fp)

realme = Mobile()

Mobile.is_fp()  # Accessing class method using class name