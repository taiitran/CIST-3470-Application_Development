class Movie:
    title = None
    year = None
    minutes = None

    def __init__(self, my_title, my_year, my_minutes):
        self.title = my_title
        self.year = my_year
        self.minutes = my_minutes

    def get_description(self):
        return f"{self.title} ({self.year}) - {self.minutes} minutes"

    def show_running_time(self):
        if self.minutes >= 120:
            print(f"{self.title} is a long movie.")
        else:
            print(f"{self.title} is a short movie.")

movie1 = Movie("Toy Story", 1995, 81)
movie2 = Movie("Jurassic Park", 1993, 127)

print(movie1.get_description())
movie1.show_running_time()
print(movie1.title)  # Toy Story

print("="*10)

print(movie2.get_description())
movie2.show_running_time()
print(movie2.title)  # Jurassic Park
