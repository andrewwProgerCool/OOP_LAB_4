package app.domain;

/**
 * Represents one magazine issue in the media library.
 */
public final class Magazine extends PrintedItem {
    private int issueNumber;
    private boolean monthly;

    /**
     * Returns the issue number of the magazine.
     *
     * @return issue number
     */
    public int getIssueNumber() {
        return issueNumber;
    }

    /**
     * Updates the issue number of the magazine.
     *
     * @param issueNumber new issue number
     */
    public void setIssueNumber(int issueNumber) {
        this.issueNumber = issueNumber;
    }

    /**
     * Returns whether the magazine is published monthly.
     *
     * @return true when the magazine is monthly
     */
    public boolean isMonthly() {
        return monthly;
    }

    /**
     * Updates the monthly publication flag.
     *
     * @param monthly new monthly flag
     */
    public void setMonthly(boolean monthly) {
        this.monthly = monthly;
    }

    /**
     * Returns the stable catalog type identifier.
     *
     * @return magazine type identifier
     */
    @Override
    public String typeId() {
        return "magazine";
    }
}
