//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlimport_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlimport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qtyperevision.h>
#include <QtCore/QTypeRevision>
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

//  from ../qtdeclarative/src/qml/qml/qqmlimport.cpp, line 506, as _ZN18QQmlImportInstance19getVersionedScriptsERK5QListIN13QQmlDirParser6ScriptEE13QTypeRevision
inline QQmlDirScripts QQmlImportInstance::getVersionedScripts(const QQmlDirScripts &qmldirscripts,
                                                       QTypeRevision version)
{
    QMap<QString, QQmlDirParser::Script> versioned;

    for (QList<QQmlDirParser::Script>::const_iterator sit = qmldirscripts.constBegin();
         sit != qmldirscripts.constEnd(); ++sit) {
        // Only include scripts that match our requested version
        if ((!version.hasMajorVersion() || (sit->version.majorVersion() == version.majorVersion()))
                && (!version.hasMinorVersion()
                    || (sit->version.minorVersion() <= version.minorVersion()))) {
            // Load the highest version that matches
            const auto vit = versioned.constFind(sit->nameSpace);
            if (vit == versioned.cend()
                    || (vit->version.minorVersion() < sit->version.minorVersion())) {
                versioned.insert(sit->nameSpace, *sit);
            }
        }
    }

    return versioned.values();
}
//  -----------------------------------------------------------------------

//  QQmlDirScripts QQmlImportInstance::getVersionedScripts(const
//      QQmlDirScripts &qmldirscripts, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlDirScripts *ritual_ZN18QQmlImportInstance19getVersionedScriptsERK5QListIN13QQmlDirParser6ScriptEE13QTypeRevision(
    const QQmlDirScripts *qmldirscripts,
    const QTypeRevision *version) {
  return new QQmlDirScripts(
      QQmlImportInstance::getVersionedScripts(
          *qmldirscripts,
          *version));
}

//  QQmlImportInstance::~QQmlImportInstance()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlImportInstanceD1Ev(QQmlImportInstance *self) {
  delete self;
}

//  a QQmlDirScripts a ritual of QQmlImportInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlImportInstance__QQmlDirScripts(QQmlDirScripts *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/private/qqmldirparser_p.h>
#include <QtCore/qlist.h>

//  QQmlImportInstance::QQmlImportInstance()
extern "C" Q_DECL_EXPORT
QQmlImportInstance *ritual_ZN18QQmlImportInstanceC1Ev() {
  return new QQmlImportInstance();
}

//  QQmlImportInstance::QQmlImportInstance(const QQmlImportInstance &other)
extern "C" Q_DECL_EXPORT
QQmlImportInstance *ritual_ZN18QQmlImportInstanceC1ERKS_(
    const QQmlImportInstance *other) {
  return new QQmlImportInstance(*other);
}

//  reads the data member QString QQmlImportInstance::uri
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlImportInstance3uri(QQmlImportInstance *self) {
  return new QString(self->uri);
}

//  writes the data member QString QQmlImportInstance::uri
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance3uri(
    QQmlImportInstance *self,
    const QString *value) {
  self->uri = *value;
}

//  reads the data member QString QQmlImportInstance::url
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlImportInstance3url(QQmlImportInstance *self) {
  return new QString(self->url);
}

//  writes the data member QString QQmlImportInstance::url
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance3url(
    QQmlImportInstance *self,
    const QString *value) {
  self->url = *value;
}

//  reads the data member QTypeRevision QQmlImportInstance::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_18QQmlImportInstance7version(
    QQmlImportInstance *self) {
  return &self->version;
}

//  writes the data member QTypeRevision QQmlImportInstance::version
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance7version(
    QQmlImportInstance *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member bool QQmlImportInstance::isLibrary
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlImportInstance9isLibrary(QQmlImportInstance *self) {
  return self->isLibrary;
}

//  writes the data member bool QQmlImportInstance::isLibrary
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance9isLibrary(
    QQmlImportInstance *self,
    bool value) {
  self->isLibrary = value;
}

//  reads the data member bool QQmlImportInstance::implicitlyImported
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlImportInstance18implicitlyImported(
    QQmlImportInstance *self) {
  return self->implicitlyImported;
}

//  writes the data member bool QQmlImportInstance::implicitlyImported
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance18implicitlyImported(
    QQmlImportInstance *self,
    bool value) {
  self->implicitlyImported = value;
}

//  reads the data member bool QQmlImportInstance::isInlineComponent
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlImportInstance17isInlineComponent(
    QQmlImportInstance *self) {
  return self->isInlineComponent;
}

//  writes the data member bool QQmlImportInstance::isInlineComponent
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance17isInlineComponent(
    QQmlImportInstance *self,
    bool value) {
  self->isInlineComponent = value;
}

//  reads the data member quint8 QQmlImportInstance::precedence
extern "C" Q_DECL_EXPORT
quint8 ritual_get_18QQmlImportInstance10precedence(
    QQmlImportInstance *self) {
  return self->precedence;
}

//  writes the data member quint8 QQmlImportInstance::precedence
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance10precedence(
    QQmlImportInstance *self,
    quint8 value) {
  self->precedence = value;
}

//  reads the data member QQmlDirScripts QQmlImportInstance::qmlDirScripts
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Script> *ritual_get_18QQmlImportInstance13qmlDirScripts(
    QQmlImportInstance *self) {
  return &self->qmlDirScripts;
}

//  writes the data member QQmlDirScripts QQmlImportInstance::qmlDirScripts
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlImportInstance13qmlDirScripts(
    QQmlImportInstance *self,
    const QList<QQmlDirParser::Script> *value) {
  self->qmlDirScripts = *value;
}

//  QList<QQmlImportInstance *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlImportInstance *> *ritual_list_make_QQmlImportInstance_ptr() {
  return new QList<QQmlImportInstance *>();
}

//  void QList<QQmlImportInstance *>::append(const QQmlImportInstance *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlImportInstance_ptr(
    QList<QQmlImportInstance *> *self,
    QQmlImportInstance *element) {
  self->append(element);
}

//  qsizetype QList<QQmlImportInstance *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlImportInstance_ptr(
    const QList<QQmlImportInstance *> *self) {
  return self->size();
}

//  const QQmlImportInstance * &QList<QQmlImportInstance *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlImportInstance *ritual_list_at_QQmlImportInstance_ptr(
    const QList<QQmlImportInstance *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlImportInstance *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlImportInstance_ptr(
    QList<QQmlImportInstance *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlImportInstance, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlImportInstance() {
  return new QMetaType(QMetaType::fromType<QQmlImportInstance>());
}

//  the QMetaType of QList<QQmlImportInstance *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlImportInstance_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlImportInstance *>>());
}

//  the QMetaSequence of QList<QQmlImportInstance *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlImportInstance_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlImportInstance *>>());
}
