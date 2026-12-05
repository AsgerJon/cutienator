//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialPort/6.12.0/QtSerialPort/private/qwinoverlappedionotifier_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: Qt does not export the class, and
//  the code taken from Qt's source for its constructor, destructor and
//  'setEnabled' needs 'QWinOverlappedIoNotifierPrivate', which only Qt's
//  'qwinoverlappedionotifier.cpp' defines. So, as for every class Qt does
//  not export, only what goes through the object is written: 'metaObject'
//  and the destructor. Left out: the constructor, 'tr', 'setEnabled' and the
//  Cute class. Edited by hand on 2026-11-30: the whole of
//  qwinoverlappedionotifier.cpp is taken from Qt's source, with moc's code,
//  so the constructor, tr, setEnabled and the Cute class are written after
//  all. Kept as it is when the generator runs again.
#include <QtSerialPort/qserialportglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_WIN)
#include <QtSerialPort/QtSerialPort>
#include <QtSerialPort/6.12.0/QtSerialPort/private/qwinoverlappedionotifier_p.h>
#include <QtCore/qmetaobject.h>

//  const QMetaObject *QWinOverlappedIoNotifier::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QWinOverlappedIoNotifier10metaObjectEv(
    const QWinOverlappedIoNotifier *self) {
  return self->metaObject();
}

//  QWinOverlappedIoNotifier::~QWinOverlappedIoNotifier()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWinOverlappedIoNotifierD1Ev(
    QWinOverlappedIoNotifier *self) {
  delete self;
}

#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_WIN)
#include <QtCore/qstring.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialPort/private/qwinoverlappedionotifier_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qatomic.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <QtCore/qqueue.h>
#include <QtCore/qset.h>
#include <QtCore/qthread.h>
#include <QtCore/qt_windows.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/private/qiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#if defined(Q_OS_WIN)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.
#include <QtSerialPort/private/qwinoverlappedionotifier_p.h>
#include <qdebug.h>
#include <qatomic.h>
#include <qelapsedtimer.h>
#include <qmutex.h>
#include <qpointer.h>
#include <qqueue.h>
#include <qset.h>
#include <qthread.h>
#include <qt_windows.h>
//  The completion ports and change notifications the code taken
//  from Qt calls on Windows lie in 'kernel32.lib', which Qt's
//  library joins for itself: this file asks the linker for it.
#if defined(Q_OS_WIN)
#pragma comment(lib, "kernel32")
#endif
#include <private/qobject_p.h>
#include <private/qiodevice_p.h>

QT_BEGIN_NAMESPACE

/*!
    \class QWinOverlappedIoNotifier
    \inmodule QtCore
    \brief The QWinOverlappedIoNotifier class provides support for overlapped I/O notifications on Windows.
    \since 5.0
    \internal

    The QWinOverlappedIoNotifier class makes it possible to use efficient
    overlapped (asynchronous) I/O notifications on Windows by using an
    I/O completion port.

    Once you have obtained a file handle, you can use setHandle() to get
    notifications for I/O operations. Whenever an I/O operation completes,
    the notified() signal is emitted which will pass the number of transferred
    bytes, the operation's error code and a pointer to the operation's
    OVERLAPPED object to the receiver.

    Every handle that supports overlapped I/O can be used by
    QWinOverlappedIoNotifier. That includes file handles, TCP sockets
    and named pipes.

    Note that you must not use ReadFileEx() and WriteFileEx() together
    with QWinOverlappedIoNotifier. They are not supported as they use a
    different I/O notification mechanism.

    The hEvent member in the OVERLAPPED structure passed to ReadFile()
    or WriteFile() is ignored and can be used for other purposes.

    \warning This class is only available on Windows.

    Due to peculiarities of the Windows I/O completion port API, users of
    QWinOverlappedIoNotifier must pay attention to the following restrictions:
    \list
    \li File handles with a QWinOverlappedIoNotifer are assigned to an I/O
        completion port until the handle is closed. It is impossible to
        disassociate the file handle from the I/O completion port.
    \li There can be only one QWinOverlappedIoNotifer per file handle. Creating
        another QWinOverlappedIoNotifier for that file, even with a duplicated
        handle, will fail.
    \li Certain Windows API functions are unavailable for file handles that are
        assigned to an I/O completion port. This includes the functions
        \c{ReadFileEx} and \c{WriteFileEx}.
    \endlist
    See also the remarks in the MSDN documentation for the
    \c{CreateIoCompletionPort} function.
*/

struct IOResult
{
    IOResult(DWORD n = 0, DWORD e = 0, OVERLAPPED *p = nullptr)
        : numberOfBytes(n), errorCode(e), overlapped(p)
    {}

    DWORD numberOfBytes = 0;
    DWORD errorCode = 0;
    OVERLAPPED *overlapped = nullptr;
};


class QWinIoCompletionPort;

class QWinOverlappedIoNotifierPrivate : public QObjectPrivate
{
    Q_DECLARE_PUBLIC(QWinOverlappedIoNotifier)
public:
    OVERLAPPED *waitForAnyNotified(QDeadlineTimer deadline);
    void notify(DWORD numberOfBytes, DWORD errorCode, OVERLAPPED *overlapped);
    void _q_notified();
    OVERLAPPED *dispatchNextIoResult();

    static QWinIoCompletionPort *iocp;
    static HANDLE iocpInstanceLock;
    static unsigned int iocpInstanceRefCount;
    HANDLE hHandle = INVALID_HANDLE_VALUE;
    HANDLE hSemaphore = nullptr;
    HANDLE hResultsMutex = nullptr;
    QAtomicInt waiting;
    QAtomicInt signalSent;
    QQueue<IOResult> results;
};

QWinIoCompletionPort *QWinOverlappedIoNotifierPrivate::iocp = 0;
HANDLE QWinOverlappedIoNotifierPrivate::iocpInstanceLock = CreateMutex(NULL, FALSE, NULL);
unsigned int QWinOverlappedIoNotifierPrivate::iocpInstanceRefCount = 0;


class QWinIoCompletionPort : protected QThread
{
public:
    QWinIoCompletionPort()
        : finishThreadKey(reinterpret_cast<ULONG_PTR>(this)),
          drainQueueKey(reinterpret_cast<ULONG_PTR>(this + 1))
    {
        setObjectName(QLatin1String("I/O completion port thread"));
        HANDLE hIOCP = CreateIoCompletionPort(INVALID_HANDLE_VALUE, NULL, 0, 0);
        if (!hIOCP) {
            qErrnoWarning("CreateIoCompletionPort failed.");
            return;
        }
        hPort = hIOCP;
        hQueueDrainedEvent = CreateEvent(NULL, TRUE, FALSE, NULL);
        if (!hQueueDrainedEvent) {
            qErrnoWarning("CreateEvent failed.");
            return;
        }
    }

    ~QWinIoCompletionPort()
    {
        PostQueuedCompletionStatus(hPort, 0, finishThreadKey, NULL);
        QThread::wait();
        CloseHandle(hPort);
        CloseHandle(hQueueDrainedEvent);
    }

    void registerNotifier(QWinOverlappedIoNotifierPrivate *notifier)
    {
        const HANDLE hHandle = notifier->hHandle;
        HANDLE hIOCP = CreateIoCompletionPort(hHandle, hPort,
                                              reinterpret_cast<ULONG_PTR>(notifier), 0);
        if (!hIOCP) {
            qErrnoWarning("Can't associate file handle %x with I/O completion port.", hHandle);
            return;
        }
        mutex.lock();
        notifiers += notifier;
        mutex.unlock();
        if (!QThread::isRunning())
            QThread::start();
    }

    void unregisterNotifier(QWinOverlappedIoNotifierPrivate *notifier)
    {
        mutex.lock();
        notifiers.remove(notifier);
        mutex.unlock();
    }

    void drainQueue()
    {
        QMutexLocker locker(&drainQueueMutex);
        ResetEvent(hQueueDrainedEvent);
        PostQueuedCompletionStatus(hPort, 0, drainQueueKey, NULL);
        WaitForSingleObject(hQueueDrainedEvent, INFINITE);
    }

    using QThread::isRunning;

protected:
    void run() override
    {
        DWORD dwBytesRead = 0;
        ULONG_PTR pulCompletionKey = 0;
        OVERLAPPED *overlapped = nullptr;
        DWORD msecs = INFINITE;

        forever {
            BOOL success = GetQueuedCompletionStatus(hPort,
                                                     &dwBytesRead,
                                                     &pulCompletionKey,
                                                     &overlapped,
                                                     msecs);

            DWORD errorCode = success ? ERROR_SUCCESS : GetLastError();
            if (!success && !overlapped) {
                if (!msecs) {
                    // Time out in drain mode. The completion status queue is empty.
                    msecs = INFINITE;
                    SetEvent(hQueueDrainedEvent);
                    continue;
                }
                qErrnoWarning(errorCode, "GetQueuedCompletionStatus failed.");
                return;
            }

            if (pulCompletionKey == finishThreadKey)
                return;
            if (pulCompletionKey == drainQueueKey) {
                // Enter drain mode.
                Q_ASSERT(msecs == INFINITE);
                msecs = 0;
                continue;
            }

            QWinOverlappedIoNotifierPrivate *notifier
                    = reinterpret_cast<QWinOverlappedIoNotifierPrivate *>(pulCompletionKey);
            mutex.lock();
            if (notifiers.contains(notifier))
                notifier->notify(dwBytesRead, errorCode, overlapped);
            mutex.unlock();
        }
    }

private:
    const ULONG_PTR finishThreadKey;
    const ULONG_PTR drainQueueKey;
    HANDLE hPort = INVALID_HANDLE_VALUE;
    QSet<QWinOverlappedIoNotifierPrivate *> notifiers;
    QMutex mutex;
    QMutex drainQueueMutex;
    HANDLE hQueueDrainedEvent = nullptr;
};


QWinOverlappedIoNotifier::QWinOverlappedIoNotifier(QObject *parent)
    : QObject(*new QWinOverlappedIoNotifierPrivate, parent)
{
    Q_D(QWinOverlappedIoNotifier);
    WaitForSingleObject(d->iocpInstanceLock, INFINITE);
    if (!d->iocp)
        d->iocp = new QWinIoCompletionPort;
    d->iocpInstanceRefCount++;
    ReleaseMutex(d->iocpInstanceLock);

    d->hSemaphore = CreateSemaphore(NULL, 0, 255, NULL);
    d->hResultsMutex = CreateMutex(NULL, FALSE, NULL);
    connect(this, SIGNAL(_q_notify()), this, SLOT(_q_notified()), Qt::QueuedConnection);
}

QWinOverlappedIoNotifier::~QWinOverlappedIoNotifier()
{
    Q_D(QWinOverlappedIoNotifier);
    setEnabled(false);
    CloseHandle(d->hResultsMutex);
    CloseHandle(d->hSemaphore);

    WaitForSingleObject(d->iocpInstanceLock, INFINITE);
    if (!--d->iocpInstanceRefCount) {
        delete d->iocp;
        d->iocp = 0;
    }
    ReleaseMutex(d->iocpInstanceLock);
}

void QWinOverlappedIoNotifier::setHandle(Qt::HANDLE h)
{
    Q_D(QWinOverlappedIoNotifier);
    d->hHandle = h;
}

Qt::HANDLE QWinOverlappedIoNotifier::handle() const
{
    Q_D(const QWinOverlappedIoNotifier);
    return d->hHandle;
}

void QWinOverlappedIoNotifier::setEnabled(bool enabled)
{
    Q_D(QWinOverlappedIoNotifier);
    if (enabled)
        d->iocp->registerNotifier(d);
    else
        d->iocp->unregisterNotifier(d);
}

OVERLAPPED *QWinOverlappedIoNotifierPrivate::waitForAnyNotified(QDeadlineTimer deadline)
{
    if (!iocp->isRunning()) {
        qWarning("Called QWinOverlappedIoNotifier::waitForAnyNotified on inactive notifier.");
        return 0;
    }

    qint64 msecs = deadline.remainingTime();
    if (msecs == 0)
        iocp->drainQueue();
    if (msecs == -1)
        msecs = INFINITE;

    const DWORD wfso = WaitForSingleObject(hSemaphore, DWORD(msecs));
    switch (wfso) {
    case WAIT_OBJECT_0:
        return dispatchNextIoResult();
    case WAIT_TIMEOUT:
        return 0;
    default:
        qErrnoWarning("QWinOverlappedIoNotifier::waitForAnyNotified: WaitForSingleObject failed.");
        return 0;
    }
}

class QScopedAtomicIntIncrementor
{
public:
    QScopedAtomicIntIncrementor(QAtomicInt &i)
        : m_int(i)
    {
        ++m_int;
    }

    ~QScopedAtomicIntIncrementor()
    {
        --m_int;
    }

private:
    QAtomicInt &m_int;
};

/*!
 * \internal
 * Wait synchronously for any notified signal.
 *
 * The function returns a pointer to the OVERLAPPED object corresponding to the completed I/O
 * operation. In case no I/O operation was completed during the \a msec timeout, this function
 * returns a null pointer.
 */
OVERLAPPED *QWinOverlappedIoNotifier::waitForAnyNotified(QDeadlineTimer deadline)
{
    Q_D(QWinOverlappedIoNotifier);
    QScopedAtomicIntIncrementor saii(d->waiting);
    OVERLAPPED *result = d->waitForAnyNotified(deadline);
    return result;
}

/*!
 * \internal
 * Wait synchronously for the notified signal.
 *
 * The function returns true if the notified signal was emitted for
 * the I/O operation that corresponds to the OVERLAPPED object.
 */
bool QWinOverlappedIoNotifier::waitForNotified(QDeadlineTimer deadline, OVERLAPPED *overlapped)
{
    Q_D(QWinOverlappedIoNotifier);
    QScopedAtomicIntIncrementor saii(d->waiting);
    while (!deadline.hasExpired()) {
        OVERLAPPED *triggeredOverlapped = waitForAnyNotified(deadline);
        if (!triggeredOverlapped)
            return false;
        if (triggeredOverlapped == overlapped)
            return true;
    }
    return false;
}

/*
 * Note: This function runs in the I/O completion port thread.
 */
void QWinOverlappedIoNotifierPrivate::notify(DWORD numberOfBytes, DWORD errorCode,
        OVERLAPPED *overlapped)
{
    Q_Q(QWinOverlappedIoNotifier);
    WaitForSingleObject(hResultsMutex, INFINITE);
    results.enqueue(IOResult(numberOfBytes, errorCode, overlapped));
    ReleaseSemaphore(hSemaphore, 1, NULL);
    ReleaseMutex(hResultsMutex);
    // Do not send a signal if we didn't process the previous one.
    // This is done to prevent soft memory leaks when working in a completely
    // synchronous way.
    if (!waiting && !signalSent.loadAcquire()) {
        signalSent.storeRelease(1);
        emit q->_q_notify();
    }
}

void QWinOverlappedIoNotifierPrivate::_q_notified()
{
    Q_Q(QWinOverlappedIoNotifier);
    signalSent.storeRelease(0); // signal processed - ready for a new one
    if (WaitForSingleObject(hSemaphore, 0) == WAIT_OBJECT_0) {
        // As we do not queue signals anymore, we need to process the whole
        // queue at once.
        WaitForSingleObject(hResultsMutex, INFINITE);
        QQueue<IOResult> values;
        results.swap(values);
        // Decreasing the semaphore count to keep it in sync with the number
        // of messages in queue. As ReleaseSemaphore does not accept negative
        // values, this is sort of a recommended way to go:
        // https://learn.microsoft.com/en-us/windows/win32/api/synchapi/nf-synchapi-releasesemaphore#remarks
        int numToDecrease = values.size() - 1;
        while (numToDecrease > 0) {
            WaitForSingleObject(hSemaphore, 0);
            --numToDecrease;
        }
        ReleaseMutex(hResultsMutex);
        // 'q' can go out of scope if the user decides to close the serial port
        // while processing some answer. So we need to guard against that.
        QPointer<QWinOverlappedIoNotifier> qptr(q);
        while (!values.empty() && qptr) {
            IOResult ioresult = values.dequeue();
            emit qptr->notified(ioresult.numberOfBytes, ioresult.errorCode, ioresult.overlapped);
        }
    }
}

OVERLAPPED *QWinOverlappedIoNotifierPrivate::dispatchNextIoResult()
{
    Q_Q(QWinOverlappedIoNotifier);
    WaitForSingleObject(hResultsMutex, INFINITE);
    IOResult ioresult = results.dequeue();
    ReleaseMutex(hResultsMutex);
    emit q->notified(ioresult.numberOfBytes, ioresult.errorCode, ioresult.overlapped);
    return ioresult.overlapped;
}

QT_END_NAMESPACE

//  moc of Qt 6.12.0, for qwinoverlappedionotifier_p.h
/****************************************************************************
** Meta object code from reading C++ file 'qwinoverlappedionotifier_p.h'
**
** Created by: The Qt Meta Object Compiler version 69 (Qt 6.12.0)
**
** WARNING! All changes made in this file will be lost!
*****************************************************************************/

#include <QtSerialPort/private/qwinoverlappedionotifier_p.h>
#include <QtCore/qmetatype.h>

#include <QtCore/qtmochelpers.h>

#include <memory>


#include <QtCore/qxptype_traits.h>
#if !defined(Q_MOC_OUTPUT_REVISION)
#error "The header file 'qwinoverlappedionotifier_p.h' doesn't include <QObject>."
#elif Q_MOC_OUTPUT_REVISION != 69
#error "This file was generated using the moc from 6.12.0. It"
#error "cannot be used with the include files from this version of Qt."
#error "(The moc has changed too much.)"
#endif

#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN24QWinOverlappedIoNotifierE_t {};
} // unnamed namespace

template <> constexpr inline auto QWinOverlappedIoNotifier::qt_create_metaobjectdata<qt_meta_tag_ZN24QWinOverlappedIoNotifierE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QWinOverlappedIoNotifier",
        "notified",
        "",
        "numberOfBytes",
        "errorCode",
        "OVERLAPPED*",
        "overlapped",
        "_q_notify",
        "_q_notified"
    };

    QtMocHelpers::UintData qt_methods {
        // Signal 'notified'
        QtMocHelpers::SignalData<void(quint32, quint32, OVERLAPPED *)>(1, 2, QMC::AccessPublic, QMetaType::Void, {{
            { QMetaType::UInt, 3 }, { QMetaType::UInt, 4 }, { 0x80000000 | 5, 6 },
        }}),
        // Signal '_q_notify'
        QtMocHelpers::SignalData<void()>(7, 2, QMC::AccessPublic, QMetaType::Void),
        // Slot '_q_notified'
        QtMocHelpers::SlotData<void()>(8, 2, QMC::AccessPrivate, QMetaType::Void),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QWinOverlappedIoNotifier, qt_meta_tag_ZN24QWinOverlappedIoNotifierE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QWinOverlappedIoNotifier::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QWinOverlappedIoNotifierE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QWinOverlappedIoNotifierE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN24QWinOverlappedIoNotifierE_t>.metaTypes,
    nullptr
} };

void QWinOverlappedIoNotifier::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QWinOverlappedIoNotifier *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->notified((*reinterpret_cast<std::add_pointer_t<quint32>>(_a[1])),(*reinterpret_cast<std::add_pointer_t<quint32>>(_a[2])),(*reinterpret_cast<std::add_pointer_t<OVERLAPPED*>>(_a[3]))); break;
        case 1: _t->_q_notify(); break;
        case 2: _t->d_func()->_q_notified(); break;
        default: ;
        }
    }
    if (_c == QMetaObject::IndexOfMethod) {
        if (QtMocHelpers::indexOfMethod<void (QWinOverlappedIoNotifier::*)(quint32 , quint32 , OVERLAPPED * )>(_a, &QWinOverlappedIoNotifier::notified, 0))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWinOverlappedIoNotifier::*)()>(_a, &QWinOverlappedIoNotifier::_q_notify, 1))
            return;
    }
}

const QMetaObject *QWinOverlappedIoNotifier::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QWinOverlappedIoNotifier::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QWinOverlappedIoNotifierE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QWinOverlappedIoNotifier::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 3)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 3;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 3)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 3;
    }
    return _id;
}

// SIGNAL 0
void QWinOverlappedIoNotifier::notified(quint32 _t1, quint32 _t2, OVERLAPPED * _t3)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 0, nullptr, _t1, _t2, _t3);
}

// SIGNAL 1
void QWinOverlappedIoNotifier::_q_notify()
{
    QMetaObject::activate(this, &staticMetaObject, 1, nullptr);
}
QT_WARNING_POP

//  from ../qtserialport/src/serialport/qwinoverlappedionotifier.cpp, line 224, as _ZN24QWinOverlappedIoNotifierC1EP7QObject
inline QWinOverlappedIoNotifier::QWinOverlappedIoNotifier(QObject *parent)
    : QObject(*new QWinOverlappedIoNotifierPrivate, parent)
{
    Q_D(QWinOverlappedIoNotifier);
    WaitForSingleObject(d->iocpInstanceLock, INFINITE);
    if (!d->iocp)
        d->iocp = new QWinIoCompletionPort;
    d->iocpInstanceRefCount++;
    ReleaseMutex(d->iocpInstanceLock);

    d->hSemaphore = CreateSemaphore(NULL, 0, 255, NULL);
    d->hResultsMutex = CreateMutex(NULL, FALSE, NULL);
    connect(this, SIGNAL(_q_notify()), this, SLOT(_q_notified()), Qt::QueuedConnection);
}

//  from ../qtserialport/src/serialport/qwinoverlappedionotifier.cpp, line 239, as _ZN24QWinOverlappedIoNotifierD1Ev
inline QWinOverlappedIoNotifier::~QWinOverlappedIoNotifier()
{
    Q_D(QWinOverlappedIoNotifier);
    setEnabled(false);
    CloseHandle(d->hResultsMutex);
    CloseHandle(d->hSemaphore);

    WaitForSingleObject(d->iocpInstanceLock, INFINITE);
    if (!--d->iocpInstanceRefCount) {
        delete d->iocp;
        d->iocp = 0;
    }
    ReleaseMutex(d->iocpInstanceLock);
}

//  from ../qtserialport/src/serialport/qwinoverlappedionotifier.cpp, line 254, as _ZN24QWinOverlappedIoNotifier9setHandleEPv
inline void QWinOverlappedIoNotifier::setHandle(Qt::HANDLE h)
{
    Q_D(QWinOverlappedIoNotifier);
    d->hHandle = h;
}

//  from ../qtserialport/src/serialport/qwinoverlappedionotifier.cpp, line 260, as _ZNK24QWinOverlappedIoNotifier6handleEv
inline Qt::HANDLE QWinOverlappedIoNotifier::handle() const
{
    Q_D(const QWinOverlappedIoNotifier);
    return d->hHandle;
}

//  from ../qtserialport/src/serialport/qwinoverlappedionotifier.cpp, line 266, as _ZN24QWinOverlappedIoNotifier10setEnabledEb
inline void QWinOverlappedIoNotifier::setEnabled(bool enabled)
{
    Q_D(QWinOverlappedIoNotifier);
    if (enabled)
        d->iocp->registerNotifier(d);
    else
        d->iocp->unregisterNotifier(d);
}

//  from ../qtserialport/src/serialport/qwinoverlappedionotifier.cpp, line 326, as _ZN24QWinOverlappedIoNotifier18waitForAnyNotifiedE14QDeadlineTimer
inline OVERLAPPED *QWinOverlappedIoNotifier::waitForAnyNotified(QDeadlineTimer deadline)
{
    Q_D(QWinOverlappedIoNotifier);
    QScopedAtomicIntIncrementor saii(d->waiting);
    OVERLAPPED *result = d->waitForAnyNotified(deadline);
    return result;
}

//  from ../qtserialport/src/serialport/qwinoverlappedionotifier.cpp, line 341, as _ZN24QWinOverlappedIoNotifier15waitForNotifiedE14QDeadlineTimerP11_OVERLAPPED
inline bool QWinOverlappedIoNotifier::waitForNotified(QDeadlineTimer deadline, OVERLAPPED *overlapped)
{
    Q_D(QWinOverlappedIoNotifier);
    QScopedAtomicIntIncrementor saii(d->waiting);
    while (!deadline.hasExpired()) {
        OVERLAPPED *triggeredOverlapped = waitForAnyNotified(deadline);
        if (!triggeredOverlapped)
            return false;
        if (triggeredOverlapped == overlapped)
            return true;
    }
    return false;
}
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_WIN)

//  A QWinOverlappedIoNotifier that Python can take functions over in. Every QWinOverlappedIoNotifier
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWinOverlappedIoNotifierCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWinOverlappedIoNotifierCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWinOverlappedIoNotifierCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWinOverlappedIoNotifierCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWinOverlappedIoNotifierCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWinOverlappedIoNotifierCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWinOverlappedIoNotifierCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWinOverlappedIoNotifier : public QWinOverlappedIoNotifier {
public:
  using QWinOverlappedIoNotifier::QWinOverlappedIoNotifier;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQWinOverlappedIoNotifierCall0 call = reinterpret_cast<CuteQWinOverlappedIoNotifierCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQWinOverlappedIoNotifierCall1 call = reinterpret_cast<CuteQWinOverlappedIoNotifierCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWinOverlappedIoNotifierCall2 call = reinterpret_cast<CuteQWinOverlappedIoNotifierCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQWinOverlappedIoNotifierCall3 call = reinterpret_cast<CuteQWinOverlappedIoNotifierCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWinOverlappedIoNotifierCall4 call = reinterpret_cast<CuteQWinOverlappedIoNotifierCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQWinOverlappedIoNotifierCall5 call = reinterpret_cast<CuteQWinOverlappedIoNotifierCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQWinOverlappedIoNotifierCall6 call = reinterpret_cast<CuteQWinOverlappedIoNotifierCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QWinOverlappedIoNotifier::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QWinOverlappedIoNotifier::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QString QWinOverlappedIoNotifier::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QWinOverlappedIoNotifier2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWinOverlappedIoNotifier::tr(s, c, n));
}

//  QWinOverlappedIoNotifier::QWinOverlappedIoNotifier(QObject *parent)
extern "C" Q_DECL_EXPORT
QWinOverlappedIoNotifier *ritual_ZN24QWinOverlappedIoNotifierC1EP7QObject(
    QObject *parent) {
  return new CuteQWinOverlappedIoNotifier(parent);
}

//  void QWinOverlappedIoNotifier::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWinOverlappedIoNotifier10setEnabledEb(
    QWinOverlappedIoNotifier *self,
    bool enabled) {
  self->setEnabled(enabled);
}

#if !defined(Q_QDOC)
//  void QWinOverlappedIoNotifier::_q_notify()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWinOverlappedIoNotifier9_q_notifyEv(
    QWinOverlappedIoNotifier *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QWinOverlappedIoNotifier")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "_q_notify()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "_q_notify()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}
#endif  // !defined(Q_QDOC)

//  a Python function taken by a CuteQWinOverlappedIoNotifier, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWinOverlappedIoNotifier(
    QWinOverlappedIoNotifier *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWinOverlappedIoNotifier *>(self)->take(key, call);
}

//  the method list moc wrote for QWinOverlappedIoNotifier, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWinOverlappedIoNotifier() {
  return &QWinOverlappedIoNotifier::staticMetaObject;
}

#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qdeadlinetimer.h>

#if defined(Q_OS_WIN)

//  void *QWinOverlappedIoNotifier::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QWinOverlappedIoNotifier11qt_metacastEPKc(
    QWinOverlappedIoNotifier *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWinOverlappedIoNotifier::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QWinOverlappedIoNotifier11qt_metacallEN11QMetaObject4CallEiPPv(
    QWinOverlappedIoNotifier *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QWinOverlappedIoNotifierPrivate *QWinOverlappedIoNotifier::d_func()
extern "C" Q_DECL_EXPORT
QWinOverlappedIoNotifierPrivate *ritual_ZN24QWinOverlappedIoNotifier6d_funcEv(
    QWinOverlappedIoNotifier *self) {
  return self->d_func();
}

//  const QWinOverlappedIoNotifierPrivate *QWinOverlappedIoNotifier::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QWinOverlappedIoNotifierPrivate *ritual_ZNK24QWinOverlappedIoNotifier6d_funcEv(
    const QWinOverlappedIoNotifier *self) {
  return self->d_func();
}

//  void QWinOverlappedIoNotifier::setHandle(Qt::HANDLE h)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWinOverlappedIoNotifier9setHandleEPv(
    QWinOverlappedIoNotifier *self,
    Qt::HANDLE h) {
  self->setHandle(h);
}

//  Qt::HANDLE QWinOverlappedIoNotifier::handle() const
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_ZNK24QWinOverlappedIoNotifier6handleEv(
    const QWinOverlappedIoNotifier *self) {
  return self->handle();
}

//  OVERLAPPED *QWinOverlappedIoNotifier::waitForAnyNotified(QDeadlineTimer
//      deadline)
extern "C" Q_DECL_EXPORT
OVERLAPPED *ritual_ZN24QWinOverlappedIoNotifier18waitForAnyNotifiedE14QDeadlineTimer(
    QWinOverlappedIoNotifier *self,
    const QDeadlineTimer *deadline) {
  return self->waitForAnyNotified(*deadline);
}

//  bool QWinOverlappedIoNotifier::waitForNotified(QDeadlineTimer deadline,
//      OVERLAPPED *overlapped)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QWinOverlappedIoNotifier15waitForNotifiedE14QDeadlineTimerP11_OVERLAPPED(
    QWinOverlappedIoNotifier *self,
    const QDeadlineTimer *deadline,
    OVERLAPPED *overlapped) {
  return self->waitForNotified(*deadline, overlapped);
}

//  void QWinOverlappedIoNotifier::notified(quint32 numberOfBytes, quint32
//      errorCode, OVERLAPPED *overlapped)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWinOverlappedIoNotifier8notifiedEjjP11_OVERLAPPED(
    QWinOverlappedIoNotifier *self,
    quint32 numberOfBytes,
    quint32 errorCode,
    OVERLAPPED *overlapped) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QWinOverlappedIoNotifier")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "notified(quint32,quint32,OVERLAPPED *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "notified(quint32,quint32,OVERLAPPED *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&numberOfBytes)),
      const_cast<void *>(static_cast<const void *>(&errorCode)),
      const_cast<void *>(static_cast<const void *>(&overlapped)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

#endif  // defined(Q_OS_WIN)
