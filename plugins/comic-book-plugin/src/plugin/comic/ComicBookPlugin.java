package plugin.comic;

import java.util.List;

import app.catalog.ItemDescriptor;
import app.catalog.MediaCatalog;
import app.catalog.PropertyDefinition;
import app.catalog.ValueCodecs;
import app.plugin.MediaPlugin;

/**
 * Registers the comic-book extension in the base application.
 */
public final class ComicBookPlugin implements MediaPlugin {

    /**
     * Returns the stable internal identifier of the plugin.
     *
     * @return plugin identifier
     */
    @Override
    public String pluginId() {
        return "comic-book-plugin";
    }

    /**
     * Returns the user-facing plugin name.
     *
     * @return plugin name
     */
    @Override
    public String pluginName() {
        return "Comic Book Plugin";
    }

    /**
     * Registers the new media-item type provided by the plugin.
     *
     * @param builder plugin descriptor builder
     */
    @Override
    public void register(MediaCatalog.Builder builder) {
        builder.addDescriptor(
                new ItemDescriptor(
                        "comicBook",
                        "Comic Book",
                        ComicBook::new,
                        MediaCatalog.mergeProperties(
                                MediaCatalog.printedProperties(),
                                List.of(
                                        PropertyDefinition.of("series", "Series", ValueCodecs.STRING,
                                                ComicBook::getSeries, ComicBook::setSeries),
                                        PropertyDefinition.of("illustrator", "Illustrator", ValueCodecs.STRING,
                                                ComicBook::getIllustrator, ComicBook::setIllustrator),
                                        PropertyDefinition.of("collectorEdition", "Collector edition", ValueCodecs.BOOLEAN,
                                                ComicBook::isCollectorEdition, ComicBook::setCollectorEdition)
                                )
                        )
                )
        );
    }
}
