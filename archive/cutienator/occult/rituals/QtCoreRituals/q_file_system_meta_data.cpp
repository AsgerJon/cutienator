//  Edited by hand on 2026-11-25: 'fillFromDirEnt' takes Qt's 'QT_DIRENT',
//  which on Linux is 'struct dirent64', not 'struct dirent': its ritual
//  takes a 'const QT_DIRENT *', and is named by 'dirent64' as Qt's Linux
//  library names it. Edited by hand again on 2026-11-26: the lines pulling
//  in Unix's headers 'qcore_unix_p.h', 'grp.h', 'pwd.h' and 'unistd.h' stand
//  under 'defined(Q_OS_UNIX)', for Windows has none of them, and the lines
//  pulling in the Objective-C headers 'UTType.h', 'UTCoreTypes.h' and
//  'Foundation.h' under '__OBJC__', as 'Foundation.h' does in Qt's
//  'qcore_mac_p.h', for Qt compiles qfilesystemengine_unix.cpp, where they
//  come from, as Objective-C++ on Apple and a ritual file is C++. Written by
//  dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemmetadata_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-27: code taken from Qt's qfilesystemengine_unix.cpp
//  stands under defined(Q_OS_UNIX), as Qt builds that file, not
//  defined(Q_OS_LINUX); its rituals stand under defined(Q_OS_UNIX), as the
//  code taken from Qt for Unix they call does, not defined(Q_OS_LINUX).
//  Edited by hand on 2026-11-30: for Windows, Qt's accessTime, birthTime,
//  metadataChangeTime and modificationTime and their helper
//  fileTimeToQDateTime are taken from qfilesystemengine_win.cpp, as Qt's
//  library there exports none of them. Edited by hand on 2026-12-05: the
//  ritual of 'fillFromDirEnt(const struct dirent &)' added on 2026-12-02
//  takes a 'const QT_DIRENT *' under defined(Q_OS_UNIX), for on Linux Qt's
//  function takes 'struct dirent64' and 'struct dirent' was refused there.
//  Kept as it is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystemmetadata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdatetime.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "qplatformdefs.h"
#include <QtCore/private/qfilesystemengine_p.h>
#include <QtCore/qfile.h>
#include <QtCore/qstorageinfo.h>
#include <QtCore/qurl.h>
#include <QtCore/qoperatingsystemversion.h>
#if defined(Q_OS_UNIX)
#include <QtCore/private/qcore_unix_p.h>
#endif  // defined(Q_OS_UNIX)
#include <QtCore/private/qfiledevice_p.h>
#include <QtCore/private/qfunctions_p.h>
#include <QtCore/qvarlengtharray.h>
#ifndef QT_BOOTSTRAPPED
# include <QtCore/qstandardpaths.h>
# include <QtCore/private/qtemporaryfile_p.h>
#endif
#if defined(Q_OS_UNIX)
#include <grp.h>
#include <pwd.h>
#endif  // defined(Q_OS_UNIX)
#include <stdlib.h> // for realpath()
#if defined(Q_OS_UNIX)
#include <unistd.h>
#endif  // defined(Q_OS_UNIX)
#include <stdio.h>
#include <errno.h>
#include <chrono>
#if __has_include(<paths.h>)
# include <paths.h>
#endif
#if __has_include(<sys/disk.h>)
# include <sys/disk.h>
#endif
#if defined(Q_OS_DARWIN)
# include <QtCore/private/qcore_mac_p.h>
# include <CoreFoundation/CFBundle.h>
# ifdef __OBJC__
#  include <UniformTypeIdentifiers/UTType.h>
#  include <UniformTypeIdentifiers/UTCoreTypes.h>
#  include <Foundation/Foundation.h>
# endif  // __OBJC__
# include <copyfile.h>
#endif
#ifdef Q_OS_MACOS
#include <CoreServices/CoreServices.h>
#endif
#if defined(QT_PLATFORM_UIKIT)
#include <MobileCoreServices/MobileCoreServices.h>
#endif
#if defined(Q_OS_LINUX)
#  include <sys/ioctl.h>
#  include <sys/sendfile.h>
#  include <linux/fs.h>
#endif
#if defined(Q_OS_VXWORKS)
# include <sys/statfs.h>
# if __has_include(<dosFsLib.h>)
#  include <dosFsLib.h>
# endif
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

//  from src/corelib/io/qfilesystemengine_unix.cpp, line 517, as _ZN19QFileSystemMetaData14fillFromDirEntERK6dirent
#if defined(Q_OS_UNIX)
inline void QFileSystemMetaData::fillFromDirEnt(const QT_DIRENT &entry)
{
#if defined(_DEXTRA_FIRST)
    knownFlagsMask = {};
    entryFlags = {};
    for (dirent_extra *extra = _DEXTRA_FIRST(&entry); _DEXTRA_VALID(extra, &entry);
         extra = _DEXTRA_NEXT(extra)) {
        if (extra->d_type == _DTYPE_STAT || extra->d_type == _DTYPE_LSTAT) {

            const struct dirent_extra_stat * const extra_stat =
                    reinterpret_cast<struct dirent_extra_stat *>(extra);

            // Remember whether this was a link or not, this saves an lstat() call later.
            if (extra->d_type == _DTYPE_LSTAT) {
                knownFlagsMask |= QFileSystemMetaData::LinkType;
                if (S_ISLNK(extra_stat->d_stat.st_mode))
                    entryFlags |= QFileSystemMetaData::LinkType;
            }

            // For symlinks, the extra type _DTYPE_LSTAT doesn't work for filling out the meta data,
            // as we need the stat() information there, not the lstat() information.
            // In this case, don't use the extra information.
            // Unfortunately, readdir() never seems to return extra info of type _DTYPE_STAT, so for
            // symlinks, we always incur the cost of an extra stat() call later.
            if (S_ISLNK(extra_stat->d_stat.st_mode) && extra->d_type == _DTYPE_LSTAT)
                continue;

#if defined(QT_USE_XOPEN_LFS_EXTENSIONS) && defined(QT_LARGEFILE_SUPPORT)
            // Even with large file support, d_stat is always of type struct stat, not struct stat64,
            // so it needs to be converted
            struct stat64 statBuf;
            fillStat64fromStat32(&statBuf, extra_stat->d_stat);
            fillFromStatBuf(statBuf);
#else
            fillFromStatBuf(extra_stat->d_stat);
#endif
            knownFlagsMask |= QFileSystemMetaData::PosixStatFlags;
            if (!S_ISLNK(extra_stat->d_stat.st_mode)) {
                knownFlagsMask |= QFileSystemMetaData::ExistsAttribute;
                entryFlags |= QFileSystemMetaData::ExistsAttribute;
            }
        }
    }
#elif defined(_DIRENT_HAVE_D_TYPE) || defined(Q_OS_BSD4)
    // BSD4 includes OS X and iOS

    // ### This will clear all entry flags and knownFlagsMask
    switch (entry.d_type)
    {
    case DT_DIR:
        knownFlagsMask = QFileSystemMetaData::LinkType
            | QFileSystemMetaData::FileType
            | QFileSystemMetaData::DirectoryType
            | QFileSystemMetaData::SequentialType
            | QFileSystemMetaData::ExistsAttribute;

        entryFlags = QFileSystemMetaData::DirectoryType
            | QFileSystemMetaData::ExistsAttribute;

        break;

    case DT_BLK:
        knownFlagsMask = QFileSystemMetaData::LinkType
            | QFileSystemMetaData::FileType
            | QFileSystemMetaData::DirectoryType
            | QFileSystemMetaData::BundleType
            | QFileSystemMetaData::AliasType
            | QFileSystemMetaData::SequentialType
            | QFileSystemMetaData::ExistsAttribute;

        entryFlags = QFileSystemMetaData::ExistsAttribute;

        break;

    case DT_CHR:
    case DT_FIFO:
    case DT_SOCK:
        // ### System attribute
        knownFlagsMask = QFileSystemMetaData::LinkType
            | QFileSystemMetaData::FileType
            | QFileSystemMetaData::DirectoryType
            | QFileSystemMetaData::BundleType
            | QFileSystemMetaData::AliasType
            | QFileSystemMetaData::SequentialType
            | QFileSystemMetaData::ExistsAttribute;

        entryFlags = QFileSystemMetaData::SequentialType
            | QFileSystemMetaData::ExistsAttribute;

        break;

    case DT_LNK:
        knownFlagsMask = QFileSystemMetaData::LinkType;
        entryFlags = QFileSystemMetaData::LinkType;
        break;

    case DT_REG:
        knownFlagsMask = QFileSystemMetaData::LinkType
            | QFileSystemMetaData::FileType
            | QFileSystemMetaData::DirectoryType
            | QFileSystemMetaData::BundleType
            | QFileSystemMetaData::SequentialType
            | QFileSystemMetaData::ExistsAttribute;

        entryFlags = QFileSystemMetaData::FileType
            | QFileSystemMetaData::ExistsAttribute;

        break;

    case DT_UNKNOWN:
    default:
        clear();
    }
#else
    Q_UNUSED(entry);
#endif
}
#endif  // defined(Q_OS_UNIX)
#if defined(Q_OS_WIN)
//  from src/corelib/io/qfilesystemengine_win.cpp, line 1893, taken by hand
static inline QDateTime fileTimeToQDateTime(const FILETIME *time)
{
    if (time->dwHighDateTime == 0 && time->dwLowDateTime == 0)
        return QDateTime();

    SYSTEMTIME sTime;
    FileTimeToSystemTime(time, &sTime);
    return QDateTime(QDate(sTime.wYear, sTime.wMonth, sTime.wDay),
                     QTime(sTime.wHour, sTime.wMinute, sTime.wSecond, sTime.wMilliseconds),
                     QTimeZone::UTC);
}

//  from src/corelib/io/qfilesystemengine_win.cpp, line 1905, taken by hand
inline QDateTime QFileSystemMetaData::birthTime() const
{
    return fileTimeToQDateTime(&birthTime_);
}
//  from src/corelib/io/qfilesystemengine_win.cpp, line 1909, taken by hand
inline QDateTime QFileSystemMetaData::metadataChangeTime() const
{
    return fileTimeToQDateTime(&changeTime_);
}
//  from src/corelib/io/qfilesystemengine_win.cpp, line 1913, taken by hand
inline QDateTime QFileSystemMetaData::modificationTime() const
{
    return fileTimeToQDateTime(&lastWriteTime_);
}
//  from src/corelib/io/qfilesystemengine_win.cpp, line 1917, taken by hand
inline QDateTime QFileSystemMetaData::accessTime() const
{
    return fileTimeToQDateTime(&lastAccessTime_);
}
#endif  // defined(Q_OS_WIN)

//  from src/corelib/io/qfilesystemengine_unix.cpp, line 299, as local:qfilesystemengine_unix.cpp:flagsFromStMode
#if defined(Q_OS_LINUX)
static QFileSystemMetaData::MetaDataFlags
flagsFromStMode(mode_t mode, [[maybe_unused]] quint64 attributes)
{
    // inode exists
    QFileSystemMetaData::MetaDataFlags entryFlags = QFileSystemMetaData::ExistsAttribute;

    if (mode & S_IRUSR)
        entryFlags |= QFileSystemMetaData::OwnerReadPermission;
    if (mode & S_IWUSR)
        entryFlags |= QFileSystemMetaData::OwnerWritePermission;
    if (mode & S_IXUSR)
        entryFlags |= QFileSystemMetaData::OwnerExecutePermission;

    if (mode & S_IRGRP)
        entryFlags |= QFileSystemMetaData::GroupReadPermission;
    if (mode & S_IWGRP)
        entryFlags |= QFileSystemMetaData::GroupWritePermission;
    if (mode & S_IXGRP)
        entryFlags |= QFileSystemMetaData::GroupExecutePermission;

    if (mode & S_IROTH)
        entryFlags |= QFileSystemMetaData::OtherReadPermission;
    if (mode & S_IWOTH)
        entryFlags |= QFileSystemMetaData::OtherWritePermission;
    if (mode & S_IXOTH)
        entryFlags |= QFileSystemMetaData::OtherExecutePermission;

    // Type
    Q_ASSERT(!S_ISLNK(mode));   // can only happen with lstat()
    if ((mode & S_IFMT) == S_IFREG)
        entryFlags |= QFileSystemMetaData::FileType;
    else if ((mode & S_IFMT) == S_IFDIR)
        entryFlags |= QFileSystemMetaData::DirectoryType;
    else if ((mode & S_IFMT) != S_IFBLK)    // char devices, sockets, FIFOs
        entryFlags |= QFileSystemMetaData::SequentialType;

    // OS-specific flags
    // Potential flags for the future:
    // UF_APPEND and STATX_ATTR_APPEND
    // UF_COMPRESSED and STATX_ATTR_COMPRESSED
    // UF_IMMUTABLE and STATX_ATTR_IMMUTABLE
    // UF_NODUMP and STATX_ATTR_NODUMP

#if defined(Q_OS_VXWORKS) && __has_include(<dosFsLib.h>)
    if (attributes & DOS_ATTR_RDONLY) {
        // on a DOS FS, stat() always returns 0777 bits set in st_mode
        // when DOS FS is read only the write permissions are removed
        entryFlags &= ~QFileSystemMetaData::OwnerWritePermission;
        entryFlags &= ~QFileSystemMetaData::GroupWritePermission;
        entryFlags &= ~QFileSystemMetaData::OtherWritePermission;
    }
#endif
    return entryFlags;
}
#endif  // defined(Q_OS_LINUX)
//  -----------------------------------------------------------------------

//  QFileSystemMetaData::QFileSystemMetaData()
extern "C" Q_DECL_EXPORT
QFileSystemMetaData *ritual_ZN19QFileSystemMetaDataC1Ev() {
  return new QFileSystemMetaData();
}

//  bool QFileSystemMetaData::hasFlags(MetaDataFlags flags) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData8hasFlagsE6QFlagsINS_12MetaDataFlagEE(
    const QFileSystemMetaData *self,
    int flags) {
  return self->hasFlags(
      QFlags<QFileSystemMetaData::MetaDataFlag>::fromInt(flags));
}

//  MetaDataFlags QFileSystemMetaData::missingFlags(MetaDataFlags flags)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QFileSystemMetaData12missingFlagsE6QFlagsINS_12MetaDataFlagEE(
    QFileSystemMetaData *self,
    int flags) {
  return static_cast<int>(
      self->missingFlags(
          QFlags<QFileSystemMetaData::MetaDataFlag>::fromInt(flags)).toInt());
}

//  void QFileSystemMetaData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemMetaData5clearEv(QFileSystemMetaData *self) {
  self->clear();
}

//  void QFileSystemMetaData::clearFlags(MetaDataFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemMetaData10clearFlagsE6QFlagsINS_12MetaDataFlagEE(
    QFileSystemMetaData *self,
    int flags) {
  self->clearFlags(
      QFlags<QFileSystemMetaData::MetaDataFlag>::fromInt(flags));
}

//  bool QFileSystemMetaData::exists() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData6existsEv(
    const QFileSystemMetaData *self) {
  return self->exists();
}

//  bool QFileSystemMetaData::isLink() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData6isLinkEv(
    const QFileSystemMetaData *self) {
  return self->isLink();
}

//  bool QFileSystemMetaData::isFile() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData6isFileEv(
    const QFileSystemMetaData *self) {
  return self->isFile();
}

//  bool QFileSystemMetaData::isDirectory() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData11isDirectoryEv(
    const QFileSystemMetaData *self) {
  return self->isDirectory();
}

//  bool QFileSystemMetaData::isBundle() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData8isBundleEv(
    const QFileSystemMetaData *self) {
  return self->isBundle();
}

//  bool QFileSystemMetaData::isAlias() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData7isAliasEv(
    const QFileSystemMetaData *self) {
  return self->isAlias();
}

//  bool QFileSystemMetaData::isLegacyLink() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData12isLegacyLinkEv(
    const QFileSystemMetaData *self) {
  return self->isLegacyLink();
}

//  bool QFileSystemMetaData::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData12isSequentialEv(
    const QFileSystemMetaData *self) {
  return self->isSequential();
}

//  bool QFileSystemMetaData::isHidden() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData8isHiddenEv(
    const QFileSystemMetaData *self) {
  return self->isHidden();
}

//  bool QFileSystemMetaData::wasDeleted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData10wasDeletedEv(
    const QFileSystemMetaData *self) {
  return self->wasDeleted();
}

#if !(defined(Q_OS_WIN))
//  bool QFileSystemMetaData::isLnkFile() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData9isLnkFileEv(
    const QFileSystemMetaData *self) {
  return self->isLnkFile();
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  bool QFileSystemMetaData::isJunction() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData10isJunctionEv(
    const QFileSystemMetaData *self) {
  return self->isJunction();
}
#endif  // !(defined(Q_OS_WIN))

//  qint64 QFileSystemMetaData::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK19QFileSystemMetaData4sizeEv(
    const QFileSystemMetaData *self) {
  return self->size();
}

//  void QFileSystemMetaData::setPermissions(QFile::Permissions permissions)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemMetaData14setPermissionsE6QFlagsIN11QFileDevice10PermissionEE(
    QFileSystemMetaData *self,
    int permissions) {
  self->setPermissions(
      QFlags<QFileDevice::Permission>::fromInt(permissions));
}

//  QDateTime QFileSystemMetaData::accessTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK19QFileSystemMetaData10accessTimeEv(
    const QFileSystemMetaData *self) {
  return new QDateTime(self->accessTime());
}

//  QDateTime QFileSystemMetaData::birthTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK19QFileSystemMetaData9birthTimeEv(
    const QFileSystemMetaData *self) {
  return new QDateTime(self->birthTime());
}

//  QDateTime QFileSystemMetaData::metadataChangeTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK19QFileSystemMetaData18metadataChangeTimeEv(
    const QFileSystemMetaData *self) {
  return new QDateTime(self->metadataChangeTime());
}

//  QDateTime QFileSystemMetaData::modificationTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK19QFileSystemMetaData16modificationTimeEv(
    const QFileSystemMetaData *self) {
  return new QDateTime(self->modificationTime());
}

//  uint QFileSystemMetaData::userId() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK19QFileSystemMetaData6userIdEv(
    const QFileSystemMetaData *self) {
  return self->userId();
}

//  uint QFileSystemMetaData::groupId() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK19QFileSystemMetaData7groupIdEv(
    const QFileSystemMetaData *self) {
  return self->groupId();
}

//  uint QFileSystemMetaData::ownerId(QAbstractFileEngine::FileOwner owner)
//      const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK19QFileSystemMetaData7ownerIdEN19QAbstractFileEngine9FileOwnerE(
    const QFileSystemMetaData *self,
    QAbstractFileEngine::FileOwner owner) {
  return self->ownerId(owner);
}

//  bool QFileSystemMetaData::isReadable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData10isReadableEv(
    const QFileSystemMetaData *self) {
  return self->isReadable();
}

//  bool QFileSystemMetaData::isWritable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData10isWritableEv(
    const QFileSystemMetaData *self) {
  return self->isWritable();
}

//  bool QFileSystemMetaData::isExecutable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QFileSystemMetaData12isExecutableEv(
    const QFileSystemMetaData *self) {
  return self->isExecutable();
}

#if defined(Q_OS_UNIX)
#if defined(Q_OS_UNIX)
//  void QFileSystemMetaData::fillFromDirEnt(const QT_DIRENT &statBuffer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemMetaData14fillFromDirEntERK8dirent64(
    QFileSystemMetaData *self,
    const QT_DIRENT *statBuffer) {
  self->fillFromDirEnt(*statBuffer);
}
#endif  // defined(Q_OS_UNIX)
#endif  // defined(Q_OS_UNIX)

//  QFileSystemMetaData::~QFileSystemMetaData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemMetaDataD1Ev(QFileSystemMetaData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/QFile>
#include <QtCore/QDateTime>

//  QFileSystemMetaData::QFileSystemMetaData(const QFileSystemMetaData
//      &other)
extern "C" Q_DECL_EXPORT
QFileSystemMetaData *ritual_ZN19QFileSystemMetaDataC1ERKS_(
    const QFileSystemMetaData *other) {
  return new QFileSystemMetaData(*other);
}

//  reads the data member MetaDataFlags QFileSystemMetaData::knownFlagsMask
extern "C" Q_DECL_EXPORT
int ritual_get_19QFileSystemMetaData14knownFlagsMask(
    QFileSystemMetaData *self) {
  return static_cast<int>(self->knownFlagsMask.toInt());
}

//  writes the data member MetaDataFlags QFileSystemMetaData::knownFlagsMask
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData14knownFlagsMask(
    QFileSystemMetaData *self,
    int value) {
  self->knownFlagsMask = QFlags<QFileSystemMetaData::MetaDataFlag>::fromInt(value);
}

//  reads the data member MetaDataFlags QFileSystemMetaData::entryFlags
extern "C" Q_DECL_EXPORT
int ritual_get_19QFileSystemMetaData10entryFlags(QFileSystemMetaData *self) {
  return static_cast<int>(self->entryFlags.toInt());
}

//  writes the data member MetaDataFlags QFileSystemMetaData::entryFlags
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData10entryFlags(
    QFileSystemMetaData *self,
    int value) {
  self->entryFlags = QFlags<QFileSystemMetaData::MetaDataFlag>::fromInt(value);
}

//  reads the data member qint64 QFileSystemMetaData::size_
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QFileSystemMetaData5size_(QFileSystemMetaData *self) {
  return self->size_;
}

//  writes the data member qint64 QFileSystemMetaData::size_
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData5size_(
    QFileSystemMetaData *self,
    qint64 value) {
  self->size_ = value;
}

#if !(defined(Q_OS_WIN))
//  reads the data member qint64 QFileSystemMetaData::accessTime_
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QFileSystemMetaData11accessTime_(
    QFileSystemMetaData *self) {
  return self->accessTime_;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member qint64 QFileSystemMetaData::accessTime_
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData11accessTime_(
    QFileSystemMetaData *self,
    qint64 value) {
  self->accessTime_ = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member qint64 QFileSystemMetaData::birthTime_
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QFileSystemMetaData10birthTime_(
    QFileSystemMetaData *self) {
  return self->birthTime_;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member qint64 QFileSystemMetaData::birthTime_
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData10birthTime_(
    QFileSystemMetaData *self,
    qint64 value) {
  self->birthTime_ = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member qint64 QFileSystemMetaData::metadataChangeTime_
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QFileSystemMetaData19metadataChangeTime_(
    QFileSystemMetaData *self) {
  return self->metadataChangeTime_;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member qint64 QFileSystemMetaData::metadataChangeTime_
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData19metadataChangeTime_(
    QFileSystemMetaData *self,
    qint64 value) {
  self->metadataChangeTime_ = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member qint64 QFileSystemMetaData::modificationTime_
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QFileSystemMetaData17modificationTime_(
    QFileSystemMetaData *self) {
  return self->modificationTime_;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member qint64 QFileSystemMetaData::modificationTime_
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData17modificationTime_(
    QFileSystemMetaData *self,
    qint64 value) {
  self->modificationTime_ = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member uint QFileSystemMetaData::userId_
extern "C" Q_DECL_EXPORT
uint ritual_get_19QFileSystemMetaData7userId_(QFileSystemMetaData *self) {
  return self->userId_;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member uint QFileSystemMetaData::userId_
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData7userId_(
    QFileSystemMetaData *self,
    uint value) {
  self->userId_ = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member uint QFileSystemMetaData::groupId_
extern "C" Q_DECL_EXPORT
uint ritual_get_19QFileSystemMetaData8groupId_(QFileSystemMetaData *self) {
  return self->groupId_;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member uint QFileSystemMetaData::groupId_
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemMetaData8groupId_(
    QFileSystemMetaData *self,
    uint value) {
  self->groupId_ = value;
}
#endif  // !(defined(Q_OS_WIN))

//  a QFile::Permissions a ritual of QFileSystemMetaData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QFileSystemMetaData__QFile_Permissions(
    QFile::Permissions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QFile::Permissions QFileSystemMetaData::permissions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QFileSystemMetaData11permissionsEv(
    const QFileSystemMetaData *self) {
  return static_cast<int>(self->permissions().toInt());
}

//  QDateTime QFileSystemMetaData::fileTime(QFile::FileTime time) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK19QFileSystemMetaData8fileTimeEN11QFileDevice8FileTimeE(
    const QFileSystemMetaData *self,
    QFile::FileTime time) {
  return new QDateTime(self->fileTime(time));
}

#if defined(Q_OS_UNIX)
//  void QFileSystemMetaData::fillFromDirEnt(const struct dirent &statBuffer)
//  Edited by hand on 2026-12-05: takes Qt's 'QT_DIRENT', 'struct dirent'
//  on macOS (the name this ritual has there) and 'struct dirent64' on
//  Linux, and stands under defined(Q_OS_UNIX) as Qt's function does.
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemMetaData14fillFromDirEntERK6dirent(
    QFileSystemMetaData *self,
    const QT_DIRENT *statBuffer) {
  self->fillFromDirEnt(*statBuffer);
}
#endif  // defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFileSystemMetaData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileSystemMetaData() {
  return new QMetaType(QMetaType::fromType<QFileSystemMetaData>());
}
