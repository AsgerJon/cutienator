//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsettings_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(settings)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsettings.h>
#include <QtCore/private/qsettings_p.h>
#include <QtCore/qcache.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qdir.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qlibraryinfo.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qstandardpaths.h>
#include <QtCore/private/qstringconverter_p.h>
#include <QtCore/qtemporaryfile.h>
#include <QtCore/private/qtools_p.h>
#ifndef QT_BOOTSTRAPPED
#include <QtCore/qsavefile.h>
#include <QtCore/qlockfile.h>
#endif
#ifdef Q_OS_VXWORKS
#  include <ioLib.h>
#endif
#include <algorithm>
#include <stdlib.h>
#ifdef Q_OS_WIN
#  include <QtCore/qt_windows.h>
#  include <shlobj.h>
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

//  from src/corelib/io/qsettings.cpp, line 75, as local:qsettings.cpp:ConfFileHash
typedef QHash<QString, QConfFile *> ConfFileHash;

//  from src/corelib/io/qsettings.cpp, line 76, as local:qsettings.cpp:ConfFileCache
typedef QCache<QString, QConfFile> ConfFileCache;

//  from src/corelib/io/qsettings.cpp, line 112, as _ZNK9QConfFile12mergedKeyMapEv
inline ParsedSettingsMap QConfFile::mergedKeyMap() const
{
    ParsedSettingsMap result = originalKeys;

    for (auto i = removedKeys.begin(); i != removedKeys.end(); ++i)
        result.remove(i.key());
    for (auto i = addedKeys.begin(); i != addedKeys.end(); ++i)
        result.insert(i.key(), i.value());
    return result;
}

//  from src/corelib/io/qsettings.cpp, line 123, as _ZNK9QConfFile10isWritableEv
inline bool QConfFile::isWritable() const
{
    QFileInfo fileInfo(name);

#if QT_CONFIG(temporaryfile)
    if (fileInfo.exists()) {
#endif
        QFile file(name);
        return file.open(QFile::ReadWrite);
#if QT_CONFIG(temporaryfile)
    } else {
        // Create the directories to the file.
        QDir dir(fileInfo.absolutePath());
        if (!dir.exists()) {
            if (!dir.mkpath(dir.absolutePath()))
                return false;
        }

        // we use a temporary file to avoid race conditions
        QTemporaryFile file(name);
        return file.open();
    }
#endif
}
//  -----------------------------------------------------------------------

//  ParsedSettingsMap QConfFile::mergedKeyMap() const
extern "C" Q_DECL_EXPORT
ParsedSettingsMap *ritual_ZNK9QConfFile12mergedKeyMapEv(
    const QConfFile *self) {
  return new ParsedSettingsMap(self->mergedKeyMap());
}

//  bool QConfFile::isWritable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QConfFile10isWritableEv(const QConfFile *self) {
  return self->isWritable();
}

//  QList<QConfFile *>::QList()
extern "C" Q_DECL_EXPORT
QList<QConfFile *> *ritual_list_make_QConfFile_ptr() {
  return new QList<QConfFile *>();
}

//  void QList<QConfFile *>::append(const QConfFile * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QConfFile_ptr(
    QList<QConfFile *> *self,
    QConfFile *element) {
  self->append(element);
}

//  qsizetype QList<QConfFile *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QConfFile_ptr(const QList<QConfFile *> *self) {
  return self->size();
}

//  const QConfFile * &QList<QConfFile *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QConfFile *ritual_list_at_QConfFile_ptr(
    const QList<QConfFile *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QConfFile *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QConfFile_ptr(QList<QConfFile *> *self) {
  delete self;
}

//  a ParsedSettingsMap a ritual of QConfFile gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QConfFile__ParsedSettingsMap(ParsedSettingsMap *self) {
  delete self;
}

#endif  // QT_CONFIG(settings)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(settings)
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qatomic.h>

//  reads the data member QString QConfFile::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QConfFile4name(QConfFile *self) {
  return new QString(self->name);
}

//  writes the data member QString QConfFile::name
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile4name(QConfFile *self, const QString *value) {
  self->name = *value;
}

//  reads the data member QDateTime QConfFile::timeStamp
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_9QConfFile9timeStamp(QConfFile *self) {
  return &self->timeStamp;
}

//  writes the data member QDateTime QConfFile::timeStamp
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile9timeStamp(
    QConfFile *self,
    const QDateTime *value) {
  self->timeStamp = *value;
}

//  reads the data member qint64 QConfFile::size
extern "C" Q_DECL_EXPORT
qint64 ritual_get_9QConfFile4size(QConfFile *self) {
  return self->size;
}

//  writes the data member qint64 QConfFile::size
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile4size(QConfFile *self, qint64 value) {
  self->size = value;
}

//  reads the data member QAtomicInt QConfFile::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_9QConfFile3ref(QConfFile *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QConfFile::ref
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile3ref(QConfFile *self, const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member bool QConfFile::userPerms
extern "C" Q_DECL_EXPORT
bool ritual_get_9QConfFile9userPerms(QConfFile *self) {
  return self->userPerms;
}

//  writes the data member bool QConfFile::userPerms
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile9userPerms(QConfFile *self, bool value) {
  self->userPerms = value;
}

#endif  // QT_CONFIG(settings)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(settings)

//  reads the data member UnparsedSettingsMap QConfFile::unparsedIniSections
extern "C" Q_DECL_EXPORT
QMap<QSettingsKey, QByteArray> *ritual_get_9QConfFile19unparsedIniSections(
    QConfFile *self) {
  return &self->unparsedIniSections;
}

//  writes the data member UnparsedSettingsMap QConfFile::unparsedIniSections
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile19unparsedIniSections(
    QConfFile *self,
    const QMap<QSettingsKey, QByteArray> *value) {
  self->unparsedIniSections = *value;
}

//  reads the data member ParsedSettingsMap QConfFile::originalKeys
extern "C" Q_DECL_EXPORT
QMap<QSettingsKey, QVariant> *ritual_get_9QConfFile12originalKeys(
    QConfFile *self) {
  return &self->originalKeys;
}

//  writes the data member ParsedSettingsMap QConfFile::originalKeys
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile12originalKeys(
    QConfFile *self,
    const QMap<QSettingsKey, QVariant> *value) {
  self->originalKeys = *value;
}

//  reads the data member ParsedSettingsMap QConfFile::addedKeys
extern "C" Q_DECL_EXPORT
QMap<QSettingsKey, QVariant> *ritual_get_9QConfFile9addedKeys(
    QConfFile *self) {
  return &self->addedKeys;
}

//  writes the data member ParsedSettingsMap QConfFile::addedKeys
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile9addedKeys(
    QConfFile *self,
    const QMap<QSettingsKey, QVariant> *value) {
  self->addedKeys = *value;
}

//  reads the data member ParsedSettingsMap QConfFile::removedKeys
extern "C" Q_DECL_EXPORT
QMap<QSettingsKey, QVariant> *ritual_get_9QConfFile11removedKeys(
    QConfFile *self) {
  return &self->removedKeys;
}

//  writes the data member ParsedSettingsMap QConfFile::removedKeys
extern "C" Q_DECL_EXPORT
void ritual_set_9QConfFile11removedKeys(
    QConfFile *self,
    const QMap<QSettingsKey, QVariant> *value) {
  self->removedKeys = *value;
}

#endif  // QT_CONFIG(settings)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(settings)

//  the QMetaType of QList<QConfFile *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QConfFile_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QConfFile *>>());
}

//  the QMetaSequence of QList<QConfFile *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QConfFile_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QConfFile *>>());
}

#endif  // QT_CONFIG(settings)
