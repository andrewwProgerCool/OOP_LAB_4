package app.domain;

import java.util.Objects;

/**
 * Defines the common state shared by all media-library items.
 */
public abstract class MediaItem {
    private String id = "";
    private String title = "";
    private String creator = "";
    private int year;

    /**
     * Returns the unique logical item identifier.
     *
     * @return item identifier
     */
    public String getId() {
        return id;
    }

    /**
     * Updates the unique logical item identifier.
     *
     * @param id new item identifier
     */
    public void setId(String id) {
        this.id = Objects.requireNonNull(id);
    }

    /**
     * Returns the item title.
     *
     * @return item title
     */
    public String getTitle() {
        return title;
    }

    /**
     * Updates the item title.
     *
     * @param title new item title
     */
    public void setTitle(String title) {
        this.title = Objects.requireNonNull(title);
    }

    /**
     * Returns the creator of the item.
     *
     * @return creator name
     */
    public String getCreator() {
        return creator;
    }

    /**
     * Updates the creator of the item.
     *
     * @param creator new creator name
     */
    public void setCreator(String creator) {
        this.creator = Objects.requireNonNull(creator);
    }

    /**
     * Returns the publication or release year.
     *
     * @return release year
     */
    public int getYear() {
        return year;
    }

    /**
     * Updates the publication or release year.
     *
     * @param year new release year
     */
    public void setYear(int year) {
        this.year = year;
    }

    /**
     * Returns the stable type identifier used by the catalog.
     *
     * @return catalog type identifier
     */
    public abstract String typeId();
}
