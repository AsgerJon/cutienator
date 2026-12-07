//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypeloader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloader_p.h>
#include <QtQml/private/qqmldirdata_p.h>
#include <QtQml/private/qqmlprofiler_p.h>
#include <QtQml/private/qqmlscriptblob_p.h>
#include <QtQml/private/qqmlscriptdata_p.h>
#include <QtQml/private/qqmlsourcecoordinate_p.h>
#include <QtQml/private/qqmltypedata_p.h>
#include <QtQml/private/qqmltypeloaderqmldircontent_p.h>
#include <QtQml/private/qqmltypeloaderthread_p.h>
#include <QtQml/private/qv4compiler_p.h>
#include <QtQml/private/qv4compilercontext_p.h>
#include <QtQml/private/qv4runtimecodegen_p.h>
#include <QtQml/qqmlabstracturlinterceptor.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmlextensioninterface.h>
#include <QtQml/qqmlfile.h>
#include <QtQml/qqmlnetworkaccessmanagerfactory.h>
#include <QtCore/qdir.h>
#include <QtCore/qdirlisting.h>
#include <QtCore/qfile.h>
#include <QtCore/qlibraryinfo.h>
#include <QtCore/qthread.h>
#include <functional>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmltypeloader.cpp, line 706, as _ZN14QQmlTypeLoader4Blob13PendingImportC1ERK14QQmlRefPointerIS0_EPKN3QV412CompiledData6ImportE6QFlagsIN11QQmlImports10ImportFlagEE
inline QQmlTypeLoader::Blob::PendingImport::PendingImport(
        const QQmlRefPointer<Blob> &blob, const QV4::CompiledData::Import *import,
        QQmlImports::ImportFlags flags)
    : uri(blob->stringAt(import->uriIndex))
    , qualifier(blob->stringAt(import->qualifierIndex))
    , type(static_cast<QV4::CompiledData::Import::ImportType>(quint32(import->type)))
    , location(import->location)
    , flags(flags)
    , version(import->version)
{
}
//  -----------------------------------------------------------------------

//  QQmlTypeLoader::Blob::PendingImport::PendingImport()
extern "C" Q_DECL_EXPORT
QQmlTypeLoader::Blob::PendingImport *ritual_ZN14QQmlTypeLoader4Blob13PendingImportC1Ev() {
  return new QQmlTypeLoader::Blob::PendingImport();
}

//  QQmlTypeLoader::Blob::PendingImport::PendingImport(const
//      QQmlRefPointer<Blob> &blob, const QV4::CompiledData::Import *import,
//      QQmlImports::ImportFlags flags)
extern "C" Q_DECL_EXPORT
QQmlTypeLoader::Blob::PendingImport *ritual_ZN14QQmlTypeLoader4Blob13PendingImportC1ERK14QQmlRefPointerIS0_EPKN3QV412CompiledData6ImportE6QFlagsIN11QQmlImports10ImportFlagEE(
    const QQmlRefPointer<QQmlTypeLoader::Blob> *blob,
    const QV4::CompiledData::Import *import,
    int flags) {
  return new QQmlTypeLoader::Blob::PendingImport(
      *blob,
      import,
      QFlags<QQmlImports::ImportFlag>::fromInt(flags));
}

//  QQmlTypeLoader::Blob::PendingImport::~PendingImport()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlTypeLoader4Blob13PendingImportD1Ev(
    QQmlTypeLoader::Blob::PendingImport *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qtyperevision.h>

//  QQmlTypeLoader::Blob::PendingImport::PendingImport(const
//      QQmlTypeLoader::Blob::PendingImport &other)
extern "C" Q_DECL_EXPORT
QQmlTypeLoader::Blob::PendingImport *ritual_ZN14QQmlTypeLoader4Blob13PendingImportC1ERKS1_(
    const QQmlTypeLoader::Blob::PendingImport *other) {
  return new QQmlTypeLoader::Blob::PendingImport(*other);
}

//  reads the data member QString QQmlTypeLoader::Blob::PendingImport::uri
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlTypeLoader4Blob13PendingImport3uri(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return new QString(self->uri);
}

//  writes the data member QString QQmlTypeLoader::Blob::PendingImport::uri
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport3uri(
    QQmlTypeLoader::Blob::PendingImport *self,
    const QString *value) {
  self->uri = *value;
}

//  reads the data member QString
//      QQmlTypeLoader::Blob::PendingImport::qualifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlTypeLoader4Blob13PendingImport9qualifier(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return new QString(self->qualifier);
}

//  writes the data member QString
//      QQmlTypeLoader::Blob::PendingImport::qualifier
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport9qualifier(
    QQmlTypeLoader::Blob::PendingImport *self,
    const QString *value) {
  self->qualifier = *value;
}

//  reads the data member QV4::CompiledData::Import::ImportType
//      QQmlTypeLoader::Blob::PendingImport::type
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Import::ImportType ritual_get_14QQmlTypeLoader4Blob13PendingImport4type(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return self->type;
}

//  writes the data member QV4::CompiledData::Import::ImportType
//      QQmlTypeLoader::Blob::PendingImport::type
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport4type(
    QQmlTypeLoader::Blob::PendingImport *self,
    QV4::CompiledData::Import::ImportType value) {
  self->type = value;
}

//  reads the data member QV4::CompiledData::Location
//      QQmlTypeLoader::Blob::PendingImport::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_14QQmlTypeLoader4Blob13PendingImport8location(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location
//      QQmlTypeLoader::Blob::PendingImport::location
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport8location(
    QQmlTypeLoader::Blob::PendingImport *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member QQmlImports::ImportFlags
//      QQmlTypeLoader::Blob::PendingImport::flags
extern "C" Q_DECL_EXPORT
int ritual_get_14QQmlTypeLoader4Blob13PendingImport5flags(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QQmlImports::ImportFlags
//      QQmlTypeLoader::Blob::PendingImport::flags
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport5flags(
    QQmlTypeLoader::Blob::PendingImport *self,
    int value) {
  self->flags = QFlags<QQmlImports::ImportFlag>::fromInt(value);
}

//  reads the data member quint8
//      QQmlTypeLoader::Blob::PendingImport::precedence
extern "C" Q_DECL_EXPORT
quint8 ritual_get_14QQmlTypeLoader4Blob13PendingImport10precedence(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return self->precedence;
}

//  writes the data member quint8
//      QQmlTypeLoader::Blob::PendingImport::precedence
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport10precedence(
    QQmlTypeLoader::Blob::PendingImport *self,
    quint8 value) {
  self->precedence = value;
}

//  reads the data member int QQmlTypeLoader::Blob::PendingImport::priority
extern "C" Q_DECL_EXPORT
int ritual_get_14QQmlTypeLoader4Blob13PendingImport8priority(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return self->priority;
}

//  writes the data member int QQmlTypeLoader::Blob::PendingImport::priority
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport8priority(
    QQmlTypeLoader::Blob::PendingImport *self,
    int value) {
  self->priority = value;
}

//  reads the data member QTypeRevision
//      QQmlTypeLoader::Blob::PendingImport::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_14QQmlTypeLoader4Blob13PendingImport7version(
    QQmlTypeLoader::Blob::PendingImport *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlTypeLoader::Blob::PendingImport::version
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlTypeLoader4Blob13PendingImport7version(
    QQmlTypeLoader::Blob::PendingImport *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeLoader::Blob::PendingImport, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeLoader_Blob_PendingImport() {
  return new QMetaType(QMetaType::fromType<QQmlTypeLoader::Blob::PendingImport>());
}
