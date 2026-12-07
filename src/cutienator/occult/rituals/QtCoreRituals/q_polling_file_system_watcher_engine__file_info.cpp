//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_polling_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(filesystemwatcher)
#if QT_CONFIG(filesystemwatcher)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystemwatcher_polling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfileinfo.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qlist.h>

//  QStringList QPollingFileSystemWatcherEngine::FileInfo::dirEntryList(const
//      QFileInfo &fileInfo)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN31QPollingFileSystemWatcherEngine8FileInfo12dirEntryListERK9QFileInfo(
    const QFileInfo *fileInfo) {
  return new QList<QString>(
      QPollingFileSystemWatcherEngine::FileInfo::dirEntryList(
          *fileInfo));
}

//  QPollingFileSystemWatcherEngine::FileInfo::FileInfo(const QFileInfo
//      &fileInfo)
extern "C" Q_DECL_EXPORT
QPollingFileSystemWatcherEngine::FileInfo *ritual_ZN31QPollingFileSystemWatcherEngine8FileInfoC1ERK9QFileInfo(
    const QFileInfo *fileInfo) {
  return new QPollingFileSystemWatcherEngine::FileInfo(*fileInfo);
}

//  FileInfo &QPollingFileSystemWatcherEngine::FileInfo::operator=(const
//      QFileInfo &fileInfo)
extern "C" Q_DECL_EXPORT
QPollingFileSystemWatcherEngine::FileInfo *ritual_ZN31QPollingFileSystemWatcherEngine8FileInfoaSERK9QFileInfo(
    QPollingFileSystemWatcherEngine::FileInfo *self,
    const QFileInfo *fileInfo) {
  return &(self->operator=(*fileInfo));
}

//  bool QPollingFileSystemWatcherEngine::FileInfo::operator!=(const
//      QFileInfo &fileInfo) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QPollingFileSystemWatcherEngine8FileInfoneERK9QFileInfo(
    const QPollingFileSystemWatcherEngine::FileInfo *self,
    const QFileInfo *fileInfo) {
  return self->operator!=(*fileInfo);
}

//  reads the data member uint
//      QPollingFileSystemWatcherEngine::FileInfo::ownerId
extern "C" Q_DECL_EXPORT
uint ritual_get_31QPollingFileSystemWatcherEngine8FileInfo7ownerId(
    QPollingFileSystemWatcherEngine::FileInfo *self) {
  return self->ownerId;
}

//  writes the data member uint
//      QPollingFileSystemWatcherEngine::FileInfo::ownerId
extern "C" Q_DECL_EXPORT
void ritual_set_31QPollingFileSystemWatcherEngine8FileInfo7ownerId(
    QPollingFileSystemWatcherEngine::FileInfo *self,
    uint value) {
  self->ownerId = value;
}

//  reads the data member uint
//      QPollingFileSystemWatcherEngine::FileInfo::groupId
extern "C" Q_DECL_EXPORT
uint ritual_get_31QPollingFileSystemWatcherEngine8FileInfo7groupId(
    QPollingFileSystemWatcherEngine::FileInfo *self) {
  return self->groupId;
}

//  writes the data member uint
//      QPollingFileSystemWatcherEngine::FileInfo::groupId
extern "C" Q_DECL_EXPORT
void ritual_set_31QPollingFileSystemWatcherEngine8FileInfo7groupId(
    QPollingFileSystemWatcherEngine::FileInfo *self,
    uint value) {
  self->groupId = value;
}

//  reads the data member QFile::Permissions
//      QPollingFileSystemWatcherEngine::FileInfo::permissions
extern "C" Q_DECL_EXPORT
int ritual_get_31QPollingFileSystemWatcherEngine8FileInfo11permissions(
    QPollingFileSystemWatcherEngine::FileInfo *self) {
  return static_cast<int>(self->permissions.toInt());
}

//  writes the data member QFile::Permissions
//      QPollingFileSystemWatcherEngine::FileInfo::permissions
extern "C" Q_DECL_EXPORT
void ritual_set_31QPollingFileSystemWatcherEngine8FileInfo11permissions(
    QPollingFileSystemWatcherEngine::FileInfo *self,
    int value) {
  self->permissions = QFlags<QFileDevice::Permission>::fromInt(value);
}

//  reads the data member QDateTime
//      QPollingFileSystemWatcherEngine::FileInfo::lastModified
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_31QPollingFileSystemWatcherEngine8FileInfo12lastModified(
    QPollingFileSystemWatcherEngine::FileInfo *self) {
  return &self->lastModified;
}

//  writes the data member QDateTime
//      QPollingFileSystemWatcherEngine::FileInfo::lastModified
extern "C" Q_DECL_EXPORT
void ritual_set_31QPollingFileSystemWatcherEngine8FileInfo12lastModified(
    QPollingFileSystemWatcherEngine::FileInfo *self,
    const QDateTime *value) {
  self->lastModified = *value;
}

//  reads the data member QStringList
//      QPollingFileSystemWatcherEngine::FileInfo::entries
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_31QPollingFileSystemWatcherEngine8FileInfo7entries(
    QPollingFileSystemWatcherEngine::FileInfo *self) {
  return &self->entries;
}

//  writes the data member QStringList
//      QPollingFileSystemWatcherEngine::FileInfo::entries
extern "C" Q_DECL_EXPORT
void ritual_set_31QPollingFileSystemWatcherEngine8FileInfo7entries(
    QPollingFileSystemWatcherEngine::FileInfo *self,
    const QList<QString> *value) {
  self->entries = *value;
}

#endif  // QT_CONFIG(filesystemwatcher)
#endif  // QT_CONFIG(filesystemwatcher)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(filesystemwatcher)
#if QT_CONFIG(filesystemwatcher)

//  QPollingFileSystemWatcherEngine::FileInfo::~FileInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QPollingFileSystemWatcherEngine8FileInfoD1Ev(
    QPollingFileSystemWatcherEngine::FileInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(filesystemwatcher)
#endif  // QT_CONFIG(filesystemwatcher)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filesystemwatcher)
#if QT_CONFIG(filesystemwatcher)

//  the QMetaType of QPollingFileSystemWatcherEngine::FileInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPollingFileSystemWatcherEngine_FileInfo() {
  return new QMetaType(QMetaType::fromType<QPollingFileSystemWatcherEngine::FileInfo>());
}

#endif  // QT_CONFIG(filesystemwatcher)
#endif  // QT_CONFIG(filesystemwatcher)
