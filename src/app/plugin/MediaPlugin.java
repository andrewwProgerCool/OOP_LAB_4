package app.plugin;

import app.catalog.MediaCatalog;

/**
 * Defines one dynamically loadable extension that can register new media item types.
 */
public interface MediaPlugin {

    /**
     * Returns the stable internal identifier of the plugin.
     *
     * @return plugin identifier
     */
    String pluginId();

    /**
     * Returns the user-facing plugin name.
     *
     * @return plugin name
     */
    String pluginName();

    /**
     * Registers all descriptors contributed by the plugin.
     *
     * @param builder temporary builder used for plugin registration
     */
    void register(MediaCatalog.Builder builder);
}
