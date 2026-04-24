package app.domain;

import java.util.Objects;

/**
 * Represents one physical book in the media library.
 */
public final class Book extends PrintedItem {
    private String genre = "";
    private String isbn = "";

    /**
     * Returns the literary genre of the book.
     *
     * @return genre name
     */
    public String getGenre() {
        return genre;
    }

    /**
     * Updates the literary genre of the book.
     *
     * @param genre new genre name
     */
    public void setGenre(String genre) {
        this.genre = Objects.requireNonNull(genre);
    }

    /**
     * Returns the ISBN of the book.
     *
     * @return ISBN value
     */
    public String getIsbn() {
        return isbn;
    }

    /**
     * Updates the ISBN of the book.
     *
     * @param isbn new ISBN value
     */
    public void setIsbn(String isbn) {
        this.isbn = Objects.requireNonNull(isbn);
    }

    /**
     * Returns the stable catalog type identifier.
     *
     * @return book type identifier
     */
    @Override
    public String typeId() {
        return "book";
    }
}
