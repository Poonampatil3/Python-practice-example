# class method without parameter
class Mobile:

    fp = 'yes'          # class variable

    @classmethod
    def show_model(cls, r):
        cls.ram =r
        print("Fingerprint:",cls.fp)
        print("RAM:", cls.ram)
realme = Mobile()
Mobile.show_model("4GB")  # calling class method using object name
