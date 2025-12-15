# Media Catalogue

A Python program to manage a collection of movies and TV series, with validation and custom error handling. This project demonstrates object-oriented programming concepts including **inheritance**, **custom exceptions**, and **encapsulation**.

---

## Features

* **Movie class**: Represents a movie with title, year, director, and duration.
* **TVSeries class**: Subclass of `Movie` representing a TV series with seasons and total episodes.
* **MediaCatalogue class**: Stores and manages a collection of movies and TV series.
* **Validation**: Ensures data integrity (e.g., non-empty titles, positive durations, valid years).
* **Custom Exceptions**: `MediaError` for handling invalid additions to the catalogue.
* **User-friendly display**: Print the catalogue with movies and TV series organized separately.

---

## Installation

No external packages are required. The project works with Python 3.7+.

```bash
git clone <repository-url>
cd media-catalogue
python main.py
```

---

## Usage

### 1. Create Movies and TV Series

```python
from media_catalogue import Movie, TVSeries, MediaCatalogue, MediaError

# Create movies
movie1 = Movie('The Dark Knight', 2008, 'Christopher Nolan', 152)
movie2 = Movie('The Dark Knight Rises', 2012, 'Christopher Nolan', 164)

# Create TV series
series1 = TVSeries('SpongeBob SquarePants', 1999, 'Stephen Hillenburg', 11, 16, 327)
series2 = TVSeries('The Fairly OddParents', 2001, 'Butch Hartman', 22, 10, 172)
```

---

### 2. Add Media to Catalogue

```python
catalogue = MediaCatalogue()

try:
    catalogue.add(movie1)
    catalogue.add(movie2)
    catalogue.add(series1)
    catalogue.add(series2)
except MediaError as e:
    print(f'Media Error: {e}')
    print(f'Unable to add {e.obj}: {type(e.obj)}')
```

---

### 3. Display Catalogue

```python
print(catalogue)
```

**Output Example:**

```
Media Catalogue (4 items):

=== MOVIES ===
1. The Dark Knight (2008) - 152 min, Christopher Nolan
2. The Dark Knight Rises (2012) - 164 min, Christopher Nolan

=== TV SERIES ===
1. SpongeBob SquarePants (1999) - 16 seasons, 327 episodes, 11 min avg, Stephen Hillenburg
2. The Fairly OddParents (2001) - 10 seasons, 172 episodes, 22 min avg, Butch Hartman
```

---

### 4. Access Documentation Strings

```python
print(movie1.__doc__)   # Shows description of Movie class
print(series1.__doc__)  # Shows description of TVSeries class
```

---

## Classes Overview

### `MediaError`

Custom exception for media-related errors, stores the problematic object.

### `Movie`

Represents a single movie with:

* `title` (str): Non-empty
* `year` (int): 1895 or later
* `director` (str): Non-empty
* `duration` (int): Positive

### `TVSeries` (inherits `Movie`)

Represents a TV series with additional attributes:

* `seasons` (int): ≥ 1
* `total_episodes` (int): ≥ 1

### `MediaCatalogue`

Stores `Movie` and `TVSeries` objects:

* `add(media_item)`: Adds media, raises `MediaError` if invalid
* `get_movies()`: Returns all movies
* `get_tv_series()`: Returns all TV series
* `__str__()`: Returns a formatted string of the catalogue

---

## Validation Rules

* **Movie title**: Cannot be empty or just whitespace
* **Year**: Must be 1895 or later
* **Director**: Cannot be empty
* **Duration**: Must be positive
* **TVSeries seasons**: ≥ 1
* **TVSeries total episodes**: ≥ 1

---

## Example Exception Handling

```python
try:
    invalid_movie = Movie(' ', 2020, 'Director', 120)
except ValueError as e:
    print(f'Validation Error: {e}')
```