//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlockfile_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: Qt's header makes 'getLockFileHandle' give a 'Qt::HANDLE',
//  an address, on Windows and an 'int', a file descriptor, on the other
//  systems. Its ritual gives a 'long long' on every system, wide enough
//  for both, as Python's own 'os' and 'msvcrt' hand both out as whole
//  numbers: the address through 'qintptr' on Windows. Kept as it is when
//  the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlockfile_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlockfile.h>
#include <QtCore/private/qlockfile_p.h>
#include <QtCore/qthread.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qfileinfo.h>
#include <qplatformdefs.h>
#ifdef Q_OS_WIN
#include <io.h>
#include <QtCore/qt_windows.h>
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

//  from src/corelib/io/qlockfile.cpp, line 476, as _ZN16QLockFilePrivateC1ERK7QString
inline QLockFilePrivate::QLockFilePrivate(const QString &fn)
    : fileName(fn)
{
}
//  -----------------------------------------------------------------------

//  QLockFilePrivate::QLockFilePrivate(const QString &fn)
extern "C" Q_DECL_EXPORT
QLockFilePrivate *ritual_ZN16QLockFilePrivateC1ERK7QString(
    const QString *fn) {
  return new QLockFilePrivate(*fn);
}

//  QString QLockFilePrivate::processNameByPid(qint64 pid)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QLockFilePrivate16processNameByPidEx(qint64 pid) {
  return new QString(QLockFilePrivate::processNameByPid(pid));
}

//  auto QLockFilePrivate::getLockFileHandle(QLockFile *f)
extern "C" Q_DECL_EXPORT
long long ritual_ZN16QLockFilePrivate17getLockFileHandleEP9QLockFile(
    QLockFile *f) {
#if defined(Q_OS_WIN)
  return static_cast<long long>(
      reinterpret_cast<qintptr>(QLockFilePrivate::getLockFileHandle(f)));
#else
  return static_cast<long long>(QLockFilePrivate::getLockFileHandle(f));
#endif  // defined(Q_OS_WIN)
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLockFilePrivate::QLockFilePrivate(const QLockFilePrivate &other)
extern "C" Q_DECL_EXPORT
QLockFilePrivate *ritual_ZN16QLockFilePrivateC1ERKS_(
    const QLockFilePrivate *other) {
  return new QLockFilePrivate(*other);
}

//  reads the data member QString QLockFilePrivate::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QLockFilePrivate8fileName(QLockFilePrivate *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QLockFilePrivate::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate8fileName(
    QLockFilePrivate *self,
    const QString *value) {
  self->fileName = *value;
}

#if !(defined(Q_OS_WIN))
//  reads the data member int QLockFilePrivate::fileHandle
extern "C" Q_DECL_EXPORT
int ritual_get_16QLockFilePrivate10fileHandle(QLockFilePrivate *self) {
  return self->fileHandle;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member int QLockFilePrivate::fileHandle
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate10fileHandle(
    QLockFilePrivate *self,
    int value) {
  self->fileHandle = value;
}
#endif  // !(defined(Q_OS_WIN))

//  reads the data member std::chrono::milliseconds
//      QLockFilePrivate::staleLockTime
extern "C" Q_DECL_EXPORT
long long ritual_get_16QLockFilePrivate13staleLockTime(
    QLockFilePrivate *self) {
  return static_cast<long long>(self->staleLockTime.count());
}

//  writes the data member std::chrono::milliseconds
//      QLockFilePrivate::staleLockTime
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate13staleLockTime(
    QLockFilePrivate *self,
    long long value) {
  self->staleLockTime = std::chrono::milliseconds(value);
}

//  reads the data member QLockFile::LockError QLockFilePrivate::lockError
extern "C" Q_DECL_EXPORT
QLockFile::LockError ritual_get_16QLockFilePrivate9lockError(
    QLockFilePrivate *self) {
  return self->lockError;
}

//  writes the data member QLockFile::LockError QLockFilePrivate::lockError
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate9lockError(
    QLockFilePrivate *self,
    QLockFile::LockError value) {
  self->lockError = value;
}

//  reads the data member bool QLockFilePrivate::isLocked
extern "C" Q_DECL_EXPORT
bool ritual_get_16QLockFilePrivate8isLocked(QLockFilePrivate *self) {
  return self->isLocked;
}

//  writes the data member bool QLockFilePrivate::isLocked
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate8isLocked(
    QLockFilePrivate *self,
    bool value) {
  self->isLocked = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qbytearray.h>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/io/qlockfile.cpp, line 27, as local:qlockfile.cpp:machineName
//  (for every system, as Qt has it: its '#ifdef Q_OS_WIN' is in the code)
static QString machineName()
{
#ifdef Q_OS_WIN
    // we don't use QSysInfo because it tries to do name resolution
    return qEnvironmentVariable("COMPUTERNAME");
#else
    return QSysInfo::machineHostName();
#endif
}

//  from src/corelib/io/qlockfile.cpp, line 481, as _ZN16QLockFilePrivateD1Ev
inline QLockFilePrivate::~QLockFilePrivate()
    = default;

//  from src/corelib/io/qlockfile.cpp, line 484, as _ZNK16QLockFilePrivate16lockFileContentsEv
inline QByteArray QLockFilePrivate::lockFileContents() const
{
    // Use operator% from the fast builder to avoid multiple memory allocations.
    qint64 pid = QCoreApplication::applicationPid();
    return QByteArray::number(pid) % '\n'
            % processNameByPid(pid).toUtf8() % '\n'
            % machineName().toUtf8() % '\n'
            % QSysInfo::machineUniqueId() % '\n'
            % QSysInfo::bootUniqueId() % '\n';
}

//  -----------------------------------------------------------------------

//  QLockFilePrivate::~QLockFilePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLockFilePrivateD1Ev(QLockFilePrivate *self) {
  delete self;
}

//  QByteArray QLockFilePrivate::lockFileContents() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK16QLockFilePrivate16lockFileContentsEv(
    const QLockFilePrivate *self) {
  return new QByteArray(self->lockFileContents());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLockFilePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLockFilePrivate() {
  return new QMetaType(QMetaType::fromType<QLockFilePrivate>());
}
