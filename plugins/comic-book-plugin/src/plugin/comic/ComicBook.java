package plugin.comic;

import java.util.Objects;

import app.domain.PrintedItem;

/**
 * Represents a comic book contributed by a dynamically loaded plugin.
 */
public final class ComicBook extends PrintedItem {
    private String series = "";
    private String illustrator = "";
    private boolean collectorEdition;

    /**
     * Returns the comic-book series name.
     *
     * @return series name
     */
    public String getSeries() {
        return series;
    }

    /**
     * Updates the comic-book series name.
     *
     * @param series new series name
     */
    public void setSeries(String series) {
        this.series = Objects.requireNonNull(series);
    }

    /**
     * Returns the illustrator of the comic book.
     *
     * @return illustrator name
     */
    public String getIllustrator() {
        return illustrator;
    }

    /**
     * Updates the illustrator of the comic book.
     *
     * @param illustrator new illustrator name
     */
    public void setIllustrator(String illustrator) {
        this.illustrator = Objects.requireNonNull(illustrator);
    }

    /**
     * Returns whether this edition is a collector release.
     *
     * @return true when this is a collector edition
     */
    public boolean isCollectorEdition() {
        return collectorEdition;
    }

    /**
     * Updates the collector-edition marker.
     *
     * @param collectorEdition new collector-edition marker
     */
    public void setCollectorEdition(boolean collectorEdition) {
        this.collectorEdition = collectorEdition;
    }

    /**
     * Returns the stable descriptor type identifier.
     *
     * @return comic-book type identifier
     */
    @Override
    public String typeId() {
        return "comicBook";
    }
}
