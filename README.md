# Media Library BSON Project

This project now covers:
- assignment 3, "Object Serialization";
- assignment 4, "Plugins - Hierarchy" on the 8-point level.

Variant calculation:
- Student number in group: `9`
- Formula: `(9 MOD 5) + 1 = 5`
- Serialization format: `BSON`

## Subject Area

The selected subject area is a media library.

Class hierarchy:
- `MediaItem`
- `PrintedItem extends MediaItem`
- `DigitalItem extends MediaItem`
- `Book extends PrintedItem`
- `Magazine extends PrintedItem`
- `EBook extends DigitalItem`
- `AudioBook extends DigitalItem`

The hierarchy contains 7 classes.

## Functional Requirements

The Swing interface supports:
- adding items to the list;
- editing item properties;
- removing items from the list;
- serializing the list to a `.bson` file;
- deserializing the list from a `.bson` file.

## Extensibility

The application does not serialize classes through `if-else`, `switch-case`, or reflection.

The base program is extensible through:
- `ItemDescriptor` for concrete item types;
- `PropertyDefinition` for editable and serializable fields;
- `MediaCatalog.Builder` as the registry builder for built-in and plugin descriptors;
- `MediaPlugin` as the contract for dynamically loaded extensions;
- `PluginLoader` for scanning the `plugins` folder and loading plugin JAR files through `ServiceLoader`.

The Swing UI, editor, table model, and BSON serializer are descriptor-driven. When a plugin registers a new descriptor, the new class automatically becomes available in the add dialog, edit dialog, table details, and serialization layer.

## Plugin Module

The project contains a separate plugin module in `plugins/comic-book-plugin`.

The plugin contributes:
- `ComicBook extends PrintedItem`;
- additional properties: `series`, `illustrator`, `collectorEdition`;
- dynamic registration through `ComicBookPlugin`.

The plugin is not compiled together with the base application source tree. It is built into a separate JAR and loaded dynamically from the plugin folder at startup.

## Project Structure

- `src/app/Main.java` - application entry point
- `src/app/domain` - class hierarchy of the subject area
- `src/app/catalog` - descriptors and editable property definitions
- `src/app/plugin` - dynamic plugin contract and loader
- `src/app/serialization` - list serializer
- `src/app/serialization/bson` - low-level BSON implementation
- `src/app/storage` - in-memory item storage
- `src/app/ui/swing` - graphical interface on Swing
- `plugins` - external plugin modules and plugin build script

## Build And Run

Compile the base application:

```bash
javac -d out $(find src -name '*.java' -print)
```

Build plugin modules:

```bash
sh plugins/build-plugins.sh
```

Run:

```bash
java -cp out app.Main
```

## How Dynamic Loading Works

1. `Main` uses the constant plugin directory path `Path.of("plugins")`.
2. `PluginLoader` scans this folder recursively and collects plugin JAR files.
3. `ServiceLoader` discovers classes that implement `app.plugin.MediaPlugin`.
4. Each plugin registers one or more `ItemDescriptor` objects through `MediaCatalog.Builder`.
5. The ready catalog is passed to the Swing UI and BSON serializer, so newly registered classes immediately appear in the interface and persistence layer.

## Control Questions

1. Dynamic module loading is used so the base application can be extended with new hierarchy classes without recompiling or editing the main source code.
2. The program finds plugins by scanning the `plugins` folder for JAR files and uses `ServiceLoader` to instantiate `MediaPlugin` providers.
3. The base program understands that a new class was added when the plugin registers a new `ItemDescriptor`; this descriptor becomes the source of truth for the UI, serialization, and object creation.
4. If a plugin class does not implement the required abstract methods of `MediaItem`, it will not compile; if plugin registration is invalid at runtime, the loader catches the error, skips the broken plugin, and keeps the base application working.
5. Without dynamic loading, the base program would need source-code changes in the catalog registration, recompilation, and usually manual UI updates for every new class.
6. On the 10-point level, the application can verify the authenticity of a module by checking a digital signature, activation time, and file integrity before loading the plugin.
7. A correct plugin should include the new hierarchy class, the class implementing `MediaPlugin`, descriptor registration code, the `META-INF/services/app.plugin.MediaPlugin` provider file, and the compiled JAR placed in the plugin folder.
