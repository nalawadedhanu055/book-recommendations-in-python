print("Welcome to the Book Recommender!") 
print("Choose your favorite genre from the following:") 
print("1. Fiction") 
print("2. Mystery") 
print("3. Science Fiction") 
print("4. Fantasy") 
print("5. Non-fiction") 
genre = input("Enter the genre name: ").strip().lower() 
# Dictionary of book recommendations 
books = { 
 "fiction": ["To Kill a Mockingbird", "Pride and Prejudice", "The Great Gatsby"], 
 "mystery": ["Gone Girl", "The Girl with the Dragon Tattoo", "Sherlock Holmes"], 
 "science fiction": ["Dune", "Ender's Game", "The Martian"], 
 "fantasy": ["Harry Potter", "The Hobbit", "The Name of the Wind"], 
 "non-fiction": ["Sapiens", "Educated", "Atomic Habits"] 
} 
if genre in books: 
 print("\nRecommended books for you:") 
for book in books[genre]: 
 print(f"- {book}") 
else: 
 print("Sorry, we don't have recommendations for that genre.")