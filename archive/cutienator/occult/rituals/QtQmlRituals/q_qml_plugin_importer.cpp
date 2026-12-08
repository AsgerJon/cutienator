//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpluginimporter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpluginimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qtyperevision.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlimport_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtQml/qqmlfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qpluginloader.h>
#include <QtCore/qloggingcategory.h>
#include <QtQml/qqmlextensioninterface.h>
#include <QtQml/qqmlextensionplugin.h>
#include <QtQml/private/qqmlextensionplugin_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmltypenamecache_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmltypemodule_p.h>
#include <QtQml/private/qqmltypeloaderqmldircontent_p.h>
#include <QtQml/private/qqmlpluginimporter_p.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qjsonarray.h>
#include <QtQml/private/qqmltype_p_p.h>
#include <QtQml/private/qqmlimportresolver_p.h>
#include <algorithm>
#include <functional>
#include <QtQml/private/qqmlpluginimporter_p.h>
#include <QtQml/private/qqmlimport_p.h>
#include <QtQml/private/qqmlextensionplugin_p.h>
#include <QtQml/private/qqmltypeloader_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtCore/qobject.h>
#include <QtCore/qpluginloader.h>
#include <QtCore/qdir.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qjsonarray.h>
#include <unordered_map>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::Literals::StringLiterals;

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 22, as local:qqmlpluginimporter.cpp:QmlPlugin
struct QmlPlugin
{
    using Loader = std::unique_ptr<QPluginLoader>;
    QPluginLoader *loader() const
    {
        if (auto loader = std::get_if<Loader>(&data))
            return loader->get();
        return nullptr;
    }

    bool hasInstanceOrLoader() const
    {
        if (auto instance = std::get_if<QQmlExtensionPlugin *>(&data))
            return *instance;
        return bool(std::get<Loader>(data));
    }

    QString unloadOrErrorMessage() const
    {
        if (auto instance = std::get_if<QQmlExtensionPlugin *>(&data)) {
            if (*instance)
                (*instance)->unregisterTypes();
            return {};
        }
        const Loader &loader = std::get<Loader>(data);
        if (!loader)
            return {};

#if QT_CONFIG(library)
        if (auto extensionPlugin = qobject_cast<QQmlExtensionPlugin *>(loader->instance()))
            extensionPlugin->unregisterTypes();
        if (!loader->unload())
            return loader->errorString();
#endif
        return {};
    }
    std::variant<Loader, QQmlExtensionPlugin *> data;
};

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 61, as local:qqmlpluginimporter.cpp:PluginMap
class PluginMap
{
    Q_DISABLE_COPY_MOVE(PluginMap)
public:
    PluginMap() = default;
    ~PluginMap() = default;

    // This is a std::unordered_map because QHash cannot handle move-only types.
    using Container = std::unordered_map<QString, QmlPlugin>;

private:
    QBasicMutex mutex;
    Container plugins;
    friend class PluginMapPtr;
};

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 97, as local:qqmlpluginimporter.cpp:StaticPluginMapping
struct StaticPluginMapping
{
    QStaticPlugin plugin;
    QString metadataURI;
};

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 116, as local:qqmlpluginimporter.cpp:tryExtractQmlPluginURIs
static QJsonArray tryExtractQmlPluginURIs(const QStaticPlugin &plugin)
{
    const auto isQmlPlugin = [](const QStaticPlugin &plugin, auto &&pluginMetadata) -> bool {
        const QString iid = pluginMetadata.value(QLatin1String("IID")).toString();
        const bool isQmlExtensionIID = iid == QLatin1String(QQmlEngineExtensionInterface_iid)
                || iid == QLatin1String(QQmlExtensionInterface_iid)
                || iid == QLatin1String(QQmlExtensionInterface_iid_old);
        if (Q_UNLIKELY(iid == QLatin1String(QQmlExtensionInterface_iid_old))) {
            qWarning() << QQmlImports::tr(
                    "Found plugin with old IID, this will be unsupported in upcoming Qt "
                    "releases:")
                       << pluginMetadata;
        }
        if (!isQmlExtensionIID) {
            return false;
        }

        // plugin.instance must not be called earlier to avoid instantiating
        // non-QML plugins, potentially from an unexpected thread(typeloader vs
        // main thread)
        const auto *pluginInstance = plugin.instance();
        return qobject_cast<const QQmlEngineExtensionPlugin *>(pluginInstance)
                || qobject_cast<const QQmlExtensionPlugin *>(pluginInstance);
    };

    const auto &pluginMetadata = plugin.metaData();
    if (!isQmlPlugin(plugin, pluginMetadata)) {
        return {};
    }

    const QJsonArray metadataUriList = pluginMetadata.value(QStringLiteral("uri")).toArray();
    if (metadataUriList.isEmpty()) {
        qWarning() << QQmlImports::tr("qml static plugin with name \"%2\" has no metadata URI")
                              .arg(plugin.instance()->metaObject()->className())
                   << pluginMetadata;
        return {};
    }
    return metadataUriList;
}

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 156, as local:qqmlpluginimporter.cpp:staticQmlPlugins
static QList<StaticPluginMapping> staticQmlPlugins()
{
    QList<StaticPluginMapping> qmlPlugins;
    const auto staticPlugins = QPluginLoader::staticPlugins();
    qmlPlugins.reserve(staticPlugins.size());

    for (const auto &plugin : staticPlugins) {
        // Filter out static plugins which are not Qml plugins
        const QJsonArray pluginURIs = tryExtractQmlPluginURIs(plugin);
        for (const QJsonValueConstRef &pluginURI : pluginURIs)
            qmlPlugins.append({ plugin, pluginURI.toString() });
    }
    return qmlPlugins;
}

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 229, as local:qqmlpluginimporter.cpp:lockModule
static QTypeRevision lockModule(const QString &uri, const QString &typeNamespace,
                                             QTypeRevision version, QList<QQmlError> *errors)
{
    if (!version.hasMajorVersion()) {
        version = QQmlMetaType::latestModuleVersion(uri);
        if (!version.isValid())
            errors->prepend(QQmlImports::moduleNotFoundError(uri, version));
    }
    if (version.hasMajorVersion() && !typeNamespace.isEmpty()
        && !QQmlMetaType::protectModule(uri, version, true)) {
        // Not being able to protect the module means there are not types registered for it,
        // means the plugin we loaded didn't provide any, means we didn't find the module.
        // We output the generic error message as depending on the load order of imports we may
        // hit this path or another one that only figures "plugin is already loaded but module
        // unavailable" and doesn't try to protect it anymore.
        errors->prepend(QQmlImports::moduleNotFoundError(uri, version));
        return QTypeRevision();
    }

    return version;
}

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 285, as _ZN18QQmlPluginImporter19truncateToDirectoryERK7QString
inline QString QQmlPluginImporter::truncateToDirectory(const QString &qmldirFilePath)
{
    const int slash = qmldirFilePath.lastIndexOf(u'/');
    return slash > 0 ? qmldirFilePath.left(slash) : qmldirFilePath;
}

//  from ../qtdeclarative/src/qml/qml/qqmlimport.cpp, line 35, as local:qqmlimport.cpp:QmlImportCategoryHolder
DEFINE_BOOL_CONFIG_OPTION(qmlImportTrace, QML_IMPORT_TRACE)

class QmlImportCategoryHolder
{
    Q_DISABLE_COPY_MOVE(QmlImportCategoryHolder);
public:

    QmlImportCategoryHolder() : m_category("qt.qml.import")
    {
        // We have to explicitly setEnabled() here because for categories that start with
        // "qt." it won't accept QtDebugMsg as argument. Debug messages are off by default
        // for all Qt logging categories.
        if (qmlImportTrace())
            m_category.setEnabled(QtDebugMsg, true);
    }

    ~QmlImportCategoryHolder() = default;

    const QLoggingCategory &category() const { return m_category; }

private:
    QLoggingCategory m_category;
};

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 103, as local:qqmlpluginimporter.cpp:VersionedURI
struct VersionedURI
{
    QString id;
    QTypeRevision version;
};

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 176, as local:qqmlpluginimporter.cpp:versionUriList
static QStringList versionUriList(const VersionedURI &uri)
{
    QStringList result;
    for (int mode = QQmlImports::FullyVersioned; mode <= QQmlImports::Unversioned; ++mode) {
        int index = uri.id.size();
        do {
            QString versionUri = uri.id;
            versionUri.insert(
                    index,
                    QQmlImports::versionString(uri.version, QQmlImports::ImportVersion(mode)));
            result += versionUri;

            index = uri.id.lastIndexOf(u'.', index - 1);
        } while (index > 0 && mode != QQmlImports::Unversioned);
    }
    return result;
}

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 199, as local:qqmlpluginimporter.cpp:staticQmlPluginsMatchingURI
static QList<StaticPluginMapping> staticQmlPluginsMatchingURI(const VersionedURI &uri)
{
    static const auto qmlPlugins = staticQmlPlugins();

    // Since plugin metadata URIs can be anything from
    // fully versioned to unversioned, we need to compare with differnt version strings.
    // If a module has several plugins, they must all have the same version. Start by
    // populating pluginPairs with relevant plugins to cut the list short early on:
    const QStringList versionedURIs = versionUriList(uri);
    QList<StaticPluginMapping> matches;
    std::copy_if(qmlPlugins.begin(), qmlPlugins.end(), std::back_inserter(matches),
                 [&](const auto &pluginMapping) {
                     return versionedURIs.contains(pluginMapping.metadataURI);
                 });
    return matches;
}

//  from ../qtdeclarative/src/qml/qml/qqmlimport.cpp, line 59, as _Z11lcQmlImportv
inline const QLoggingCategory &lcQmlImport()
{
    static const QmlImportCategoryHolder holder;
    return holder.category();
}

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 479, as _ZN18QQmlPluginImporter13resolvePluginERK7QStringS2_
#if defined(Q_OS_LINUX)
inline QString QQmlPluginImporter::resolvePlugin(const QString &qmldirPluginPath, const QString &baseName)
{
#if defined(Q_OS_WIN)
    static const QString prefix;
    static const QStringList suffixes = {
    # ifdef QT_DEBUG
        QLatin1String("d.dll"), // try a qmake-style debug build first
        QLatin1String(".dll")
    #else
        QLatin1String(".dll"),
        QLatin1String("d.dll") // try a qmake-style debug build after
    # endif
    };
#elif defined(Q_OS_DARWIN)
    static const QString prefix = QLatin1String("lib");
    static const QStringList suffixes = {
    # ifdef QT_DEBUG
        QLatin1String("_debug.dylib"), // try a qmake-style debug build first
        QLatin1String(".dylib"),
    # else
        QLatin1String(".dylib"),
        QLatin1String("_debug.dylib"), // try a qmake-style debug build after
    # endif
        QLatin1String(".so"),
        QLatin1String(".bundle")
    };
#else  // Unix
    static const QString prefix = QLatin1String("lib");
    static const QStringList suffixes = {
    # if defined(Q_OS_ANDROID)
        QStringLiteral(LIBS_SUFFIX),
    # endif
        QLatin1String(".so")
    };
#endif

    QStringList searchPaths = typeLoader->pluginPathList();
    bool qmldirPluginPathIsRelative = QDir::isRelativePath(qmldirPluginPath);
    if (!qmldirPluginPathIsRelative)
        searchPaths.prepend(qmldirPluginPath);

    for (const QString &pluginPath : std::as_const(searchPaths)) {
        QString resolvedBasePath;
        if (pluginPath == QLatin1String(".")) {
            if (qmldirPluginPathIsRelative && !qmldirPluginPath.isEmpty()
                    && qmldirPluginPath != QLatin1String(".")) {
                resolvedBasePath = QDir::cleanPath(qmldirPath + u'/' + qmldirPluginPath);
            } else {
                resolvedBasePath = qmldirPath;
            }
        } else {
            if (QDir::isRelativePath(pluginPath))
                resolvedBasePath = QDir::cleanPath(qmldirPath + u'/' + pluginPath);
            else
                resolvedBasePath = pluginPath;
        }

        // hack for resources, should probably go away
        if (resolvedBasePath.startsWith(u':'))
            resolvedBasePath = QCoreApplication::applicationDirPath();

        if (!resolvedBasePath.endsWith(u'/'))
            resolvedBasePath += u'/';

        QString resolvedPath = resolvedBasePath + prefix + baseName;
        for (const QString &suffix : suffixes) {
            QString cleanPath = typeLoader->cleanFilePath(resolvedPath + suffix);
            if (!cleanPath.isEmpty())
                return cleanPath;
        }

#if defined(Q_OS_ANDROID)
        if (qmldirPath.size() > 25 && qmldirPath.at(0) == QLatin1Char(':')
            && qmldirPath.at(1) == QLatin1Char('/')
            && qmldirPath.startsWith(QStringLiteral(":/android_rcc_bundle/qml/"),
                                     Qt::CaseInsensitive)) {
            QString pluginName = qmldirPath.mid(21) + u'/' + baseName;
            pluginName.replace(QLatin1Char('/'), QLatin1Char('_'));
            QString bundledPath = resolvedBasePath + QLatin1String("lib") + pluginName;
            for (const QString &suffix : suffixes) {
                const QString absolutePath = typeLoader->cleanFilePath(bundledPath + suffix);
                if (!absolutePath.isEmpty()) {
                    qWarning("The implicit resolving of Qml plugin locations using the URI "
                             "embedded in the filename has been deprecated. Please use the "
                             "modern CMake API to create QML modules or set the name of "
                             "QML plugin in qmldir file, that matches the name of plugin "
                             "on file system. The correct plugin name is '%s'.",
                             qPrintable(pluginName));
                    return absolutePath;
                }
            }
        }
#endif
    }

    qCDebug(lcQmlImport) << "resolvePlugin" << "Could not resolve dynamic plugin with base name"
                         << baseName << "in" << qmldirPath
                         << " file does not exist";

    return QString();
}
#endif  // defined(Q_OS_LINUX)

//  from ../qtdeclarative/src/qml/qml/qqmlpluginimporter.cpp, line 291, as _ZN18QQmlPluginImporter14finalizePluginEP7QObjectRK7QString
inline void QQmlPluginImporter::finalizePlugin(QObject *instance, const QString &pluginId) {
    // The plugin's per-engine initialization does not need lock protection, as this function is
    // only called from the engine specific loader thread and importDynamicPlugin as well as
    // importStaticPlugin are the only places of access.

    typeLoader->setPluginInitialized(pluginId);
    if (auto *extensionIface = qobject_cast<QQmlExtensionInterface *>(instance))
        typeLoader->initializeEngine(extensionIface, uri.toUtf8().constData());
    else if (auto *engineIface = qobject_cast<QQmlEngineExtensionInterface *>(instance))
        typeLoader->initializeEngine(engineIface, uri.toUtf8().constData());
}
//  -----------------------------------------------------------------------

//  QQmlPluginImporter::QQmlPluginImporter(const QString &uri, QTypeRevision
//      version, const QQmlTypeLoaderQmldirContent *qmldir, QQmlTypeLoader
//      *typeLoader, QList<QQmlError> *errors)
extern "C" Q_DECL_EXPORT
QQmlPluginImporter *ritual_ZN18QQmlPluginImporterC1ERK7QString13QTypeRevisionPK27QQmlTypeLoaderQmldirContentP14QQmlTypeLoaderP5QListI9QQmlErrorE(
    const QString *uri,
    const QTypeRevision *version,
    const QQmlTypeLoaderQmldirContent *qmldir,
    QQmlTypeLoader *typeLoader,
    QList<QQmlError> *errors) {
  return new QQmlPluginImporter(*uri, *version, qmldir, typeLoader, errors);
}

//  QQmlPluginImporter::~QQmlPluginImporter()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlPluginImporterD1Ev(QQmlPluginImporter *self) {
  delete self;
}

//  QString QQmlPluginImporter::truncateToDirectory(const QString
//      &qmldirFilePath)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQmlPluginImporter19truncateToDirectoryERK7QString(
    const QString *qmldirFilePath) {
  return new QString(
      QQmlPluginImporter::truncateToDirectory(
          *qmldirFilePath));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QString QQmlPluginImporter::uri
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlPluginImporter3uri(QQmlPluginImporter *self) {
  return new QString(self->uri);
}

//  reads the data member const QString QQmlPluginImporter::qmldirPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlPluginImporter10qmldirPath(
    QQmlPluginImporter *self) {
  return new QString(self->qmldirPath);
}

//  reads the data member const QQmlTypeLoaderQmldirContent *
//      QQmlPluginImporter::qmldir
extern "C" Q_DECL_EXPORT
const QQmlTypeLoaderQmldirContent *ritual_get_18QQmlPluginImporter6qmldir(
    QQmlPluginImporter *self) {
  return self->qmldir;
}

//  writes the data member const QQmlTypeLoaderQmldirContent *
//      QQmlPluginImporter::qmldir
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlPluginImporter6qmldir(
    QQmlPluginImporter *self,
    const QQmlTypeLoaderQmldirContent *value) {
  self->qmldir = value;
}

//  reads the data member QQmlTypeLoader * QQmlPluginImporter::typeLoader
extern "C" Q_DECL_EXPORT
QQmlTypeLoader *ritual_get_18QQmlPluginImporter10typeLoader(
    QQmlPluginImporter *self) {
  return self->typeLoader;
}

//  writes the data member QQmlTypeLoader * QQmlPluginImporter::typeLoader
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlPluginImporter10typeLoader(
    QQmlPluginImporter *self,
    QQmlTypeLoader *value) {
  self->typeLoader = value;
}

//  reads the data member QList<QQmlError> * QQmlPluginImporter::errors
extern "C" Q_DECL_EXPORT
QList<QQmlError> *ritual_get_18QQmlPluginImporter6errors(
    QQmlPluginImporter *self) {
  return self->errors;
}

//  writes the data member QList<QQmlError> * QQmlPluginImporter::errors
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlPluginImporter6errors(
    QQmlPluginImporter *self,
    QList<QQmlError> *value) {
  self->errors = value;
}

//  reads the data member const QTypeRevision QQmlPluginImporter::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_18QQmlPluginImporter7version(
    QQmlPluginImporter *self) {
  return new QTypeRevision(self->version);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_LINUX)
//  QString QQmlPluginImporter::resolvePlugin(const QString
//      &qmldirPluginPath, const QString &baseName)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQmlPluginImporter13resolvePluginERK7QStringS2_(
    QQmlPluginImporter *self,
    const QString *qmldirPluginPath,
    const QString *baseName) {
  return new QString(self->resolvePlugin(*qmldirPluginPath, *baseName));
}
#endif  // defined(Q_OS_LINUX)

//  void QQmlPluginImporter::finalizePlugin(QObject *instance, const QString
//      &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlPluginImporter14finalizePluginEP7QObjectRK7QString(
    QQmlPluginImporter *self,
    QObject *instance,
    const QString *path) {
  self->finalizePlugin(instance, *path);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPluginImporter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPluginImporter() {
  return new QMetaType(QMetaType::fromType<QQmlPluginImporter>());
}
