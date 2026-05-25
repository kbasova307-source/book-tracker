def average_rating(books):
    if not books:
        return 0.0
    return sum(b.rating for b in books) / len(books)

def stats_by_author(books):
    result = {}
    for book in books:
        result.setdefault(book.author, []).append(book.rating)
    return {author: sum(ratings)/len(ratings) for author, ratings in result.items()}