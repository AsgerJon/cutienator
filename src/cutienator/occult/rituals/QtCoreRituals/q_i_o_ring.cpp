//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-27: its rituals no longer stand under defined(Q_OS_LINUX), as the
//  code taken from Qt they call no longer does. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qioring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdeadlinetimer.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/io/qioring_linux.cpp, line 46, as local:qioring_linux.cpp:maxReadWriteLen
#if QT_CONFIG(liburing)
static qsizetype maxReadWriteLen()
{
#ifndef QT_DEBUG
    return MaxReadWriteLen;
#else
    return QtPrivate::testMaxReadWriteLen.load(std::memory_order_relaxed);
#endif
}
#endif  // QT_CONFIG(liburing)

//  from src/corelib/io/qioring.cpp, line 11, as _Z9lcQIORingv
inline const QLoggingCategory &lcQIORing()
{
    static const QLoggingCategory category("qt.core.ioring", QtCriticalMsg);
    return category;
}

//  from src/corelib/io/qioring.cpp, line 110, as _ZN7QIORing20handleReadCompletionEmP5QSpanISt4byteLm18446744073709551615EEPvN3qxp12function_refIJFxxEEEE
inline QIORing::ReadWriteStatus QIORing::handleReadCompletion(size_t value, QSpan<std::byte> *destinations,
                                                       void *voidExtra, SetResultFn setResultFn)
{
    if (value == 0) {
        // Since we are reading, presumably this indicates EOF.
        // In case this is our only callback, notify that it at least wasn't a
        // failure:
        setResultFn(qint64(0));
        return ReadWriteStatus::Finished;
    }
    if (auto *extra = static_cast<QtPrivate::ReadWriteExtra *>(voidExtra)) {
        const qsizetype bytesRead = q26::saturating_cast<qsizetype>(value);
        qCDebug(lcQIORing) << "Partial read of" << bytesRead << "bytes completed";
        extra->totalProcessed = setResultFn(bytesRead);
        // [0/1] Add the number of bytes processed to the spanOffset - we use this to test how many
        // spans were fully processed, and/or how far into the last span we have data.
        extra->spanOffset += bytesRead;
        qCDebug(lcQIORing) << "Read operation progress: span" << extra->spanIndex << "offset"
                           << extra->spanOffset << "of" << destinations[extra->spanIndex].size()
                           << "bytes. Total read:" << extra->totalProcessed << "bytes";
        // [1/1] We subtract the size of the spans, in order, here. When a span's size is larger
        // than the "spanOffset" it means we have a partially-used span. Otherwise it stops
        // processing when we run out of spans to check, or we hit spanOffset == 0.
        while (extra->spanOffset >= destinations[extra->spanIndex].size()) {
            extra->spanOffset -= destinations[extra->spanIndex].size();
            // Move to next span
            if (++extra->spanIndex == extra->numSpans)
                return ReadWriteStatus::Finished;
        }
        return ReadWriteStatus::MoreToDo;
    }
    setResultFn(q26::saturating_cast<qsizetype>(value));
    return ReadWriteStatus::Finished;
}

//  from src/corelib/io/qioring.cpp, line 145, as _ZN7QIORing21handleWriteCompletionEmPK5QSpanIKSt4byteLm18446744073709551615EEPvN3qxp12function_refIJFxxEEEE
inline QIORing::ReadWriteStatus QIORing::handleWriteCompletion(size_t value,
                                                        const QSpan<const std::byte> *sources,
                                                        void *voidExtra, SetResultFn setResultFn)
{
    if (auto *extra = static_cast<QtPrivate::ReadWriteExtra *>(voidExtra)) {
        const qsizetype bytesWritten = q26::saturating_cast<qsizetype>(value);
        qCDebug(lcQIORing) << "Partial write of" << bytesWritten << "bytes completed";
        extra->totalProcessed = setResultFn(bytesWritten);
        // [0/1] Add the number of bytes processed to the spanOffset - we use this to test how many
        // spans were fully processed, and/or how far into the last span we have data.
        extra->spanOffset += bytesWritten;
        qCDebug(lcQIORing) << "Write operation progress: span" << extra->spanIndex << "offset"
                           << extra->spanOffset << "of" << sources[extra->spanIndex].size()
                           << "bytes. Total written:" << extra->totalProcessed << "bytes";
        // [1/1] We subtract the size of the spans, in order, here. When a span's size is larger
        // than the "spanOffset" it means we have a partially-used span. Otherwise it stops
        // processing when we run out of spans to check, or we hit spanOffset == 0.
        while (extra->spanOffset >= sources[extra->spanIndex].size()) {
            extra->spanOffset -= sources[extra->spanIndex].size();
            // Move to next span
            if (++extra->spanIndex == extra->numSpans)
                return ReadWriteStatus::Finished;
        }
        return ReadWriteStatus::MoreToDo;
    }
    setResultFn(q26::saturating_cast<qsizetype>(value));
    return ReadWriteStatus::Finished;
}

//  from src/corelib/io/qioring.cpp, line 174, as _ZN7QIORing27finalizeReadWriteCompletionEPNS_18GenericRequestTypeENS_15ReadWriteStatusE
inline void QIORing::finalizeReadWriteCompletion(GenericRequestType *request, ReadWriteStatus rwstatus)
{
    switch (rwstatus) {
    case ReadWriteStatus::Finished:
        if (request->getExtra<void>())
            --ongoingSplitOperations;
        break;
    case ReadWriteStatus::MoreToDo: {
        // Move the request such that it is next in the list to be processed:
        auto &it = addrItMap[request];
        const auto where = lastUnqueuedIterator.value_or(pendingRequests.end());
        pendingRequests.splice(where, pendingRequests, it);
        it = std::prev(where);
        lastUnqueuedIterator = it;
        break;
    }
    }
}

//  from src/corelib/io/qioring.cpp, line 86, as local:qioring.cpp:DetectResult
namespace QtPrivate {
template <typename T>
using DetectResult = decltype(std::declval<const T &>().result);
}  // namespace QtPrivate

//  from src/corelib/io/qioring.cpp, line 89, as local:qioring.cpp:HasResultMember
namespace QtPrivate {
template <typename T>
constexpr bool HasResultMember = qxp::is_detected_v<DetectResult, T>;
}  // namespace QtPrivate

//  from src/corelib/io/qioring.cpp, line 93, as _ZN7QIORing18setFileErrorResultERNS_18GenericRequestTypeEN11QFileDevice9FileErrorE
inline void QIORing::setFileErrorResult(QIORing::GenericRequestType &req, QFileDevice::FileError error)
{
    invokeOnOp(req, [error](auto *concreteRequest) {
        if constexpr (QtPrivate::HasResultMember<decltype(*concreteRequest)>)
            setFileErrorResult(*concreteRequest, error);
    });
}

//  from src/corelib/io/qioring.cpp, line 101, as _ZN7QIORing22finishRequestWithErrorERNS_18GenericRequestTypeEN11QFileDevice9FileErrorE
inline void QIORing::finishRequestWithError(QIORing::GenericRequestType &req, QFileDevice::FileError error)
{
    invokeOnOp(req, [error](auto *concreteRequest) {
        if constexpr (QtPrivate::HasResultMember<decltype(*concreteRequest)>)
            setFileErrorResult(*concreteRequest, error);
        invokeCallback(*concreteRequest);
    });
}
//  -----------------------------------------------------------------------

//  QIORing::QIORing(quint32 submissionQueueSize, quint32
//      completionQueueSize)
extern "C" Q_DECL_EXPORT
QIORing *ritual_ZN7QIORingC1Ejj(
    quint32 submissionQueueSize,
    quint32 completionQueueSize) {
  return new QIORing(submissionQueueSize, completionQueueSize);
}

//  QIORing::~QIORing()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QIORingD1Ev(QIORing *self) {
  delete self;
}

//  QIORing *QIORing::sharedInstance()
extern "C" Q_DECL_EXPORT
QIORing *ritual_ZN7QIORing14sharedInstanceEv() {
  return QIORing::sharedInstance();
}

//  bool QIORing::ensureInitialized()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QIORing17ensureInitializedEv(QIORing *self) {
  return self->ensureInitialized();
}

//  bool QIORing::supportsOperation(Operation op)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QIORing17supportsOperationEN9QtPrivate9OperationE(
    QIORing::Operation op) {
  return QIORing::supportsOperation(op);
}

//  void QIORing::submitRequests()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QIORing14submitRequestsEv(QIORing *self) {
  self->submitRequests();
}

//  bool QIORing::waitForRequest(RequestHandle handle, QDeadlineTimer
//      deadline)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QIORing14waitForRequestEPNS_16RequestHandleTagE14QDeadlineTimer(
    QIORing *self,
    QIORing::RequestHandle handle,
    const QDeadlineTimer *deadline) {
  return self->waitForRequest(handle, *deadline);
}

//  quint32 QIORing::submissionQueueSize() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK7QIORing19submissionQueueSizeEv(const QIORing *self) {
  return self->submissionQueueSize();
}

//  quint32 QIORing::completionQueueSize() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK7QIORing19completionQueueSizeEv(const QIORing *self) {
  return self->completionQueueSize();
}

//  bool QIORing::initializeIORing()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QIORing16initializeIORingEv(QIORing *self) {
  return self->initializeIORing();
}

//  QueuedRequestStatus QIORing::queueRequestInternal(GenericRequestType
//      &request)
extern "C" Q_DECL_EXPORT
QIORing::QueuedRequestStatus ritual_ZN7QIORing20queueRequestInternalERNS_18GenericRequestTypeE(
    QIORing *self,
    QIORing::GenericRequestType *request) {
  return self->queueRequestInternal(*request);
}

//  bool QIORing::isResultFailure(NativeResultType result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QIORing15isResultFailureEi(QIORing::NativeResultType result) {
  return QIORing::isResultFailure(result);
}

//  ReadWriteStatus QIORing::handleReadCompletion(size_t value,
//      QSpan<std::byte> *destinations, void *voidExtra, SetResultFn
//      setResult)
extern "C" Q_DECL_EXPORT
QIORing::ReadWriteStatus ritual_ZN7QIORing20handleReadCompletionEmP5QSpanISt4byteLm18446744073709551615EEPvN3qxp12function_refIJFxxEEEE(
    size_t value,
    QSpan<std::byte> *destinations,
    void *voidExtra,
    const QIORing::SetResultFn *setResult) {
  return QIORing::handleReadCompletion(
      value,
      destinations,
      voidExtra,
      *setResult);
}

//  ReadWriteStatus QIORing::handleWriteCompletion(size_t value, const
//      QSpan<const std::byte> *sources, void *voidExtra, SetResultFn
//      setResult)
extern "C" Q_DECL_EXPORT
QIORing::ReadWriteStatus ritual_ZN7QIORing21handleWriteCompletionEmPK5QSpanIKSt4byteLm18446744073709551615EEPvN3qxp12function_refIJFxxEEEE(
    size_t value,
    const QSpan<const std::byte> *sources,
    void *voidExtra,
    const QIORing::SetResultFn *setResult) {
  return QIORing::handleWriteCompletion(
      value,
      sources,
      voidExtra,
      *setResult);
}

//  void QIORing::finalizeReadWriteCompletion(GenericRequestType *request,
//      ReadWriteStatus rwstatus)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QIORing27finalizeReadWriteCompletionEPNS_18GenericRequestTypeENS_15ReadWriteStatusE(
    QIORing *self,
    QIORing::GenericRequestType *request,
    QIORing::ReadWriteStatus rwstatus) {
  self->finalizeReadWriteCompletion(request, rwstatus);
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  reads the data member quint32 QIORing::sqEntries
extern "C" Q_DECL_EXPORT
quint32 ritual_get_7QIORing9sqEntries(QIORing *self) {
  return self->sqEntries;
}

//  writes the data member quint32 QIORing::sqEntries
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing9sqEntries(QIORing *self, quint32 value) {
  self->sqEntries = value;
}

//  reads the data member quint32 QIORing::cqEntries
extern "C" Q_DECL_EXPORT
quint32 ritual_get_7QIORing9cqEntries(QIORing *self) {
  return self->cqEntries;
}

//  writes the data member quint32 QIORing::cqEntries
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing9cqEntries(QIORing *self, quint32 value) {
  self->cqEntries = value;
}

//  reads the data member quint32 QIORing::inFlightRequests
extern "C" Q_DECL_EXPORT
quint32 ritual_get_7QIORing16inFlightRequests(QIORing *self) {
  return self->inFlightRequests;
}

//  writes the data member quint32 QIORing::inFlightRequests
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing16inFlightRequests(QIORing *self, quint32 value) {
  self->inFlightRequests = value;
}

//  reads the data member quint32 QIORing::unstagedRequests
extern "C" Q_DECL_EXPORT
quint32 ritual_get_7QIORing16unstagedRequests(QIORing *self) {
  return self->unstagedRequests;
}

//  writes the data member quint32 QIORing::unstagedRequests
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing16unstagedRequests(QIORing *self, quint32 value) {
  self->unstagedRequests = value;
}

//  reads the data member bool QIORing::stagePending
extern "C" Q_DECL_EXPORT
bool ritual_get_7QIORing12stagePending(QIORing *self) {
  return self->stagePending;
}

//  writes the data member bool QIORing::stagePending
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing12stagePending(QIORing *self, bool value) {
  self->stagePending = value;
}

//  reads the data member bool QIORing::preparingRequests
extern "C" Q_DECL_EXPORT
bool ritual_get_7QIORing17preparingRequests(QIORing *self) {
  return self->preparingRequests;
}

//  writes the data member bool QIORing::preparingRequests
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing17preparingRequests(QIORing *self, bool value) {
  self->preparingRequests = value;
}

//  reads the data member qsizetype QIORing::ongoingSplitOperations
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_7QIORing22ongoingSplitOperations(QIORing *self) {
  return self->ongoingSplitOperations;
}

//  writes the data member qsizetype QIORing::ongoingSplitOperations
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing22ongoingSplitOperations(
    QIORing *self,
    qsizetype value) {
  self->ongoingSplitOperations = value;
}

#if defined(Q_OS_LINUX)
//  reads the data member void * QIORing::submissionQueue
extern "C" Q_DECL_EXPORT
void *ritual_get_7QIORing15submissionQueue(QIORing *self) {
  return self->submissionQueue;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member void * QIORing::submissionQueue
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing15submissionQueue(QIORing *self, void *value) {
  self->submissionQueue = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member io_uring_sqe * QIORing::submissionQueueEntries
extern "C" Q_DECL_EXPORT
io_uring_sqe *ritual_get_7QIORing22submissionQueueEntries(QIORing *self) {
  return self->submissionQueueEntries;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member io_uring_sqe * QIORing::submissionQueueEntries
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing22submissionQueueEntries(
    QIORing *self,
    io_uring_sqe *value) {
  self->submissionQueueEntries = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member const io_uring_cqe *
//      QIORing::completionQueueEntries
extern "C" Q_DECL_EXPORT
const io_uring_cqe *ritual_get_7QIORing22completionQueueEntries(
    QIORing *self) {
  return self->completionQueueEntries;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member const io_uring_cqe *
//      QIORing::completionQueueEntries
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing22completionQueueEntries(
    QIORing *self,
    const io_uring_cqe *value) {
  self->completionQueueEntries = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member const quint32 * QIORing::sqHead
extern "C" Q_DECL_EXPORT
const quint32 *ritual_get_7QIORing6sqHead(QIORing *self) {
  return self->sqHead;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member const quint32 * QIORing::sqHead
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing6sqHead(QIORing *self, const quint32 *value) {
  self->sqHead = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member const quint32 * QIORing::sqIndexMask
extern "C" Q_DECL_EXPORT
const quint32 *ritual_get_7QIORing11sqIndexMask(QIORing *self) {
  return self->sqIndexMask;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member const quint32 * QIORing::sqIndexMask
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing11sqIndexMask(QIORing *self, const quint32 *value) {
  self->sqIndexMask = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member const quint32 * QIORing::cqTail
extern "C" Q_DECL_EXPORT
const quint32 *ritual_get_7QIORing6cqTail(QIORing *self) {
  return self->cqTail;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member const quint32 * QIORing::cqTail
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing6cqTail(QIORing *self, const quint32 *value) {
  self->cqTail = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member const quint32 * QIORing::cqIndexMask
extern "C" Q_DECL_EXPORT
const quint32 *ritual_get_7QIORing11cqIndexMask(QIORing *self) {
  return self->cqIndexMask;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member const quint32 * QIORing::cqIndexMask
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing11cqIndexMask(QIORing *self, const quint32 *value) {
  self->cqIndexMask = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member bool QIORing::flushInProgress
extern "C" Q_DECL_EXPORT
bool ritual_get_7QIORing15flushInProgress(QIORing *self) {
  return self->flushInProgress;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member bool QIORing::flushInProgress
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing15flushInProgress(QIORing *self, bool value) {
  self->flushInProgress = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member int QIORing::io_uringFd
extern "C" Q_DECL_EXPORT
int ritual_get_7QIORing10io_uringFd(QIORing *self) {
  return self->io_uringFd;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member int QIORing::io_uringFd
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing10io_uringFd(QIORing *self, int value) {
  self->io_uringFd = value;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  reads the data member int QIORing::eventDescriptor
extern "C" Q_DECL_EXPORT
int ritual_get_7QIORing15eventDescriptor(QIORing *self) {
  return self->eventDescriptor;
}
#endif  // defined(Q_OS_LINUX)

#if defined(Q_OS_LINUX)
//  writes the data member int QIORing::eventDescriptor
extern "C" Q_DECL_EXPORT
void ritual_set_7QIORing15eventDescriptor(QIORing *self, int value) {
  self->eventDescriptor = value;
}
#endif  // defined(Q_OS_LINUX)

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
