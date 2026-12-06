class Movie:
    title = None
    year = None
    __minutes = None

    def __init__(self, my_title, my_year, my_minutes):
        self.title = my_title
        self.year = my_year
        self.__minutes = my_minutes

    def get_description(self):
        return f"{self.title} ({self.year}) - {self.__minutes} minutes"

    def show_running_time(self):
        if self.__minutes >= 120:
            print(f"{self.title} is a long movie.")
        else:
            print(f"{self.title} is a short movie.")

    @property
    def movieMinutes(self):
        return self.__minutes

    @movieMinutes.setter
    def movieMinutes(self, value):
        if type(value) is not int:
            raise TypeError("Running time must be an integer.")
        
        if value <= 0:
            raise ValueError("Running time must be greater than zero.")
    
        self.__minutes = value