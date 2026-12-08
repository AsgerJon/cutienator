//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qtyperevision.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsimporter_p.h>
#include <QtQmlCompiler/private/qqmljstypedescriptionreader_p.h>
#include <QtQmlCompiler/private/qqmljstypereader_p.h>
#include <QtQmlCompiler/private/qqmljsimportvisitor_p.h>
#include <QtQmlCompiler/private/qqmljslogger_p.h>
#include <QtQmlCompiler/private/qqmljsutils_p.h>
#include <QtQml/private/qqmlimportresolver_p.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qdiriterator.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtdeclarative/src/qmlcompiler/qqmljsimporter.cpp, line 26, as _ZN6QQmlJS6ImportC1E7QStringS1_13QTypeRevisionbb
inline QQmlJS::Import::Import(QString prefix, QString name, QTypeRevision version, bool isFile,
                       bool isDependency) :
      m_prefix(std::move(prefix)),
      m_name(std::move(name)),
      m_version(version),
      m_isFile(isFile),
      m_isDependency(isDependency)
{
}

//  from ../qtdeclarative/src/qmlcompiler/qqmljsimporter.cpp, line 36, as _ZNK6QQmlJS6Import7isValidEv
inline bool QQmlJS::Import::isValid() const
{
    return !m_name.isEmpty();
}
//  -----------------------------------------------------------------------

//  QQmlJS::Import::Import()
extern "C" Q_DECL_EXPORT
QQmlJS::Import *ritual_ZN6QQmlJS6ImportC1Ev() {
  return new QQmlJS::Import();
}

//  QQmlJS::Import::Import(QString prefix, QString name, QTypeRevision
//      version, bool isFile, bool isDependency)
extern "C" Q_DECL_EXPORT
QQmlJS::Import *ritual_ZN6QQmlJS6ImportC1E7QStringS1_13QTypeRevisionbb(
    const QString *prefix,
    const QString *name,
    const QTypeRevision *version,
    bool isFile,
    bool isDependency) {
  return new QQmlJS::Import(*prefix, *name, *version, isFile, isDependency);
}

//  bool QQmlJS::Import::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS6Import7isValidEv(const QQmlJS::Import *self) {
  return self->isValid();
}

//  QString QQmlJS::Import::prefix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS6Import6prefixEv(const QQmlJS::Import *self) {
  return new QString(self->prefix());
}

//  QString QQmlJS::Import::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS6Import4nameEv(const QQmlJS::Import *self) {
  return new QString(self->name());
}

//  QTypeRevision QQmlJS::Import::version() const
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZNK6QQmlJS6Import7versionEv(
    const QQmlJS::Import *self) {
  return new QTypeRevision(self->version());
}

//  bool QQmlJS::Import::isFile() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS6Import6isFileEv(const QQmlJS::Import *self) {
  return self->isFile();
}

//  bool QQmlJS::Import::isDependency() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS6Import12isDependencyEv(const QQmlJS::Import *self) {
  return self->isDependency();
}

//  bool operator==(const Import &a, const Import &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJSeqERKNS_6ImportES2_(
    const QQmlJS::Import *a,
    const QQmlJS::Import *b) {
  return operator==(*a, *b);
}

//  QQmlJS::Import::~Import()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS6ImportD1Ev(QQmlJS::Import *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJS::Import::Import(const QQmlJS::Import &other)
extern "C" Q_DECL_EXPORT
QQmlJS::Import *ritual_ZN6QQmlJS6ImportC1ERKS0_(
    const QQmlJS::Import *other) {
  return new QQmlJS::Import(*other);
}

//  reads the data member QString QQmlJS::Import::m_prefix
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS6Import8m_prefix(QQmlJS::Import *self) {
  return new QString(self->m_prefix);
}

//  writes the data member QString QQmlJS::Import::m_prefix
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Import8m_prefix(
    QQmlJS::Import *self,
    const QString *value) {
  self->m_prefix = *value;
}

//  reads the data member QString QQmlJS::Import::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS6Import6m_name(QQmlJS::Import *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQmlJS::Import::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Import6m_name(
    QQmlJS::Import *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QTypeRevision QQmlJS::Import::m_version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_6QQmlJS6Import9m_version(QQmlJS::Import *self) {
  return &self->m_version;
}

//  writes the data member QTypeRevision QQmlJS::Import::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Import9m_version(
    QQmlJS::Import *self,
    const QTypeRevision *value) {
  self->m_version = *value;
}

//  reads the data member bool QQmlJS::Import::m_isFile
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS6Import8m_isFile(QQmlJS::Import *self) {
  return self->m_isFile;
}

//  writes the data member bool QQmlJS::Import::m_isFile
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Import8m_isFile(QQmlJS::Import *self, bool value) {
  self->m_isFile = value;
}

//  reads the data member bool QQmlJS::Import::m_isDependency
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS6Import14m_isDependency(QQmlJS::Import *self) {
  return self->m_isDependency;
}

//  writes the data member bool QQmlJS::Import::m_isDependency
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS6Import14m_isDependency(
    QQmlJS::Import *self,
    bool value) {
  self->m_isDependency = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::Import, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_Import() {
  return new QMetaType(QMetaType::fromType<QQmlJS::Import>());
}
