package app.domain;

import java.util.Objects;

/**
 * Represents one audio book in the media library.
 */
public final class AudioBook extends DigitalItem {
    private int durationMinutes;
    private String narrator = "";

    /**
     * Returns the duration of the audio book in minutes.
     *
     * @return duration in minutes
     */
    public int getDurationMinutes() {
        return durationMinutes;
    }

    /**
     * Updates the duration of the audio book in minutes.
     *
     * @param durationMinutes new duration in minutes
     */
    public void setDurationMinutes(int durationMinutes) {
        this.durationMinutes = durationMinutes;
    }

    /**
     * Returns the narrator name.
     *
     * @return narrator name
     */
    public String getNarrator() {
        return narrator;
    }

    /**
     * Updates the narrator name.
     *
     * @param narrator new narrator name
     */
    public void setNarrator(String narrator) {
        this.narrator = Objects.requireNonNull(narrator);
    }

    /**
     * Returns the stable catalog type identifier.
     *
     * @return audio-book type identifier
     */
    @Override
    public String typeId() {
        return "audiobook";
    }
}
