class MediaError(Exception): # Use this to create custom exceptions so for example because we put (Exception) in () we can do this "raise MediError('message')"
    """Custom exception for media-related errors."""

    def __init__(self, message, obj):
        super().__init__(message) # use this to inherit the message argument as well to ensure the message stores and displays. You can also do *args to get all arguments.
        self.obj = obj

class Movie:
    """Parent class representing a movie."""

    def __init__(self, title, year, director, duration):
        if not title.strip(): # IMPORTANT: the .strip() checks if the intput has any white space so " " won't pass, must have something written. If you did "if not title", it would only check if the string is empty for example it will only check this "" not " ". title strip searches the title if it finds "" or " " it will be False and "not False" == True, so it will be if True and the condition will run because "" or " " cause the error.
            raise ValueError('Title cannot be empty')

        if year < 1895:
            raise ValueError('Year must be 1895 or later')
        
        if not director.strip():
            raise ValueError('Director cannot be empty')
        
        if duration <= 0:
            raise ValueError('Duration must be positive')

        self.title = title
        self.year = year
        self.director = director
        self.duration = duration

    def __str__(self):
        return f"{self.title} ({self.year}) - {self.duration} min, {self.director}"
    
class TVSeries(Movie):
    """Child class representing an entire TV series."""

    def __init__(self, title, year, director, duration, seasons, total_episodes):
        super().__init__(title, year, director, duration) # You have to use super() to inherit the parameters and values for the object from parent class
        if  seasons < 1:
            raise ValueError('Seasons must be 1 or greater')
        if total_episodes < 1:
            raise ValueError('Total episodes must be 1 or greater')
        self.seasons = seasons
        self.total_episodes = total_episodes

    def __str__(self):
        return f'{self.title} ({self.year}) - {self.seasons} seasons, {self.total_episodes} episodes, {self.duration} min avg, {self.director}'
    
class MediaCatalogue:
    """A catalogue that can store different types of media items."""

    def __init__(self):
        self.items = [] # creates empty list so if you use object.items, you'll see the items in this list

    def add(self, media_item): 
        if not isinstance(media_item, Movie): # This checks if media_item is one of the parameters from the __init__ method in the Movie class. it's typically used like isinstance(object, ClassName) to check if object is one of the instances.
            raise MediaError('Only Movie or TVSeries instances can be added', media_item) # adding media_item as the end argument makes it so that youcan store the item that cause the error
        self.items.append(media_item) # appends a media_item you add to the list

    def get_movies(self):
        return [item for item in self.items if type(item) is Movie] # first item will be the item that goes in liest thenit will loop through all items in self.items in the for loop and the if condition only picks the ones that are exactly in Movie() class __init__ methods parameters. has to be exact. isinstance checks both the class and sublass while type only checks class

    def get_tv_series(self):
        return [item for item in self.items if type(item) is TVSeries]

    def __str__(self):
        if not self.items: # Checks if list is empty does not check for whitespace only if empty.
            return 'Media Catalogue (empty)'
        
        movies = self.get_movies()
        series = self.get_tv_series()
        
        result = f'Media Catalogue ({len(self.items)} items):\n\n' # prints length so how many elements in the list called self.items and then add two new lines after the statement.
    
        if movies: # This checks if the movies list has something in it if it does then it will concatenate this to result
            result += '=== MOVIES ===\n'
            for N, movie in enumerate(movies, start=1):
                result += f'{N}. {movie}\n'

        if series:
            result += '=== TV SERIES\n'
            for i, show in enumerate(series, 1):
                result += f'{i}. {show}\n'
        return result
        

        # Previous code prints movies and tv series together. things that were changed: self.items switched to movies and indented to be in the if conditional
        # enumerates through self.items starting at 1 then concatenates the string to result
#        for N, movie in enumerate(self.items, start=1):
#            result += f'{N}. {movie}\n'
#        return result
    
catalogue = MediaCatalogue()

try:
    movie1 = Movie('The Dark Knight', 2008, 'Christopher Nolan', 152)
    movie2 = Movie('The Dark Knight Rises', 2012, 'Christopher Nolan', 164)
    catalogue.add(movie1) # Uses add method from MediaCatalogue() class
    print(catalogue)
    print(movie1)

    series1 = TVSeries('SpongeBob SquarePants', 1999, 'Stephen Hillenburg', 11, 16, 327)
    series2 = TVSeries('The Fairly OddParents', 2001, 'Butch Hartman', 22, 10, 172)
    print(series1)
    catalogue.add(series1)
    print(catalogue)
    catalogue.add(series2)
    print(catalogue)

    print(movie1.__doc__)
    print(series1.__doc__)
except ValueError as e:
    print(f'Validation Error: {e}')
except MediaError as e:
    print(f'Media Error: {e}')
    print(f'Unable to add {e.obj}: {type(e.obj)}')