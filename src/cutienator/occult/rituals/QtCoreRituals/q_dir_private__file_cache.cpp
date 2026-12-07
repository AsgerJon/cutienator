//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdir_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qdir_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/private/qfilesystementry_p.h>
#include <QtCore/private/qfilesystemmetadata_p.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystementry_p.h>
#include <QtCore/qdir.h>
#include <QtCore/private/qdir_p.h>
#include <QtCore/qfile.h>
#include <QtCore/private/qfsfileengine_p.h>
#ifdef Q_OS_WIN
#include <QtCore/qstringbuilder.h>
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

//  from src/corelib/io/qfilesystementry.cpp, line 46, as _ZN16QFileSystemEntryC1Ev
inline QFileSystemEntry::QFileSystemEntry()
    : m_lastSeparator(-1),
    m_firstDotInFileName(-1),
    m_lastDotInFileName(-1)
{
}

//  -----------------------------------------------------------------------

//  QDirPrivate::FileCache::FileCache()
extern "C" Q_DECL_EXPORT
QDirPrivate::FileCache *ritual_ZN11QDirPrivate9FileCacheC1Ev() {
  return new QDirPrivate::FileCache();
}

//  reads the data member QStringList QDirPrivate::FileCache::files
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QDirPrivate9FileCache5files(
    QDirPrivate::FileCache *self) {
  return &self->files;
}

//  writes the data member QStringList QDirPrivate::FileCache::files
extern "C" Q_DECL_EXPORT
void ritual_set_11QDirPrivate9FileCache5files(
    QDirPrivate::FileCache *self,
    const QList<QString> *value) {
  self->files = *value;
}

//  reads the data member QFileInfoList QDirPrivate::FileCache::fileInfos
extern "C" Q_DECL_EXPORT
QList<QFileInfo> *ritual_get_11QDirPrivate9FileCache9fileInfos(
    QDirPrivate::FileCache *self) {
  return &self->fileInfos;
}

//  writes the data member QFileInfoList QDirPrivate::FileCache::fileInfos
extern "C" Q_DECL_EXPORT
void ritual_set_11QDirPrivate9FileCache9fileInfos(
    QDirPrivate::FileCache *self,
    const QList<QFileInfo> *value) {
  self->fileInfos = *value;
}

//  reads the data member QFileSystemEntry
//      QDirPrivate::FileCache::absoluteDirEntry
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_get_11QDirPrivate9FileCache16absoluteDirEntry(
    QDirPrivate::FileCache *self) {
  return &self->absoluteDirEntry;
}

//  writes the data member QFileSystemEntry
//      QDirPrivate::FileCache::absoluteDirEntry
extern "C" Q_DECL_EXPORT
void ritual_set_11QDirPrivate9FileCache16absoluteDirEntry(
    QDirPrivate::FileCache *self,
    const QFileSystemEntry *value) {
  self->absoluteDirEntry = *value;
}

//  reads the data member QFileSystemMetaData
//      QDirPrivate::FileCache::metaData
extern "C" Q_DECL_EXPORT
QFileSystemMetaData *ritual_get_11QDirPrivate9FileCache8metaData(
    QDirPrivate::FileCache *self) {
  return &self->metaData;
}

//  writes the data member QFileSystemMetaData
//      QDirPrivate::FileCache::metaData
extern "C" Q_DECL_EXPORT
void ritual_set_11QDirPrivate9FileCache8metaData(
    QDirPrivate::FileCache *self,
    const QFileSystemMetaData *value) {
  self->metaData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDirPrivate::FileCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDirPrivate_FileCache() {
  return new QMetaType(QMetaType::fromType<QDirPrivate::FileCache>());
}
