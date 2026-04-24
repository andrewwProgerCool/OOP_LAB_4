package app.domain;

import java.util.Objects;

/**
 * Represents one electronic book in the media library.
 */
public final class EBook extends DigitalItem {
    private String format = "";
    private boolean drmProtected;

    /**
     * Returns the file format of the e-book.
     *
     * @return e-book format
     */
    public String getFormat() {
        return format;
    }

    /**
     * Updates the file format of the e-book.
     *
     * @param format new file format
     */
    public void setFormat(String format) {
        this.format = Objects.requireNonNull(format);
    }

    /**
     * Returns whether the e-book is DRM protected.
     *
     * @return true when DRM protection is enabled
     */
    public boolean isDrmProtected() {
        return drmProtected;
    }

    /**
     * Updates the DRM protection flag.
     *
     * @param drmProtected new DRM flag
     */
    public void setDrmProtected(boolean drmProtected) {
        this.drmProtected = drmProtected;
    }

    /**
     * Returns the stable catalog type identifier.
     *
     * @return e-book type identifier
     */
    @Override
    public String typeId() {
        return "ebook";
    }
}
