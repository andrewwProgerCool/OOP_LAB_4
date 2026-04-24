package app.domain;

/**
 * Stores the common properties shared by printed media items.
 */
public abstract class PrintedItem extends MediaItem {
    private int pageCount;
    private boolean hardcover;

    /**
     * Returns the number of pages.
     *
     * @return page count
     */
    public int getPageCount() {
        return pageCount;
    }

    /**
     * Updates the number of pages.
     *
     * @param pageCount new page count
     */
    public void setPageCount(int pageCount) {
        this.pageCount = pageCount;
    }

    /**
     * Returns whether the item has a hardcover.
     *
     * @return true when the item is hardcover
     */
    public boolean isHardcover() {
        return hardcover;
    }

    /**
     * Updates the hardcover flag.
     *
     * @param hardcover new hardcover flag
     */
    public void setHardcover(boolean hardcover) {
        this.hardcover = hardcover;
    }
}
