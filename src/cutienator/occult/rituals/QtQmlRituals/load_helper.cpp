//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/private/qqmlcontext_p.h>
#include <QtQml/private/qqmlpluginimporter_p.h>
#include <QtQml/private/qqmlprofiler_p.h>
#include <QtQml/private/qqmlscriptdata_p.h>
#include <QtQml/private/qqmlsourcecoordinate_p.h>
#include <QtQml/private/qqmltype_p.h>
#include <QtQml/private/qqmltypedata_p.h>
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtQml/qqml.h>
#include <QtQml/qqmlcomponent.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qqmlincubator.h>
#include <QtQml/qqmlscriptstring.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qcryptographichash.h>
#include <QtCore/qdir.h>
#include <QtCore/qdiriterator.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmutex.h>
#include <QtCore/qstandardpaths.h>
#include <QtCore/qstorageinfo.h>
#include <QtCore/qthread.h>
#include <QtCore/qtyperevision.h>
#if QT_CONFIG(qml_network)
#include <QtQml/qqmlnetworkaccessmanagerfactory.h>
#include <QtNetwork/qnetworkaccessmanager.h>
#endif
#ifdef Q_OS_WIN
#  include <QtCore/qt_windows.h>
#  include <shlobj.h>
#  include <QtCore/qlibrary.h>
#endif
#ifdef Q_OS_DARWIN
#  include <unistd.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;
using namespace Qt::Literals::StringLiterals;

//  from ../qtdeclarative/src/qml/qml/qqmlengine.cpp, line 1678, as _ZN10LoadHelper16registerCallbackEP20QQmlComponentPrivate
inline void LoadHelper::registerCallback(QQmlComponentPrivate *callback)
{
    m_callback = callback;
}

//  from ../qtdeclarative/src/qml/qml/qqmlengine.cpp, line 1683, as _ZN10LoadHelper18unregisterCallbackEP20QQmlComponentPrivate
inline void LoadHelper::unregisterCallback(QQmlComponentPrivate *callback)
{
    if (m_callback) {
        Q_ASSERT(callback == m_callback);
        m_callback = nullptr;
    }
}

//  from ../qtdeclarative/src/qml/qml/qqmlengine.cpp, line 1691, as _ZN10LoadHelper4doneEv
inline void LoadHelper::done()
{
    if (!couldFindModule()) {
        m_resolveTypeResult = ResolveTypeResult::NoSuchModule;
        return;
    }

    QQmlTypeModule *module = QQmlMetaType::typeModule(m_uri, QTypeRevision{});
    if (module) {
        m_type = module->type(m_typeName, {});
        if (m_type.isValid()) {
            m_resolveTypeResult = ResolveTypeResult::ModuleFound;
            return;
        }
    }

    // The module exists (see check above), but there is no QQmlTypeModule
    // ==> pure QML module, attempt resolveType
    QTypeRevision versionReturn;
    QList<QQmlError> errors;
    QQmlImportNamespace *ns_return = nullptr;
    m_importCache->resolveType(
            typeLoader(), m_typeName, &m_type, &versionReturn, &ns_return, &errors);
    m_resolveTypeResult = ResolveTypeResult::ModuleFound;
}

//  from ../qtdeclarative/src/qml/qml/qqmlengine.cpp, line 1717, as _ZN10LoadHelper9completedEv
inline void LoadHelper::completed()
{
    QQmlTypeLoader::Blob::completed();

    if (m_callback) {
        m_callback->completeLoadFromModule(m_uri, m_typeName);
        m_callback = nullptr;
    }
}

//  from ../qtdeclarative/src/qml/qml/qqmlengine.cpp, line 1738, as _ZNK10LoadHelper15couldFindModuleEv
inline bool LoadHelper::couldFindModule() const
{
    if (m_uri.isEmpty())
        return false;
    for (const auto &import: std::as_const(m_unresolvedImports))
        if (import->priority == 0) // compare QQmlTypeData::allDependenciesDone
            return false;
    return true;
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

//  from ../qtdeclarative/src/qml/qml/qqmlimport.cpp, line 59, as _Z11lcQmlImportv
inline const QLoggingCategory &lcQmlImport()
{
    static const QmlImportCategoryHolder holder;
    return holder.category();
}

//  from ../qtdeclarative/src/qml/qml/qqmlengine.cpp, line 1667, as _ZN10LoadHelperC1EP14QQmlTypeLoader14QAnyStringViewS2_NS0_4ModeE
inline LoadHelper::LoadHelper(
        QQmlTypeLoader *loader, QAnyStringView uri, QAnyStringView typeName,
        QQmlTypeLoader::Mode mode)
    : QQmlTypeLoader::Blob({}, QQmlDataBlob::QmlFile, loader)
    , m_uri(uri.toString())
    , m_typeName(typeName.toString())
    , m_mode(mode)
{
    m_typeLoader->loadWithStaticData(this, QByteArray(), m_mode);
}

//  from ../qtdeclarative/src/qml/qml/qqmlengine.cpp, line 1727, as _ZN10LoadHelper12dataReceivedERKN12QQmlDataBlob14SourceCodeDataE
inline void LoadHelper::dataReceived(const SourceCodeData &)
{
    auto import = std::make_shared<PendingImport>();
    import->uri = m_uri;
    QList<QQmlError> errorList;
    if (!Blob::addImport(import, &errorList)) {
        qCDebug(lcQmlImport) << "LoadHelper: Errors loading " << m_uri << errorList;
        m_uri.clear(); // reset m_uri to remember the failure
    }
}
//  -----------------------------------------------------------------------

//  QQmlType LoadHelper::type() const
extern "C" Q_DECL_EXPORT
QQmlType *ritual_ZNK10LoadHelper4typeEv(const LoadHelper *self) {
  return new QQmlType(self->type());
}

//  QQmlTypeLoader::Mode LoadHelper::mode() const
extern "C" Q_DECL_EXPORT
QQmlTypeLoader::Mode ritual_ZNK10LoadHelper4modeEv(const LoadHelper *self) {
  return self->mode();
}

//  ResolveTypeResult LoadHelper::resolveTypeResult() const
extern "C" Q_DECL_EXPORT
LoadHelper::ResolveTypeResult ritual_ZNK10LoadHelper17resolveTypeResultEv(
    const LoadHelper *self) {
  return self->resolveTypeResult();
}

//  void LoadHelper::registerCallback(QQmlComponentPrivate *callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN10LoadHelper16registerCallbackEP20QQmlComponentPrivate(
    LoadHelper *self,
    QQmlComponentPrivate *callback) {
  self->registerCallback(callback);
}

//  void LoadHelper::unregisterCallback(QQmlComponentPrivate *callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN10LoadHelper18unregisterCallbackEP20QQmlComponentPrivate(
    LoadHelper *self,
    QQmlComponentPrivate *callback) {
  self->unregisterCallback(callback);
}

//  void LoadHelper::done()
extern "C" Q_DECL_EXPORT
void ritual_ZN10LoadHelper4doneEv(LoadHelper *self) {
  self->done();
}

//  void LoadHelper::completed()
extern "C" Q_DECL_EXPORT
void ritual_ZN10LoadHelper9completedEv(LoadHelper *self) {
  self->completed();
}

//  void LoadHelper::initializeFromCachedUnit(const
//      QQmlPrivate::CachedQmlUnit *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10LoadHelper24initializeFromCachedUnitEPKN11QQmlPrivate13CachedQmlUnitE(
    LoadHelper *self,
    const QQmlPrivate::CachedQmlUnit *a0) {
  self->initializeFromCachedUnit(a0);
}

//  bool LoadHelper::couldFindModule() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10LoadHelper15couldFindModuleEv(const LoadHelper *self) {
  return self->couldFindModule();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString LoadHelper::m_uri
extern "C" Q_DECL_EXPORT
QString *ritual_get_10LoadHelper5m_uri(LoadHelper *self) {
  return new QString(self->m_uri);
}

//  writes the data member QString LoadHelper::m_uri
extern "C" Q_DECL_EXPORT
void ritual_set_10LoadHelper5m_uri(LoadHelper *self, const QString *value) {
  self->m_uri = *value;
}

//  reads the data member QString LoadHelper::m_typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_10LoadHelper10m_typeName(LoadHelper *self) {
  return new QString(self->m_typeName);
}

//  writes the data member QString LoadHelper::m_typeName
extern "C" Q_DECL_EXPORT
void ritual_set_10LoadHelper10m_typeName(
    LoadHelper *self,
    const QString *value) {
  self->m_typeName = *value;
}

//  reads the data member QQmlType LoadHelper::m_type
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_10LoadHelper6m_type(LoadHelper *self) {
  return &self->m_type;
}

//  writes the data member QQmlType LoadHelper::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_10LoadHelper6m_type(
    LoadHelper *self,
    const QQmlType *value) {
  self->m_type = *value;
}

//  reads the data member QQmlComponentPrivate * LoadHelper::m_callback
extern "C" Q_DECL_EXPORT
QQmlComponentPrivate *ritual_get_10LoadHelper10m_callback(LoadHelper *self) {
  return self->m_callback;
}

//  writes the data member QQmlComponentPrivate * LoadHelper::m_callback
extern "C" Q_DECL_EXPORT
void ritual_set_10LoadHelper10m_callback(
    LoadHelper *self,
    QQmlComponentPrivate *value) {
  self->m_callback = value;
}

//  reads the data member QQmlTypeLoader::Mode LoadHelper::m_mode
extern "C" Q_DECL_EXPORT
QQmlTypeLoader::Mode ritual_get_10LoadHelper6m_mode(LoadHelper *self) {
  return self->m_mode;
}

//  writes the data member QQmlTypeLoader::Mode LoadHelper::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_10LoadHelper6m_mode(
    LoadHelper *self,
    QQmlTypeLoader::Mode value) {
  self->m_mode = value;
}

//  reads the data member ResolveTypeResult LoadHelper::m_resolveTypeResult
extern "C" Q_DECL_EXPORT
LoadHelper::ResolveTypeResult ritual_get_10LoadHelper19m_resolveTypeResult(
    LoadHelper *self) {
  return self->m_resolveTypeResult;
}

//  writes the data member ResolveTypeResult LoadHelper::m_resolveTypeResult
extern "C" Q_DECL_EXPORT
void ritual_set_10LoadHelper19m_resolveTypeResult(
    LoadHelper *self,
    LoadHelper::ResolveTypeResult value) {
  self->m_resolveTypeResult = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQml/private/qqmldatablob_p.h>

//  void LoadHelper::dataReceived(const SourceCodeData &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10LoadHelper12dataReceivedERKN12QQmlDataBlob14SourceCodeDataE(
    LoadHelper *self,
    const QQmlDataBlob::SourceCodeData *a0) {
  self->dataReceived(*a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of LoadHelper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_LoadHelper() {
  return new QMetaType(QMetaType::fromType<LoadHelper>());
}
