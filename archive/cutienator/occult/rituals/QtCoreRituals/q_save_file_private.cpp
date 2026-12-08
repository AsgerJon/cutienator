//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsavefile_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-27: code taken from Qt's source no longer stands under
//  defined(Q_OS_LINUX), which Qt does not write there. Kept as it is when
//  the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(temporaryfile)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qsavefile.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsavefile_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsavefile.h>
#if QT_CONFIG(temporaryfile)
#include "qplatformdefs.h"
#include <QtCore/private/qsavefile_p.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/private/qabstractfileengine_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdebug.h>
#include <QtCore/qtemporaryfile.h>
#include <QtCore/qttranslation.h>
#include <QtCore/private/qiodevice_p.h>
#include <QtCore/private/qtemporaryfile_p.h>
#ifdef Q_OS_UNIX
#include <errno.h>
#endif
#endif
#include "qplatformdefs.h"
#include <QtCore/qfiledevice.h>
#include <QtCore/private/qfiledevice_p.h>
#include <QtCore/private/qfsfileengine_p.h>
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

//  from src/corelib/io/qfiledevice.cpp, line 17, as local:qfiledevice.cpp:QFILE_WRITEBUFFER_SIZE
#define QFILE_WRITEBUFFER_SIZE 16384

//  from src/corelib/io/qfilesystementry.cpp, line 21, as local:qfilesystementry.cpp:Uninitialized
constexpr int Uninitialized = -2;

//  from src/corelib/io/qsavefile.cpp, line 196, as _ZN16QSaveFilePrivate14setPermissionsE6QFlagsIN11QFileDevice10PermissionEE
#if QT_CONFIG(temporaryfile)
inline bool QSaveFilePrivate::setPermissions(QFileDevice::Permissions perms)
{
    finalPermissions = perms;
    return true;
}
#endif  // QT_CONFIG(temporaryfile)

//  from src/corelib/io/qfiledevice.cpp, line 507, as _ZN18QFileDevicePrivate13putCharHelperEc
inline bool QFileDevicePrivate::putCharHelper(char c)
{
#ifdef QT_NO_QOBJECT
    return QIODevicePrivate::putCharHelper(c);
#else

    // Cutoff for code that doesn't only touch the buffer.
    qint64 writeBufferSize = writeBuffer.size();
    if ((openMode & QIODevice::Unbuffered) || writeBufferSize + 1 >= writeBufferChunkSize
#ifdef Q_OS_WIN
        || ((openMode & QIODevice::Text) && c == '\n'
            && writeBufferSize + 2 >= writeBufferChunkSize)
#endif
        ) {
        return QIODevicePrivate::putCharHelper(c);
    }

    if (!(openMode & QIODevice::WriteOnly)) {
        if (openMode == QIODevice::NotOpen)
            qWarning("QIODevice::putChar: Closed device");
        else
            qWarning("QIODevice::putChar: ReadOnly device");
        return false;
    }

    // Make sure the device is positioned correctly.
    const bool sequential = isSequential();
    if (pos != devicePos && !sequential && !q_func()->seek(pos))
        return false;

    lastWasWrite = true;

    int len = 1;
#ifdef Q_OS_WIN
    if ((openMode & QIODevice::Text) && c == '\n') {
        ++len;
        *writeBuffer.reserve(1) = '\r';
    }
#endif

    // Write to buffer.
    *writeBuffer.reserve(1) = c;

    if (!sequential) {
        pos += len;
        devicePos += len;
        if (!buffer.isEmpty())
            buffer.skip(len);
    }

    return true;
#endif
}

//  from src/corelib/io/qfiledevice.cpp, line 20, as _ZN18QFileDevicePrivateC2Ev
inline QFileDevicePrivate::QFileDevicePrivate()
    : cachedSize(0),
      error(QFile::NoError), lastWasWrite(false)
{
    writeBufferChunkSize = QFILE_WRITEBUFFER_SIZE;
}

//  from src/corelib/io/qfiledevice.cpp, line 27, as _ZN18QFileDevicePrivateD2Ev
inline QFileDevicePrivate::~QFileDevicePrivate() = default;

//  from src/corelib/io/qsavefile.cpp, line 189, as _ZNK16QSaveFilePrivate11permissionsEv
#if QT_CONFIG(temporaryfile)
inline QFileDevice::Permissions QSaveFilePrivate::permissions() const
{
    if (finalPermissions)
        return *finalPermissions;
    return QFileDevicePrivate::permissions();
}
#endif  // QT_CONFIG(temporaryfile)

//  from src/corelib/io/qfiledevice.cpp, line 29, as _ZNK18QFileDevicePrivate6engineEv
inline QAbstractFileEngine *QFileDevicePrivate::engine() const
{
    if (!fileEngine)
        fileEngine = std::make_unique<QFSFileEngine>();
    return fileEngine.get();
}

//  from src/corelib/io/qfiledevice.cpp, line 36, as _ZNK18QFileDevicePrivate11permissionsEv
inline QFileDevice::Permissions QFileDevicePrivate::permissions() const
{
    QAbstractFileEngine::FileFlags perms = engine()->fileFlags(QAbstractFileEngine::PermsMask) & QAbstractFileEngine::PermsMask;
    return QFile::Permissions::fromInt(perms.toInt()); //ewww
}

//  from src/corelib/io/qfiledevice.cpp, line 42, as _ZN18QFileDevicePrivate14setPermissionsE6QFlagsIN11QFileDevice10PermissionEE
inline bool QFileDevicePrivate::setPermissions(QFileDevice::Permissions perms)
{
    if (engine()->setPermissions(perms.toInt())) {
        setError(QFileDevice::NoError);
        return true;
    }
    setError(QFile::PermissionsError, fileEngine->errorString());
    return false;
}

//  from src/corelib/io/qfilesystementry.cpp, line 46, as _ZN16QFileSystemEntryC1Ev
inline QFileSystemEntry::QFileSystemEntry()
    : m_lastSeparator(-1),
    m_firstDotInFileName(-1),
    m_lastDotInFileName(-1)
{
}

//  from src/corelib/io/qfiledevice.cpp, line 52, as _ZN18QFileDevicePrivate8setErrorEN11QFileDevice9FileErrorE
inline void QFileDevicePrivate::setError(QFileDevice::FileError err)
{
    error = err;
    errorString.clear();
}

//  from src/corelib/io/qsavefile.cpp, line 34, as _ZN16QSaveFilePrivateD1Ev
#if QT_CONFIG(temporaryfile)
inline QSaveFilePrivate::~QSaveFilePrivate()
{
}
#endif  // QT_CONFIG(temporaryfile)

//  from src/corelib/io/qfiledevice.cpp, line 58, as _ZN18QFileDevicePrivate8setErrorEN11QFileDevice9FileErrorE7QString
inline void QFileDevicePrivate::setError(QFileDevice::FileError err, QString errStr)
{
    error = err;
    errorString = std::move(errStr);
}

//  from src/corelib/io/qsavefile.cpp, line 27, as _ZN16QSaveFilePrivateC1Ev
#if QT_CONFIG(temporaryfile)
inline QSaveFilePrivate::QSaveFilePrivate()
    : writeError(QFileDevice::NoError),
      useTemporaryFile(true),
      directWriteFallback(false)
{
}
#endif  // QT_CONFIG(temporaryfile)
//  -----------------------------------------------------------------------

//  A QSaveFilePrivate that Python can take functions over in. Every QSaveFilePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(temporaryfile)
typedef int (*CuteQSaveFilePrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
typedef bool (*CuteQSaveFilePrivateCall1)(const void *, int, int *);
#endif  // QT_CONFIG(temporaryfile)
typedef void * (*CuteQSaveFilePrivateCall2)(const void *, int *);
typedef bool (*CuteQSaveFilePrivateCall3)(const void *, char, int *);
typedef qint64 (*CuteQSaveFilePrivateCall4)(const void *, char *, qint64, int *);
typedef const QByteArray * (*CuteQSaveFilePrivateCall5)(const void *, qint64, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSaveFilePrivateCall6)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSaveFilePrivate : public QSaveFilePrivate {
public:
  using QSaveFilePrivate::QSaveFilePrivate;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZNK18QFileDevicePrivate11permissionsEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(temporaryfile)
#if QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZN18QFileDevicePrivate14setPermissionsE6QFlagsIN11QFileDevice10PermissionEE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(temporaryfile)
    if (!std::strcmp(key, "_ZNK18QFileDevicePrivate6engineEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QIODevicePrivate13putCharHelperEc")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QIODevicePrivate4peekEPcx")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QIODevicePrivate4peekEx")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(temporaryfile)
  //  QFileDevice::Permissions QSaveFilePrivate::permissions() const
  QFileDevice::Permissions permissions() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSaveFilePrivateCall0 call = reinterpret_cast<CuteQSaveFilePrivateCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return QFlags<QFileDevice::Permission>::fromInt(given);
    }
    return QSaveFilePrivate::permissions();
  }
#endif  // QT_CONFIG(temporaryfile)

#if QT_CONFIG(temporaryfile)
  //  bool QSaveFilePrivate::setPermissions(QFileDevice::Permissions perms)
  bool setPermissions(QFileDevice::Permissions perms) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSaveFilePrivateCall1 call = reinterpret_cast<CuteQSaveFilePrivateCall1>(taken[1]);
      bool given = call(this, static_cast<int>(perms.toInt()), &handled);
      if (handled) return given;
    }
    return QSaveFilePrivate::setPermissions(perms);
  }
#endif  // QT_CONFIG(temporaryfile)

  //  QAbstractFileEngine *QFileDevicePrivate::engine() const
  QAbstractFileEngine *engine() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSaveFilePrivateCall2 call = reinterpret_cast<CuteQSaveFilePrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAbstractFileEngine *>(given);
    }
    return QFileDevicePrivate::engine();
  }

  //  bool QFileDevicePrivate::putCharHelper(char c)
  bool putCharHelper(char c) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSaveFilePrivateCall3 call = reinterpret_cast<CuteQSaveFilePrivateCall3>(taken[3]);
      bool given = call(this, c, &handled);
      if (handled) return given;
    }
    return QFileDevicePrivate::putCharHelper(c);
  }

  //  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
  qint64 peek(char *data, qint64 maxSize) override {
    if (taken[4]) {
      int handled = 0;
      CuteQSaveFilePrivateCall4 call = reinterpret_cast<CuteQSaveFilePrivateCall4>(taken[4]);
      qint64 given = call(this, data, maxSize, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::peek(data, maxSize);
  }

  //  QByteArray QIODevicePrivate::peek(qint64 maxSize)
  QByteArray peek(qint64 maxSize) override {
    if (taken[5]) {
      int handled = 0;
      CuteQSaveFilePrivateCall5 call = reinterpret_cast<CuteQSaveFilePrivateCall5>(taken[5]);
      const QByteArray * given = call(this, maxSize, &handled);
      if (handled && given) return *given;
    }
    return QIODevicePrivate::peek(maxSize);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSaveFilePrivateCall6 call = reinterpret_cast<CuteQSaveFilePrivateCall6>(taken[6]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSaveFile *QSaveFilePrivate::q_func()
extern "C" Q_DECL_EXPORT
QSaveFile *ritual_ZN16QSaveFilePrivate6q_funcEv(QSaveFilePrivate *self) {
  return self->q_func();
}

//  const QSaveFile *QSaveFilePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSaveFile *ritual_ZNK16QSaveFilePrivate6q_funcEv(
    const QSaveFilePrivate *self) {
  return self->q_func();
}

//  QSaveFilePrivate::~QSaveFilePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSaveFilePrivateD1Ev(QSaveFilePrivate *self) {
  delete self;
}

//  QFileDevice::Permissions QSaveFilePrivate::permissions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QSaveFilePrivate11permissionsEv(
    const QSaveFilePrivate *self) {
  return static_cast<int>(self->permissions().toInt());
}

//  bool QSaveFilePrivate::setPermissions(QFileDevice::Permissions perms)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QSaveFilePrivate14setPermissionsE6QFlagsIN11QFileDevice10PermissionEE(
    QSaveFilePrivate *self,
    int perms) {
  return self->setPermissions(
      QFlags<QFileDevice::Permission>::fromInt(perms));
}

//  a Python function taken by a CuteQSaveFilePrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSaveFilePrivate(
    QSaveFilePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSaveFilePrivate *>(self)->take(key, call);
}

#if QT_CONFIG(temporaryfile)
//  QFileDevice::Permissions QSaveFilePrivate::permissions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK16QSaveFilePrivate11permissionsEv(
    const QSaveFilePrivate *self) {
  return static_cast<int>(self->QSaveFilePrivate::permissions().toInt());
}
#endif  // QT_CONFIG(temporaryfile)

#if QT_CONFIG(temporaryfile)
//  bool QSaveFilePrivate::setPermissions(QFileDevice::Permissions perms)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QSaveFilePrivate14setPermissionsE6QFlagsIN11QFileDevice10PermissionEE(
    QSaveFilePrivate *self,
    int perms) {
  return self->QSaveFilePrivate::setPermissions(
      QFlags<QFileDevice::Permission>::fromInt(perms));
}
#endif  // QT_CONFIG(temporaryfile)

#endif  // QT_CONFIG(temporaryfile)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(temporaryfile)
#include <QtCore/qstring.h>

//  reads the data member QString QSaveFilePrivate::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QSaveFilePrivate8fileName(QSaveFilePrivate *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QSaveFilePrivate::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_16QSaveFilePrivate8fileName(
    QSaveFilePrivate *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QString QSaveFilePrivate::finalFileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QSaveFilePrivate13finalFileName(
    QSaveFilePrivate *self) {
  return new QString(self->finalFileName);
}

//  writes the data member QString QSaveFilePrivate::finalFileName
extern "C" Q_DECL_EXPORT
void ritual_set_16QSaveFilePrivate13finalFileName(
    QSaveFilePrivate *self,
    const QString *value) {
  self->finalFileName = *value;
}

//  reads the data member QFileDevice::FileError QSaveFilePrivate::writeError
extern "C" Q_DECL_EXPORT
QFileDevice::FileError ritual_get_16QSaveFilePrivate10writeError(
    QSaveFilePrivate *self) {
  return self->writeError;
}

//  writes the data member QFileDevice::FileError
//      QSaveFilePrivate::writeError
extern "C" Q_DECL_EXPORT
void ritual_set_16QSaveFilePrivate10writeError(
    QSaveFilePrivate *self,
    QFileDevice::FileError value) {
  self->writeError = value;
}

//  reads the data member bool QSaveFilePrivate::useTemporaryFile
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSaveFilePrivate16useTemporaryFile(
    QSaveFilePrivate *self) {
  return self->useTemporaryFile;
}

//  writes the data member bool QSaveFilePrivate::useTemporaryFile
extern "C" Q_DECL_EXPORT
void ritual_set_16QSaveFilePrivate16useTemporaryFile(
    QSaveFilePrivate *self,
    bool value) {
  self->useTemporaryFile = value;
}

//  reads the data member bool QSaveFilePrivate::directWriteFallback
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSaveFilePrivate19directWriteFallback(
    QSaveFilePrivate *self) {
  return self->directWriteFallback;
}

//  writes the data member bool QSaveFilePrivate::directWriteFallback
extern "C" Q_DECL_EXPORT
void ritual_set_16QSaveFilePrivate19directWriteFallback(
    QSaveFilePrivate *self,
    bool value) {
  self->directWriteFallback = value;
}

#endif  // QT_CONFIG(temporaryfile)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(temporaryfile)

//  reads the data member std::optional<QFileDevice::Permissions>
//      QSaveFilePrivate::finalPermissions
extern "C" Q_DECL_EXPORT
long long *ritual_get_16QSaveFilePrivate16finalPermissions(
    QSaveFilePrivate *self) {
  static thread_local long long held;
  return [](const std::optional<QFileDevice::Permissions> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(given->toInt());
    return &held;
  }(self->finalPermissions);
}

//  writes the data member std::optional<QFileDevice::Permissions>
//      QSaveFilePrivate::finalPermissions
extern "C" Q_DECL_EXPORT
void ritual_set_16QSaveFilePrivate16finalPermissions(
    QSaveFilePrivate *self,
    const long long *value) {
  self->finalPermissions = value ? std::optional<QFileDevice::Permissions>(QFlags<QFileDevice::Permission>::fromInt(static_cast<QFlags<QFileDevice::Permission>::Int>(*value))) : std::optional<QFileDevice::Permissions>();
}

#endif  // QT_CONFIG(temporaryfile)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(temporaryfile)

//  the QMetaType of QSaveFilePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSaveFilePrivate() {
  return new QMetaType(QMetaType::fromType<QSaveFilePrivate>());
}

#endif  // QT_CONFIG(temporaryfile)
