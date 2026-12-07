//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qprocess_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the lines pulling in Unix's headers
//  'qcore_unix_p.h', 'sys/resource.h', 'termios.h' and 'unistd.h', and
//  the code taken for 'commitChannels', which Qt declares on Unix only,
//  stand under 'defined(Q_OS_UNIX)', for Windows has none of them.
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qprocess.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qprocess_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/qprocess.h>
#include <QtCore/private/qprocess_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qcoreapplication.h>
#if __has_include(<paths.h>)
#include <paths.h>
#endif
#include <QtCore/qdebug.h>
#include <QtCore/private/qdebug_p.h>
#include "qplatformdefs.h"
#include <QtCore/qprocess.h>
#include <QtCore/private/qprocess_p.h>
#include <QtCore/qstandardpaths.h>
#if defined(Q_OS_UNIX)
#include <QtCore/private/qcore_unix_p.h>
#endif  // defined(Q_OS_UNIX)
#include <QtCore/private/qlocking_p.h>
#ifdef Q_OS_DARWIN
#include <QtCore/private/qcore_mac_p.h>
#endif
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore/private/qthread_p.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qdir.h>
#include <QtCore/qlist.h>
#include <QtCore/qmutex.h>
#include <QtCore/qsocketnotifier.h>
#include <QtCore/qthread.h>
#ifdef Q_OS_QNX
#  include <sys/neutrino.h>
#endif
#include <errno.h>
#include <limits.h>
#include <stdlib.h>
#include <string.h>
#if defined(Q_OS_UNIX)
#include <sys/resource.h>
#include <termios.h>
#include <unistd.h>
#endif  // defined(Q_OS_UNIX)
#if __has_include(<paths.h>)
#  include <paths.h>
#endif
#if QT_CONFIG(process)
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

//  from src/corelib/io/qprocess.cpp, line 1053, as _ZN15QProcessPrivateD2Ev
#if QT_CONFIG(process)
inline QProcessPrivate::~QProcessPrivate()
{
    if (stdinChannel.process)
        stdinChannel.process->stdoutChannel.clear();
    if (stdoutChannel.process)
        stdoutChannel.process->stdinChannel.clear();
}
#endif  // QT_CONFIG(process)

//  from src/corelib/io/qprocess_unix.cpp, line 622, as _ZNK15QProcessPrivate14commitChannelsEv
#if defined(Q_OS_UNIX)
#if QT_CONFIG(process)
inline void QProcessPrivate::commitChannels() const
{
    // copy the stdin socket if asked to (without closing on exec)
    if (stdinChannel.pipe[0] != INVALID_Q_PIPE)
        qt_safe_dup2(stdinChannel.pipe[0], STDIN_FILENO, 0);

    // copy the stdout and stderr if asked to
    if (stdoutChannel.pipe[1] != INVALID_Q_PIPE)
        qt_safe_dup2(stdoutChannel.pipe[1], STDOUT_FILENO, 0);
    if (stderrChannel.pipe[1] != INVALID_Q_PIPE) {
        qt_safe_dup2(stderrChannel.pipe[1], STDERR_FILENO, 0);
    } else {
        // merge stdout and stderr if asked to
        if (processChannelMode == QProcess::MergedChannels)
            qt_safe_dup2(STDOUT_FILENO, STDERR_FILENO, 0);
    }
}
#endif  // QT_CONFIG(process)
#endif  // defined(Q_OS_UNIX)

//  from src/corelib/io/qprocess.cpp, line 1064, as _ZN15QProcessPrivate8setErrorEN8QProcess12ProcessErrorERK7QString
#if QT_CONFIG(process)
inline void QProcessPrivate::setError(QProcess::ProcessError error, const QString &description)
{
    processError = error;
    if (description.isEmpty()) {
        switch (error) {
        case QProcess::FailedToStart:
            errorString = QProcess::tr("Process failed to start");
            break;
        case QProcess::Crashed:
            errorString = QProcess::tr("Process crashed");
            break;
        case QProcess::Timedout:
            errorString = QProcess::tr("Process operation timed out");
            break;
        case QProcess::ReadError:
            errorString = QProcess::tr("Error reading from process");
            break;
        case QProcess::WriteError:
            errorString = QProcess::tr("Error writing to process");
            break;
        case QProcess::UnknownError:
            errorString.clear();
            break;
        }
    } else {
        errorString = description;
    }
}
#endif  // QT_CONFIG(process)

//  from src/corelib/io/qprocess.cpp, line 1096, as _ZN15QProcessPrivate15setErrorAndEmitEN8QProcess12ProcessErrorERK7QString
#if QT_CONFIG(process)
inline void QProcessPrivate::setErrorAndEmit(QProcess::ProcessError error, const QString &description)
{
    Q_Q(QProcess);
    Q_ASSERT(error != QProcess::UnknownError);
    setError(error, description);
    emit q->errorOccurred(QProcess::ProcessError(processError));
}
#endif  // QT_CONFIG(process)
//  -----------------------------------------------------------------------

//  A QProcessPrivate that Python can take functions over in. Every QProcessPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQProcessPrivateCall0)(const void *, char, int *);
typedef qint64 (*CuteQProcessPrivateCall1)(const void *, char *, qint64, int *);
typedef const QByteArray * (*CuteQProcessPrivateCall2)(const void *, qint64, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQProcessPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQProcessPrivate : public QProcessPrivate {
public:
  using QProcessPrivate::QProcessPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QIODevicePrivate13putCharHelperEc")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QIODevicePrivate4peekEPcx")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QIODevicePrivate4peekEx")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  bool QIODevicePrivate::putCharHelper(char c)
  bool putCharHelper(char c) override {
    if (taken[0]) {
      int handled = 0;
      CuteQProcessPrivateCall0 call = reinterpret_cast<CuteQProcessPrivateCall0>(taken[0]);
      bool given = call(this, c, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::putCharHelper(c);
  }

  //  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
  qint64 peek(char *data, qint64 maxSize) override {
    if (taken[1]) {
      int handled = 0;
      CuteQProcessPrivateCall1 call = reinterpret_cast<CuteQProcessPrivateCall1>(taken[1]);
      qint64 given = call(this, data, maxSize, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::peek(data, maxSize);
  }

  //  QByteArray QIODevicePrivate::peek(qint64 maxSize)
  QByteArray peek(qint64 maxSize) override {
    if (taken[2]) {
      int handled = 0;
      CuteQProcessPrivateCall2 call = reinterpret_cast<CuteQProcessPrivateCall2>(taken[2]);
      const QByteArray * given = call(this, maxSize, &handled);
      if (handled && given) return *given;
    }
    return QIODevicePrivate::peek(maxSize);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQProcessPrivateCall3 call = reinterpret_cast<CuteQProcessPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QProcess *QProcessPrivate::q_func()
extern "C" Q_DECL_EXPORT
QProcess *ritual_ZN15QProcessPrivate6q_funcEv(QProcessPrivate *self) {
  return self->q_func();
}

//  const QProcess *QProcessPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QProcess *ritual_ZNK15QProcessPrivate6q_funcEv(
    const QProcessPrivate *self) {
  return self->q_func();
}

//  QProcessPrivate::~QProcessPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivateD1Ev(QProcessPrivate *self) {
  delete self;
}

#if defined(Q_OS_UNIX)
#if QT_CONFIG(process)
//  void QProcessPrivate::commitChannels() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QProcessPrivate14commitChannelsEv(
    const QProcessPrivate *self) {
  self->commitChannels();
}
#endif  // QT_CONFIG(process)
#endif  // defined(Q_OS_UNIX)

#if QT_CONFIG(process)
//  void QProcessPrivate::setError(QProcess::ProcessError error, const
//      QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivate8setErrorEN8QProcess12ProcessErrorERK7QString(
    QProcessPrivate *self,
    QProcess::ProcessError error,
    const QString *description) {
  self->setError(error, *description);
}
#endif  // QT_CONFIG(process)

#if QT_CONFIG(process)
//  void QProcessPrivate::setErrorAndEmit(QProcess::ProcessError error, const
//      QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivate15setErrorAndEmitEN8QProcess12ProcessErrorERK7QString(
    QProcessPrivate *self,
    QProcess::ProcessError error,
    const QString *description) {
  self->setErrorAndEmit(error, *description);
}
#endif  // QT_CONFIG(process)

//  const QProcessEnvironmentPrivate *QProcessPrivate::environmentPrivate()
//      const
extern "C" Q_DECL_EXPORT
const QProcessEnvironmentPrivate *ritual_ZNK15QProcessPrivate18environmentPrivateEv(
    const QProcessPrivate *self) {
  return self->environmentPrivate();
}

//  a Python function taken by a CuteQProcessPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QProcessPrivate(
    QProcessPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQProcessPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)

//  reads the data member Channel QProcessPrivate::stdinChannel
extern "C" Q_DECL_EXPORT
QProcessPrivate::Channel *ritual_get_15QProcessPrivate12stdinChannel(
    QProcessPrivate *self) {
  return &self->stdinChannel;
}

//  writes the data member Channel QProcessPrivate::stdinChannel
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate12stdinChannel(
    QProcessPrivate *self,
    const QProcessPrivate::Channel *value) {
  self->stdinChannel = *value;
}

//  reads the data member Channel QProcessPrivate::stdoutChannel
extern "C" Q_DECL_EXPORT
QProcessPrivate::Channel *ritual_get_15QProcessPrivate13stdoutChannel(
    QProcessPrivate *self) {
  return &self->stdoutChannel;
}

//  writes the data member Channel QProcessPrivate::stdoutChannel
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate13stdoutChannel(
    QProcessPrivate *self,
    const QProcessPrivate::Channel *value) {
  self->stdoutChannel = *value;
}

//  reads the data member Channel QProcessPrivate::stderrChannel
extern "C" Q_DECL_EXPORT
QProcessPrivate::Channel *ritual_get_15QProcessPrivate13stderrChannel(
    QProcessPrivate *self) {
  return &self->stderrChannel;
}

//  writes the data member Channel QProcessPrivate::stderrChannel
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate13stderrChannel(
    QProcessPrivate *self,
    const QProcessPrivate::Channel *value) {
  self->stderrChannel = *value;
}

//  reads the data member QString QProcessPrivate::program
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QProcessPrivate7program(QProcessPrivate *self) {
  return new QString(self->program);
}

//  writes the data member QString QProcessPrivate::program
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate7program(
    QProcessPrivate *self,
    const QString *value) {
  self->program = *value;
}

//  reads the data member QStringList QProcessPrivate::arguments
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_15QProcessPrivate9arguments(
    QProcessPrivate *self) {
  return &self->arguments;
}

//  writes the data member QStringList QProcessPrivate::arguments
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate9arguments(
    QProcessPrivate *self,
    const QList<QString> *value) {
  self->arguments = *value;
}

//  reads the data member QString QProcessPrivate::workingDirectory
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QProcessPrivate16workingDirectory(
    QProcessPrivate *self) {
  return new QString(self->workingDirectory);
}

//  writes the data member QString QProcessPrivate::workingDirectory
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate16workingDirectory(
    QProcessPrivate *self,
    const QString *value) {
  self->workingDirectory = *value;
}

//  reads the data member QProcessEnvironment QProcessPrivate::environment
extern "C" Q_DECL_EXPORT
QProcessEnvironment *ritual_get_15QProcessPrivate11environment(
    QProcessPrivate *self) {
  return &self->environment;
}

//  writes the data member QProcessEnvironment QProcessPrivate::environment
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate11environment(
    QProcessPrivate *self,
    const QProcessEnvironment *value) {
  self->environment = *value;
}

#if !(defined(Q_OS_WIN))
//  reads the data member QSocketNotifier * QProcessPrivate::stateNotifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_15QProcessPrivate13stateNotifier(
    QProcessPrivate *self) {
  return self->stateNotifier;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member QSocketNotifier * QProcessPrivate::stateNotifier
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate13stateNotifier(
    QProcessPrivate *self,
    QSocketNotifier *value) {
  self->stateNotifier = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member pid_t QProcessPrivate::pid
extern "C" Q_DECL_EXPORT
pid_t ritual_get_15QProcessPrivate3pid(QProcessPrivate *self) {
  return self->pid;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member pid_t QProcessPrivate::pid
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate3pid(QProcessPrivate *self, pid_t value) {
  self->pid = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member int QProcessPrivate::forkfd
extern "C" Q_DECL_EXPORT
int ritual_get_15QProcessPrivate6forkfd(QProcessPrivate *self) {
  return self->forkfd;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member int QProcessPrivate::forkfd
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate6forkfd(QProcessPrivate *self, int value) {
  self->forkfd = value;
}
#endif  // !(defined(Q_OS_WIN))

//  reads the data member int QProcessPrivate::exitCode
extern "C" Q_DECL_EXPORT
int ritual_get_15QProcessPrivate8exitCode(QProcessPrivate *self) {
  return self->exitCode;
}

//  writes the data member int QProcessPrivate::exitCode
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate8exitCode(
    QProcessPrivate *self,
    int value) {
  self->exitCode = value;
}

//  reads the data member quint8 QProcessPrivate::processState
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QProcessPrivate12processState(QProcessPrivate *self) {
  return self->processState;
}

//  writes the data member quint8 QProcessPrivate::processState
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate12processState(
    QProcessPrivate *self,
    quint8 value) {
  self->processState = value;
}

//  reads the data member quint8 QProcessPrivate::exitStatus
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QProcessPrivate10exitStatus(QProcessPrivate *self) {
  return self->exitStatus;
}

//  writes the data member quint8 QProcessPrivate::exitStatus
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate10exitStatus(
    QProcessPrivate *self,
    quint8 value) {
  self->exitStatus = value;
}

//  reads the data member quint8 QProcessPrivate::processError
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QProcessPrivate12processError(QProcessPrivate *self) {
  return self->processError;
}

//  writes the data member quint8 QProcessPrivate::processError
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate12processError(
    QProcessPrivate *self,
    quint8 value) {
  self->processError = value;
}

//  reads the data member quint8 QProcessPrivate::processChannelMode
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QProcessPrivate18processChannelMode(
    QProcessPrivate *self) {
  return self->processChannelMode;
}

//  writes the data member quint8 QProcessPrivate::processChannelMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate18processChannelMode(
    QProcessPrivate *self,
    quint8 value) {
  self->processChannelMode = value;
}

//  reads the data member quint8 QProcessPrivate::inputChannelMode
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QProcessPrivate16inputChannelMode(
    QProcessPrivate *self) {
  return self->inputChannelMode;
}

//  writes the data member quint8 QProcessPrivate::inputChannelMode
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate16inputChannelMode(
    QProcessPrivate *self,
    quint8 value) {
  self->inputChannelMode = value;
}

//  reads the data member bool QProcessPrivate::emittedReadyRead
extern "C" Q_DECL_EXPORT
bool ritual_get_15QProcessPrivate16emittedReadyRead(QProcessPrivate *self) {
  return self->emittedReadyRead;
}

//  writes the data member bool QProcessPrivate::emittedReadyRead
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate16emittedReadyRead(
    QProcessPrivate *self,
    bool value) {
  self->emittedReadyRead = value;
}

//  reads the data member bool QProcessPrivate::emittedBytesWritten
extern "C" Q_DECL_EXPORT
bool ritual_get_15QProcessPrivate19emittedBytesWritten(
    QProcessPrivate *self) {
  return self->emittedBytesWritten;
}

//  writes the data member bool QProcessPrivate::emittedBytesWritten
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate19emittedBytesWritten(
    QProcessPrivate *self,
    bool value) {
  self->emittedBytesWritten = value;
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/io/qprocess.cpp, line 392, as _ZN15QProcessPrivate7Channel5clearEv
#if QT_CONFIG(process)
inline void QProcessPrivate::Channel::clear()
{
    switch (type) {
    case PipeSource:
        Q_ASSERT(process);
        process->stdinChannel.type = Normal;
        process->stdinChannel.process = nullptr;
        break;
    case PipeSink:
        Q_ASSERT(process);
        process->stdoutChannel.type = Normal;
        process->stdoutChannel.process = nullptr;
        break;
    default:
        break;
    }

    type = Normal;
    file.clear();
    process = nullptr;
}
#endif  // QT_CONFIG(process)

//  from src/corelib/io/qprocess.cpp, line 1042, as _ZN15QProcessPrivateC1Ev
#if QT_CONFIG(process)
//  (for every system, as Qt has it: its '#ifndef Q_OS_WIN' is in the code)
inline QProcessPrivate::QProcessPrivate()
{
    readBufferChunkSize = QRINGBUFFER_CHUNKSIZE;
#ifndef Q_OS_WIN
    writeBufferChunkSize = QRINGBUFFER_CHUNKSIZE;
#endif
}
#endif  // QT_CONFIG(process)

//  -----------------------------------------------------------------------

#if QT_CONFIG(process)
//  QProcessPrivate::QProcessPrivate()
extern "C" Q_DECL_EXPORT
QProcessPrivate *ritual_ZN15QProcessPrivateC1Ev() {
  return new CuteQProcessPrivate();
}
#endif  // QT_CONFIG(process)

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)

//  the QMetaType of QProcessPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcessPrivate() {
  return new QMetaType(QMetaType::fromType<QProcessPrivate>());
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)
