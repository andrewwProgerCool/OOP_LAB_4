package app.serialization;

import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

import app.catalog.ItemDescriptor;
import app.catalog.MediaCatalog;
import app.domain.MediaItem;
import app.serialization.bson.BsonArray;
import app.serialization.bson.BsonBinary;
import app.serialization.bson.BsonDocument;

/**
 * Serializes the media-library collection to and from BSON files.
 */
public final class LibraryBsonSerializer {
    private static final String SCHEMA_NAME = "media-library-bson-v1";

    private final MediaCatalog catalog;

    /**
     * Creates the serializer that uses the provided catalog descriptors.
     *
     * @param catalog descriptor registry
     */
    public LibraryBsonSerializer(MediaCatalog catalog) {
        this.catalog = Objects.requireNonNull(catalog);
    }

    /**
     * Saves the provided items into a BSON file.
     *
     * @param path target file path
     * @param items items to serialize
     * @throws IOException when file I/O fails
     */
    public void save(Path path, List<MediaItem> items) throws IOException {
        BsonArray array = new BsonArray();
        for (MediaItem item : items) {
            array.addDocument(catalog.descriptorOf(item).toDocument(item));
        }

        BsonDocument root = new BsonDocument();
        root.putString("schema", SCHEMA_NAME);
        root.putArray("items", array);
        BsonBinary.write(path, root);
    }

    /**
     * Loads media items from a BSON file.
     *
     * @param path source file path
     * @return immutable list of loaded items
     * @throws IOException when file I/O fails
     */
    public List<MediaItem> load(Path path) throws IOException {
        BsonDocument root = BsonBinary.read(path);
        validateSchema(root.getString("schema"));

        List<MediaItem> result = new ArrayList<>();
        for (BsonDocument document : root.getArray("items").documents()) {
            String typeId = document.getString("typeId");
            ItemDescriptor descriptor = catalog.require(typeId);
            result.add(descriptor.fromDocument(document));
        }
        return List.copyOf(result);
    }

    /**
     * Verifies that the file uses the supported BSON schema.
     *
     * @param schemaName schema identifier read from the file
     */
    private void validateSchema(String schemaName) {
        if (!SCHEMA_NAME.equals(schemaName)) {
            throw new IllegalStateException("Unsupported BSON schema: " + schemaName);
        }
    }
}
