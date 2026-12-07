//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-27: code taken from Qt's qeventdispatcher_unix.cpp
//  stands under defined(Q_OS_UNIX), as Qt builds that file, not
//  defined(Q_OS_LINUX). Edited by hand on 2026-11-30: the copy of Qt's
//  constant UsingEventfd has Qt's '#else' too, false where there is no
//  sys/eventfd.h, as on macOS (the generator took only the half Linux sees).
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qeventdispatcher_unix_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "qplatformdefs.h"
#include <QtCore/qcoreapplication.h>
#include <QtCore/qhash.h>
#include <QtCore/qsocketnotifier.h>
#include <QtCore/qthread.h>
#include <QtCore/private/qeventdispatcher_unix_p.h>
#include <QtCore/private/qthread_p.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore/private/qcore_unix_p.h>
#include <cstdio>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#if __has_include(<sys/eventfd.h>)
#  include <sys/eventfd.h>
#else
#endif
#if defined(Q_OS_VXWORKS)
#  include <taskLib.h>
#if QT_CONFIG(vxpipedrv)
#  include <QtCore/qbytearray.h>
#  include <QtCore/qdatetime.h>
#  include <QtCore/qdir.h> // to get application name
#  include <QtCore/qrandom.h>
#  include <pipeDrv.h>
#  include <selectLib.h>
#  include <rtpLib.h>
#  include <sysLib.h>
#endif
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

//  from src/corelib/kernel/qeventdispatcher_unix.cpp, line 26, as local:qeventdispatcher_unix.cpp:UsingEventfd
#if __has_include(<sys/eventfd.h>)
static constexpr bool UsingEventfd = true;
#else
static constexpr bool UsingEventfd = false;
#endif  // __has_include(<sys/eventfd.h>)

//  from src/corelib/kernel/qeventdispatcher_unix.cpp, line 64, as _ZN11QThreadPipeC1Ev
inline QThreadPipe::QThreadPipe()
{
}

//  from src/corelib/kernel/qeventdispatcher_unix.cpp, line 68, as _ZN11QThreadPipeD1Ev
#if defined(Q_OS_UNIX)
inline QThreadPipe::~QThreadPipe()
{
    if (fds[0] >= 0)
        close(fds[0]);

    if (!UsingEventfd && fds[1] >= 0)
        close(fds[1]);

#if defined(Q_OS_VXWORKS) && QT_CONFIG(vxpipedrv)
    pipeDevDelete(name, true);
#endif
}
#endif  // defined(Q_OS_UNIX)

//  from src/corelib/kernel/qeventdispatcher_unix.cpp, line 149, as _ZNK11QThreadPipe7prepareEv
inline pollfd QThreadPipe::prepare() const
{
    return qt_make_pollfd(fds[0], POLLIN);
}

//  from src/corelib/kernel/qeventdispatcher_unix.cpp, line 154, as _ZN11QThreadPipe6wakeUpEv
inline void QThreadPipe::wakeUp()
{
    if ((wakeUps.fetchAndOrAcquire(1) & 1) == 0) {
#  ifdef EFD_CLOEXEC
        eventfd_write(fds[0], 1);
        return;
#endif
        char c = 0;
        qt_safe_write(fds[1], &c, 1);
    }
}
//  -----------------------------------------------------------------------

//  QThreadPipe::QThreadPipe()
extern "C" Q_DECL_EXPORT
QThreadPipe *ritual_ZN11QThreadPipeC1Ev() {
  return new QThreadPipe();
}

//  QThreadPipe::~QThreadPipe()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QThreadPipeD1Ev(QThreadPipe *self) {
  delete self;
}

//  pollfd QThreadPipe::prepare() const
extern "C" Q_DECL_EXPORT
pollfd *ritual_ZNK11QThreadPipe7prepareEv(const QThreadPipe *self) {
  return new pollfd(self->prepare());
}

//  void QThreadPipe::wakeUp()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QThreadPipe6wakeUpEv(QThreadPipe *self) {
  self->wakeUp();
}

//  a pollfd a ritual of QThreadPipe gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QThreadPipe__pollfd(pollfd *self) {
  delete self;
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/qatomic.h>

//  QThreadPipe::QThreadPipe(const QThreadPipe &other)
extern "C" Q_DECL_EXPORT
QThreadPipe *ritual_ZN11QThreadPipeC1ERKS_(const QThreadPipe *other) {
  return new QThreadPipe(*other);
}

//  reads the data member QAtomicInt QThreadPipe::wakeUps
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_11QThreadPipe7wakeUps(QThreadPipe *self) {
  return &self->wakeUps;
}

//  writes the data member QAtomicInt QThreadPipe::wakeUps
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadPipe7wakeUps(
    QThreadPipe *self,
    const QAtomicInt *value) {
  self->wakeUps = *value;
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/kernel/qeventdispatcher_unix.cpp, line 98, as _ZN11QThreadPipe4initEv
#if defined(Q_OS_LINUX)
inline bool QThreadPipe::init()
{
#if defined(Q_OS_WASM)
    // do nothing.
#elif defined(Q_OS_VXWORKS) && QT_CONFIG(vxpipedrv)
    RTP_DESC rtpStruct;
    rtpInfoGet((RTP_ID)NULL, &rtpStruct);

    QByteArray pipeName("/pipe/qevloop_");
    QByteArray path(rtpStruct.pathName);
    pipeName.append(path.mid(path.lastIndexOf(QDir::separator().toLatin1())+1, path.size()));
    pipeName.append("_");
    pipeName.append(QByteArray::number((uint)rtpStruct.entrAddr, 16));
    pipeName.append("_");
    pipeName.append(QByteArray::number((uint)QThread::currentThreadId(), 16));
    pipeName.append("_");
    QRandomGenerator rg(QTime::currentTime().msecsSinceStartOfDay());
    pipeName.append(QByteArray::number(rg.generate()));

    // make sure there is no pipe with this name
    pipeDevDelete(pipeName, true);

    // create the pipe
    if (pipeDevCreate(pipeName, 128 /*maxMsg*/, 1 /*maxLength*/) != OK) {
        qCritical("QThreadPipe: Unable to create thread pipe device %s : %s", name, std::strerror(errno));
        return false;
    }

    if ((fds[0] = open(pipeName, O_RDWR, 0)) < 0) {
        qCritical("QThreadPipe: Unable to open pipe device %s : %s", name, std::strerror(errno));
        return false;
    }

    initThreadPipeFD(fds[0]);
    fds[1] = fds[0];
#else
    int ret;
#  ifdef EFD_CLOEXEC
    ret = fds[0] = eventfd(0, EFD_NONBLOCK | EFD_CLOEXEC);
#  endif
    if (!UsingEventfd)
        ret = qt_safe_pipe(fds, O_NONBLOCK);
    if (ret == -1) {
        perror("QThreadPipe: Unable to create pipe");
        return false;
    }
#endif

    return true;
}
#endif  // defined(Q_OS_LINUX)

//  from src/corelib/kernel/qeventdispatcher_unix.cpp, line 166, as _ZN11QThreadPipe5checkERK6pollfd
#if defined(Q_OS_LINUX)
inline int QThreadPipe::check(const pollfd &pfd)
{
    Q_ASSERT(pfd.fd == fds[0]);

    char c[16];
    const int readyread = pfd.revents & POLLIN;

    if (readyread) {
        // consume the data on the thread pipe so that
        // poll doesn't immediately return next time
#if defined(Q_OS_VXWORKS) && QT_CONFIG(vxpipedrv)
        ::read(fds[0], c, sizeof(c));
        ::ioctl(fds[0], FIOFLUSH, 0);
#else
#  ifdef EFD_CLOEXEC
        eventfd_t value;
        eventfd_read(fds[0], &value);
#  endif
        if (!UsingEventfd) {
            while (::read(fds[0], c, sizeof(c)) > 0) {}
        }
#endif

        if (!wakeUps.testAndSetRelease(1, 0)) {
            // hopefully, this is dead code
            qWarning("QThreadPipe: internal error, wakeUps.testAndSetRelease(1, 0) failed!");
        }
    }

    return readyread;
}
#endif  // defined(Q_OS_LINUX)

//  -----------------------------------------------------------------------

#if defined(Q_OS_LINUX)
//  bool QThreadPipe::init()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QThreadPipe4initEv(QThreadPipe *self) {
  return self->init();
}
#endif  // defined(Q_OS_LINUX)

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

#if defined(Q_OS_LINUX)
//  int QThreadPipe::check(const pollfd &pfd)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QThreadPipe5checkERK6pollfd(
    QThreadPipe *self,
    const pollfd *pfd) {
  return self->check(*pfd);
}
#endif  // defined(Q_OS_LINUX)

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  the QMetaType of QThreadPipe, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QThreadPipe() {
  return new QMetaType(QMetaType::fromType<QThreadPipe>());
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
