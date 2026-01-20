class Book:
    def __init__(self, title, genre):
        self.title = title
        self.genre = genre

books = [
    Book("1984", "Fantastika"),
    Book("Shum bola", "Sarguzasht"),
    Book("Dunyoning ishlari", "Drama")
]

fantasy = [b.title for b in books if b.genre == "Fantastika"]
print("Fantastika kitoblar:", fantasy)
