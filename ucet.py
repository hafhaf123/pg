class bankovniucet:
    def __init__(self):
        
        self.__zustatek = 0

    def get_zustatek(self):
        return self.__zustatek

    def set_zustatek(self, zustatek):
        if zustatek < 0:
            raise ValueError("Zůstatek nemůže být záporný.")
        self.__zustatek = zustatek

if __name__ == "__main__":
    u = bankovniucet()
    u.set_zustatek(1000)
    