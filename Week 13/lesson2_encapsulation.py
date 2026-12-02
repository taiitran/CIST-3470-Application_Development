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

movie1 = Movie("Toy Story", 1995, 81)

print(movie1.get_description())
movie1.show_running_time()
print(movie1.title)
print(movie1.__minutes)
