#An iterable is any Python object that allows us to access its elements one by one.
#An iterator is an object that returns elements one at a time.

#We use two important methods:
#1. iter() – Converts an iterable into an iterator.
#2. next() – Returns the next element from an iterator.
#Example#
books = ["Page 1", "Page 2", "Page 3"]   # Iterable (the book)
 
bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)
 
print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)
print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)
print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)
print(next(bookmark))   # Nothing left! Raises StopIteration
