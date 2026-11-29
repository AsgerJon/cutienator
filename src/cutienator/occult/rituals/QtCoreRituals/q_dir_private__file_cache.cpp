//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdir_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qdir_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/6.12.0/QtCore/private/qfilesystementry_p.h>
#include <QtCore/6.12.0/QtCore/private/qfilesystemmetadata_p.h>
#include <QtCore/qlist.h>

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
