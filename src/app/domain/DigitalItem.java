package app.domain;

/**
 * Stores the common properties shared by digital media items.
 */
public abstract class DigitalItem extends MediaItem {
    private double fileSizeMb;
    private boolean downloadable;

    /**
     * Returns the file size in megabytes.
     *
     * @return file size in MB
     */
    public double getFileSizeMb() {
        return fileSizeMb;
    }

    /**
     * Updates the file size in megabytes.
     *
     * @param fileSizeMb new file size
     */
    public void setFileSizeMb(double fileSizeMb) {
        this.fileSizeMb = fileSizeMb;
    }

    /**
     * Returns whether the item can be downloaded.
     *
     * @return true when the item is downloadable
     */
    public boolean isDownloadable() {
        return downloadable;
    }

    /**
     * Updates the downloadable flag.
     *
     * @param downloadable new downloadable flag
     */
    public void setDownloadable(boolean downloadable) {
        this.downloadable = downloadable;
    }
}
