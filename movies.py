class Movie:
    def __init__(self, Movie_Name, Director, Rating):
        self.Movie_Name = Movie_Name
        self.Director = Director
        self.Rating = Rating

    def display(self):
        print("Movie Name:", self.Movie_Name)
        print("Director:", self.Director)
        print("Rating:", self.Rating)


n = int(input("How many movies do you want to enter? "))

for i in range(n):
    print(f"\nMovie {i+1}")

    Movie_Name = input("Enter Movie Name: ")
    Director = input("Enter Director: ")
    Rating = float(input("Enter your rating: "))

    Movie1 = Movie(Movie_Name, Director, Rating)
    Movie1.display()

    with open("movies.txt", "a") as f:
        f.write(f"Movie Name: {Movie1.Movie_Name}\n")
        f.write(f"Director: {Movie1.Director}\n")
        f.write(f"Rating: {Movie1.Rating}\n")
        f.write("\n")


with open("movies.txt", "r") as f:
    print("\n----- Movie Details -----\n")
    details = f.read()
    print(details)
 
