//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_win_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystemwatcher_win_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfileinfo.h>

//  PathInfo &QWindowsFileSystemWatcherEngine::PathInfo::operator=(const
//      QFileInfo &fileInfo)
extern "C" Q_DECL_EXPORT
QWindowsFileSystemWatcherEngine::PathInfo *ritual_ZN31QWindowsFileSystemWatcherEngine8PathInfoaSERK9QFileInfo(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    const QFileInfo *fileInfo) {
  return &(self->operator=(*fileInfo));
}

//  bool QWindowsFileSystemWatcherEngine::PathInfo::operator!=(const
//      QFileInfo &fileInfo) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QWindowsFileSystemWatcherEngine8PathInfoneERK9QFileInfo(
    const QWindowsFileSystemWatcherEngine::PathInfo *self,
    const QFileInfo *fileInfo) {
  return self->operator!=(*fileInfo);
}

//  QWindowsFileSystemWatcherEngine::PathInfo::~PathInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QWindowsFileSystemWatcherEngine8PathInfoD1Ev(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>

//  QWindowsFileSystemWatcherEngine::PathInfo::PathInfo()
extern "C" Q_DECL_EXPORT
QWindowsFileSystemWatcherEngine::PathInfo *ritual_ZN31QWindowsFileSystemWatcherEngine8PathInfoC1Ev() {
  return new QWindowsFileSystemWatcherEngine::PathInfo();
}

//  QWindowsFileSystemWatcherEngine::PathInfo::PathInfo(const
//      QWindowsFileSystemWatcherEngine::PathInfo &other)
extern "C" Q_DECL_EXPORT
QWindowsFileSystemWatcherEngine::PathInfo *ritual_ZN31QWindowsFileSystemWatcherEngine8PathInfoC1ERKS0_(
    const QWindowsFileSystemWatcherEngine::PathInfo *other) {
  return new QWindowsFileSystemWatcherEngine::PathInfo(*other);
}

//  reads the data member QString
//      QWindowsFileSystemWatcherEngine::PathInfo::absolutePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo12absolutePath(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  return new QString(self->absolutePath);
}

//  writes the data member QString
//      QWindowsFileSystemWatcherEngine::PathInfo::absolutePath
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo12absolutePath(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    const QString *value) {
  self->absolutePath = *value;
}

//  reads the data member QString
//      QWindowsFileSystemWatcherEngine::PathInfo::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo4path(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  return new QString(self->path);
}

//  writes the data member QString
//      QWindowsFileSystemWatcherEngine::PathInfo::path
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo4path(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member bool
//      QWindowsFileSystemWatcherEngine::PathInfo::isDir
extern "C" Q_DECL_EXPORT
bool ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo5isDir(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  return self->isDir;
}

//  writes the data member bool
//      QWindowsFileSystemWatcherEngine::PathInfo::isDir
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo5isDir(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    bool value) {
  self->isDir = value;
}

//  reads the data member uint
//      QWindowsFileSystemWatcherEngine::PathInfo::ownerId
extern "C" Q_DECL_EXPORT
uint ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo7ownerId(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  return self->ownerId;
}

//  writes the data member uint
//      QWindowsFileSystemWatcherEngine::PathInfo::ownerId
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo7ownerId(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    uint value) {
  self->ownerId = value;
}

//  reads the data member uint
//      QWindowsFileSystemWatcherEngine::PathInfo::groupId
extern "C" Q_DECL_EXPORT
uint ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo7groupId(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  return self->groupId;
}

//  writes the data member uint
//      QWindowsFileSystemWatcherEngine::PathInfo::groupId
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo7groupId(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    uint value) {
  self->groupId = value;
}

//  reads the data member QFile::Permissions
//      QWindowsFileSystemWatcherEngine::PathInfo::permissions
extern "C" Q_DECL_EXPORT
int ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo11permissions(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  return static_cast<int>(self->permissions.toInt());
}

//  writes the data member QFile::Permissions
//      QWindowsFileSystemWatcherEngine::PathInfo::permissions
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo11permissions(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    int value) {
  self->permissions = QFlags<QFileDevice::Permission>::fromInt(value);
}

//  reads the data member QDateTime
//      QWindowsFileSystemWatcherEngine::PathInfo::lastModified
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_31QWindowsFileSystemWatcherEngine8PathInfo12lastModified(
    QWindowsFileSystemWatcherEngine::PathInfo *self) {
  return &self->lastModified;
}

//  writes the data member QDateTime
//      QWindowsFileSystemWatcherEngine::PathInfo::lastModified
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine8PathInfo12lastModified(
    QWindowsFileSystemWatcherEngine::PathInfo *self,
    const QDateTime *value) {
  self->lastModified = *value;
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  the QMetaType of QWindowsFileSystemWatcherEngine::PathInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowsFileSystemWatcherEngine_PathInfo() {
  return new QMetaType(QMetaType::fromType<QWindowsFileSystemWatcherEngine::PathInfo>());
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
