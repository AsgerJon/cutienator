//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlimport_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlimport_p.h>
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

//  from ../qtdeclarative/src/qml/qml/qqmlimport.cpp, line 786, as _ZNK19QQmlImportNamespace21findImportByModuleUriERK7QString13QTypeRevision
inline QQmlImportInstance *QQmlImportNamespace::findImportByModuleUri(
        const QString &moduleUri, QTypeRevision version) const
{
    const auto end = imports.cend();
    const auto it = std::find_if(imports.cbegin(), end, [&](const QQmlImportInstance *import) {
        return import->uri == moduleUri && import->version == version;
    });
    return it == end ? nullptr : *it;
}

//  from ../qtdeclarative/src/qml/qml/qqmlimport.cpp, line 796, as _ZNK19QQmlImportNamespace20findImportByLocationERK7QString13QTypeRevision
inline QQmlImportInstance *QQmlImportNamespace::findImportByLocation(
        const QString &location, QTypeRevision version) const
{
    const auto end = imports.cend();
    const auto it = std::find_if(imports.cbegin(), end, [&](const QQmlImportInstance *import) {
        return import->url == location && import->version == version;
    });
    return it == end ? nullptr : *it;
}
//  -----------------------------------------------------------------------

//  QQmlImportNamespace::QQmlImportNamespace()
extern "C" Q_DECL_EXPORT
QQmlImportNamespace *ritual_ZN19QQmlImportNamespaceC1Ev() {
  return new QQmlImportNamespace();
}

//  QQmlImportNamespace::~QQmlImportNamespace()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlImportNamespaceD1Ev(QQmlImportNamespace *self) {
  delete self;
}

//  QQmlImportInstance *QQmlImportNamespace::findImportByModuleUri(const
//      QString &moduleUri, QTypeRevision version) const
extern "C" Q_DECL_EXPORT
QQmlImportInstance *ritual_ZNK19QQmlImportNamespace21findImportByModuleUriERK7QString13QTypeRevision(
    const QQmlImportNamespace *self,
    const QString *moduleUri,
    const QTypeRevision *version) {
  return self->findImportByModuleUri(*moduleUri, *version);
}

//  QQmlImportInstance *QQmlImportNamespace::findImportByLocation(const
//      QString &location, QTypeRevision version) const
extern "C" Q_DECL_EXPORT
QQmlImportInstance *ritual_ZNK19QQmlImportNamespace20findImportByLocationERK7QString13QTypeRevision(
    const QQmlImportNamespace *self,
    const QString *location,
    const QTypeRevision *version) {
  return self->findImportByLocation(*location, *version);
}

//  bool QQmlImportNamespace::needsSorting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQmlImportNamespace12needsSortingEv(
    const QQmlImportNamespace *self) {
  return self->needsSorting();
}

//  void QQmlImportNamespace::setNeedsSorting(bool needsSorting)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlImportNamespace15setNeedsSortingEb(
    QQmlImportNamespace *self,
    bool needsSorting) {
  self->setNeedsSorting(needsSorting);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qhashedstring_p.h>
#include <QtCore/qlist.h>

//  QQmlImportNamespace::QQmlImportNamespace(const QQmlImportNamespace
//      &other)
extern "C" Q_DECL_EXPORT
QQmlImportNamespace *ritual_ZN19QQmlImportNamespaceC1ERKS_(
    const QQmlImportNamespace *other) {
  return new QQmlImportNamespace(*other);
}

//  reads the data member QList<QQmlImportInstance *>
//      QQmlImportNamespace::imports
extern "C" Q_DECL_EXPORT
QList<QQmlImportInstance *> *ritual_get_19QQmlImportNamespace7imports(
    QQmlImportNamespace *self) {
  return &self->imports;
}

//  writes the data member QList<QQmlImportInstance *>
//      QQmlImportNamespace::imports
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlImportNamespace7imports(
    QQmlImportNamespace *self,
    const QList<QQmlImportInstance *> *value) {
  self->imports = *value;
}

//  reads the data member QHashedString QQmlImportNamespace::prefix
extern "C" Q_DECL_EXPORT
QHashedString *ritual_get_19QQmlImportNamespace6prefix(
    QQmlImportNamespace *self) {
  return &self->prefix;
}

//  writes the data member QHashedString QQmlImportNamespace::prefix
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlImportNamespace6prefix(
    QQmlImportNamespace *self,
    const QHashedString *value) {
  self->prefix = *value;
}

//  reads the data member QQmlImportNamespace *
//      QQmlImportNamespace::nextNamespace
extern "C" Q_DECL_EXPORT
QQmlImportNamespace *ritual_get_19QQmlImportNamespace13nextNamespace(
    QQmlImportNamespace *self) {
  return self->nextNamespace;
}

//  writes the data member QQmlImportNamespace *
//      QQmlImportNamespace::nextNamespace
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlImportNamespace13nextNamespace(
    QQmlImportNamespace *self,
    QQmlImportNamespace *value) {
  self->nextNamespace = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlImportNamespace, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlImportNamespace() {
  return new QMetaType(QMetaType::fromType<QQmlImportNamespace>());
}
