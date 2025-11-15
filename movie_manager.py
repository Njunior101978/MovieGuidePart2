def display_menu():
    print("--------------------------------------------------")
    print("|                                                |")
    print("|          MOVIE LIST MANAGER                    |")
    print("|                                                |")
    print("--------------------------------------------------")
    print()
    print("COMMAND MENU")
    print("list - List all movies")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program")
    print()


def load_movies():
    movies = []
    try:
        with open('movies.txt', 'r') as file:
            for line in file:
                movie = line.strip()
                if movie:
                    movies.append(movie)
    except FileNotFoundError:
        print("movies.txt file not found. Starting with empty list.")
    return movies


def save_movies(movies):
    with open('movies.txt', 'w') as file:
        for movie in movies:
            file.write(movie + '\n')


def display_movies(movies):
    print()
    if len(movies) == 0:
        print("No movies in the list.")
    else:
        print("MOVIE LIST")
        for i, movie in enumerate(movies, 1):
            print(f"{i}. {movie}")
    print()


def add_movie(movies):
    movie = input("Name: ")
    movies.append(movie)
    save_movies(movies)
    print(f"{movie} was added.")
    display_movies(movies)


def delete_movie(movies):
    try:
        number = int(input("Number: "))
        if number < 1 or number > len(movies):
            print("Invalid movie number.")
        else:
            movie = movies.pop(number - 1)
            save_movies(movies)
            print(f"{movie} was deleted.")
            display_movies(movies)
    except ValueError:
        print("Invalid number format.")


def main():
    display_menu()
    movies = load_movies()
    
    while True:
        command = input("Commanad: ").lower().strip()
        
        if command == "list":
            display_movies(movies)
        elif command == "add":
            add_movie(movies)
        elif command == "del":
            delete_movie(movies)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Invalid command. Please try again.")
            print()


if __name__ == "__main__":
    main()

