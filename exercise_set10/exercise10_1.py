# Exercise 10.1: Reading a Text File
# AI helped me understand file handling.
# I reviewed and tested the code.

# Create a function to read the file.
def read_artists():
    file = open("artists.txt", "r", encoding="utf-8")
    contents = file.readlines()
    file.close()
    return contents


# Call the function to get the file contents.
artists = read_artists()

# Print every line separately.
for artist in artists:
    print("->", artist.strip())