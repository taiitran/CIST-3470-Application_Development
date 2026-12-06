class Movie:
    """Represent a movie with a title, release year, and running time.

    The running time must be a positive integer measured in minutes.
    """
    
    title = None
    year = None
    __minutes = None

    def __init__(self, my_title, my_year, my_minutes):
        self.title = my_title
        self.year = my_year
        self.movieMinutes = my_minutes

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

    def get_description(self):
        return f"{self.title} ({self.year}) - {self.movieMinutes} minutes"

    def show_running_time(self):
        if self.movieMinutes >= 120:
            print(f"{self.title} is a long movie.")
        else:
            print(f"{self.title} is a short movie.")

### The following code is an example that uses and test the Movie class.
##movie1 = Movie("Toy Story", 2026, 81)
##
##print(movie1.get_description())
##movie1.show_running_time()
##print("Running time:", movie1.movieMinutes)
##
##print("=" * 10)
##
##movie1.movieMinutes = 120
##
##print(movie1.get_description())
##movie1.show_running_time()
##print("Running time:", movie1.movieMinutes)
