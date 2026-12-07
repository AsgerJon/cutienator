//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qiodevice_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qiodevice.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QIODevicePrivate that Python can take functions over in. Every QIODevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQIODevicePrivateCall0)(const void *, char, int *);
typedef qint64 (*CuteQIODevicePrivateCall1)(const void *, char *, qint64, int *);
typedef const QByteArray * (*CuteQIODevicePrivateCall2)(const void *, qint64, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQIODevicePrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQIODevicePrivate : public QIODevicePrivate {
public:
  using QIODevicePrivate::QIODevicePrivate;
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
      CuteQIODevicePrivateCall0 call = reinterpret_cast<CuteQIODevicePrivateCall0>(taken[0]);
      bool given = call(this, c, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::putCharHelper(c);
  }

  //  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
  qint64 peek(char *data, qint64 maxSize) override {
    if (taken[1]) {
      int handled = 0;
      CuteQIODevicePrivateCall1 call = reinterpret_cast<CuteQIODevicePrivateCall1>(taken[1]);
      qint64 given = call(this, data, maxSize, &handled);
      if (handled) return given;
    }
    return QIODevicePrivate::peek(data, maxSize);
  }

  //  QByteArray QIODevicePrivate::peek(qint64 maxSize)
  QByteArray peek(qint64 maxSize) override {
    if (taken[2]) {
      int handled = 0;
      CuteQIODevicePrivateCall2 call = reinterpret_cast<CuteQIODevicePrivateCall2>(taken[2]);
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
      CuteQIODevicePrivateCall3 call = reinterpret_cast<CuteQIODevicePrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QIODevice *QIODevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN16QIODevicePrivate6q_funcEv(QIODevicePrivate *self) {
  return self->q_func();
}

//  const QIODevice *QIODevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QIODevice *ritual_ZNK16QIODevicePrivate6q_funcEv(
    const QIODevicePrivate *self) {
  return self->q_func();
}

//  QIODevicePrivate::QIODevicePrivate(decltype(QObjectPrivateVersion)
//      version)
extern "C" Q_DECL_EXPORT
QIODevicePrivate *ritual_ZN16QIODevicePrivateC1E16QtPrivate_6_12_0(
    decltype(QObjectPrivateVersion) version) {
  return new CuteQIODevicePrivate(version);
}

//  QIODevicePrivate::~QIODevicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QIODevicePrivateD1Ev(QIODevicePrivate *self) {
  delete self;
}

//  bool QIODevicePrivate::putCharHelper(char c)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QIODevicePrivate13putCharHelperEc(
    QIODevicePrivate *self,
    char c) {
  return self->putCharHelper(c);
}

//  bool QIODevicePrivate::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QIODevicePrivate12isSequentialEv(
    const QIODevicePrivate *self) {
  return self->isSequential();
}

//  bool QIODevicePrivate::isBufferEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QIODevicePrivate13isBufferEmptyEv(
    const QIODevicePrivate *self) {
  return self->isBufferEmpty();
}

//  bool QIODevicePrivate::allWriteBuffersEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QIODevicePrivate20allWriteBuffersEmptyEv(
    const QIODevicePrivate *self) {
  return self->allWriteBuffersEmpty();
}

//  void QIODevicePrivate::seekBuffer(qint64 newPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QIODevicePrivate10seekBufferEx(
    QIODevicePrivate *self,
    qint64 newPos) {
  self->seekBuffer(newPos);
}

//  void QIODevicePrivate::setCurrentReadChannel(int channel)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QIODevicePrivate21setCurrentReadChannelEi(
    QIODevicePrivate *self,
    int channel) {
  self->setCurrentReadChannel(channel);
}

//  void QIODevicePrivate::setCurrentWriteChannel(int channel)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QIODevicePrivate22setCurrentWriteChannelEi(
    QIODevicePrivate *self,
    int channel) {
  self->setCurrentWriteChannel(channel);
}

//  void QIODevicePrivate::setReadChannelCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QIODevicePrivate19setReadChannelCountEi(
    QIODevicePrivate *self,
    int count) {
  self->setReadChannelCount(count);
}

//  void QIODevicePrivate::setWriteChannelCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QIODevicePrivate20setWriteChannelCountEi(
    QIODevicePrivate *self,
    int count) {
  self->setWriteChannelCount(count);
}

//  qint64 QIODevicePrivate::read(char *data, qint64 maxSize, bool peeking)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QIODevicePrivate4readEPcxb(
    QIODevicePrivate *self,
    char *data,
    qint64 maxSize,
    bool peeking) {
  return self->read(data, maxSize, peeking);
}

//  qint64 QIODevicePrivate::readLine(char *data, qint64 maxSize,
//      ReadLineOption option)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QIODevicePrivate8readLineEPcxNS_14ReadLineOptionE(
    QIODevicePrivate *self,
    char *data,
    qint64 maxSize,
    QIODevicePrivate::ReadLineOption option) {
  return self->readLine(data, maxSize, option);
}

//  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QIODevicePrivate4peekEPcx(
    QIODevicePrivate *self,
    char *data,
    qint64 maxSize) {
  return self->peek(data, maxSize);
}

//  QByteArray QIODevicePrivate::peek(qint64 maxSize)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN16QIODevicePrivate4peekEx(
    QIODevicePrivate *self,
    qint64 maxSize) {
  return new QByteArray(self->peek(maxSize));
}

//  qint64 QIODevicePrivate::skipByReading(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QIODevicePrivate13skipByReadingEx(
    QIODevicePrivate *self,
    qint64 maxSize) {
  return self->skipByReading(maxSize);
}

//  qint64 QIODevicePrivate::skipLine()
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN16QIODevicePrivate8skipLineEv(QIODevicePrivate *self) {
  return self->skipLine();
}

//  void QIODevicePrivate::write(const char *data, qint64 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QIODevicePrivate5writeEPKcx(
    QIODevicePrivate *self,
    const char *data,
    qint64 size) {
  self->write(data, size);
}

//  bool QIODevicePrivate::isWriteChunkCached(const char *data, qint64 size)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QIODevicePrivate18isWriteChunkCachedEPKcx(
    const QIODevicePrivate *self,
    const char *data,
    qint64 size) {
  return self->isWriteChunkCached(data, size);
}

//  a Python function taken by a CuteQIODevicePrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QIODevicePrivate(
    QIODevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQIODevicePrivate *>(self)->take(key, call);
}

//  bool QIODevicePrivate::putCharHelper(char c)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QIODevicePrivate13putCharHelperEc(
    QIODevicePrivate *self,
    char c) {
  return self->QIODevicePrivate::putCharHelper(c);
}

//  qint64 QIODevicePrivate::peek(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN16QIODevicePrivate4peekEPcx(
    QIODevicePrivate *self,
    char *data,
    qint64 maxSize) {
  return self->QIODevicePrivate::peek(data, maxSize);
}

//  QByteArray QIODevicePrivate::peek(qint64 maxSize)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZN16QIODevicePrivate4peekEx(
    QIODevicePrivate *self,
    qint64 maxSize) {
  return new QByteArray(self->QIODevicePrivate::peek(maxSize));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member qint64 QIODevicePrivate::pos
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QIODevicePrivate3pos(QIODevicePrivate *self) {
  return self->pos;
}

//  writes the data member qint64 QIODevicePrivate::pos
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate3pos(
    QIODevicePrivate *self,
    qint64 value) {
  self->pos = value;
}

//  reads the data member qint64 QIODevicePrivate::devicePos
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QIODevicePrivate9devicePos(QIODevicePrivate *self) {
  return self->devicePos;
}

//  writes the data member qint64 QIODevicePrivate::devicePos
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate9devicePos(
    QIODevicePrivate *self,
    qint64 value) {
  self->devicePos = value;
}

//  reads the data member qint64 QIODevicePrivate::transactionPos
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QIODevicePrivate14transactionPos(
    QIODevicePrivate *self) {
  return self->transactionPos;
}

//  writes the data member qint64 QIODevicePrivate::transactionPos
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate14transactionPos(
    QIODevicePrivate *self,
    qint64 value) {
  self->transactionPos = value;
}

//  reads the data member QRingBufferRef QIODevicePrivate::buffer
extern "C" Q_DECL_EXPORT
QIODevicePrivate::QRingBufferRef *ritual_get_16QIODevicePrivate6buffer(
    QIODevicePrivate *self) {
  return &self->buffer;
}

//  writes the data member QRingBufferRef QIODevicePrivate::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate6buffer(
    QIODevicePrivate *self,
    const QIODevicePrivate::QRingBufferRef *value) {
  self->buffer = *value;
}

//  reads the data member QRingBufferRef QIODevicePrivate::writeBuffer
extern "C" Q_DECL_EXPORT
QIODevicePrivate::QRingBufferRef *ritual_get_16QIODevicePrivate11writeBuffer(
    QIODevicePrivate *self) {
  return &self->writeBuffer;
}

//  writes the data member QRingBufferRef QIODevicePrivate::writeBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate11writeBuffer(
    QIODevicePrivate *self,
    const QIODevicePrivate::QRingBufferRef *value) {
  self->writeBuffer = *value;
}

//  reads the data member const QByteArray *
//      QIODevicePrivate::currentWriteChunk
extern "C" Q_DECL_EXPORT
const QByteArray *ritual_get_16QIODevicePrivate17currentWriteChunk(
    QIODevicePrivate *self) {
  return self->currentWriteChunk;
}

//  writes the data member const QByteArray *
//      QIODevicePrivate::currentWriteChunk
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate17currentWriteChunk(
    QIODevicePrivate *self,
    const QByteArray *value) {
  self->currentWriteChunk = value;
}

//  reads the data member int QIODevicePrivate::readChannelCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QIODevicePrivate16readChannelCount(QIODevicePrivate *self) {
  return self->readChannelCount;
}

//  writes the data member int QIODevicePrivate::readChannelCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate16readChannelCount(
    QIODevicePrivate *self,
    int value) {
  self->readChannelCount = value;
}

//  reads the data member int QIODevicePrivate::writeChannelCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QIODevicePrivate17writeChannelCount(
    QIODevicePrivate *self) {
  return self->writeChannelCount;
}

//  writes the data member int QIODevicePrivate::writeChannelCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate17writeChannelCount(
    QIODevicePrivate *self,
    int value) {
  self->writeChannelCount = value;
}

//  reads the data member int QIODevicePrivate::currentReadChannel
extern "C" Q_DECL_EXPORT
int ritual_get_16QIODevicePrivate18currentReadChannel(
    QIODevicePrivate *self) {
  return self->currentReadChannel;
}

//  writes the data member int QIODevicePrivate::currentReadChannel
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate18currentReadChannel(
    QIODevicePrivate *self,
    int value) {
  self->currentReadChannel = value;
}

//  reads the data member int QIODevicePrivate::currentWriteChannel
extern "C" Q_DECL_EXPORT
int ritual_get_16QIODevicePrivate19currentWriteChannel(
    QIODevicePrivate *self) {
  return self->currentWriteChannel;
}

//  writes the data member int QIODevicePrivate::currentWriteChannel
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate19currentWriteChannel(
    QIODevicePrivate *self,
    int value) {
  self->currentWriteChannel = value;
}

//  reads the data member int QIODevicePrivate::readBufferChunkSize
extern "C" Q_DECL_EXPORT
int ritual_get_16QIODevicePrivate19readBufferChunkSize(
    QIODevicePrivate *self) {
  return self->readBufferChunkSize;
}

//  writes the data member int QIODevicePrivate::readBufferChunkSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate19readBufferChunkSize(
    QIODevicePrivate *self,
    int value) {
  self->readBufferChunkSize = value;
}

//  reads the data member int QIODevicePrivate::writeBufferChunkSize
extern "C" Q_DECL_EXPORT
int ritual_get_16QIODevicePrivate20writeBufferChunkSize(
    QIODevicePrivate *self) {
  return self->writeBufferChunkSize;
}

//  writes the data member int QIODevicePrivate::writeBufferChunkSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate20writeBufferChunkSize(
    QIODevicePrivate *self,
    int value) {
  self->writeBufferChunkSize = value;
}

//  reads the data member QString QIODevicePrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QIODevicePrivate11errorString(QIODevicePrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QIODevicePrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate11errorString(
    QIODevicePrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QIODevice::OpenMode QIODevicePrivate::openMode
extern "C" Q_DECL_EXPORT
int ritual_get_16QIODevicePrivate8openMode(QIODevicePrivate *self) {
  return static_cast<int>(self->openMode.toInt());
}

//  writes the data member QIODevice::OpenMode QIODevicePrivate::openMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate8openMode(
    QIODevicePrivate *self,
    int value) {
  self->openMode = QFlags<QIODeviceBase::OpenModeFlag>::fromInt(value);
}

//  reads the data member bool QIODevicePrivate::transactionStarted
extern "C" Q_DECL_EXPORT
bool ritual_get_16QIODevicePrivate18transactionStarted(
    QIODevicePrivate *self) {
  return self->transactionStarted;
}

//  writes the data member bool QIODevicePrivate::transactionStarted
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate18transactionStarted(
    QIODevicePrivate *self,
    bool value) {
  self->transactionStarted = value;
}

//  reads the data member bool QIODevicePrivate::baseReadLineDataCalled
extern "C" Q_DECL_EXPORT
bool ritual_get_16QIODevicePrivate22baseReadLineDataCalled(
    QIODevicePrivate *self) {
  return self->baseReadLineDataCalled;
}

//  writes the data member bool QIODevicePrivate::baseReadLineDataCalled
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate22baseReadLineDataCalled(
    QIODevicePrivate *self,
    bool value) {
  self->baseReadLineDataCalled = value;
}

//  reads the data member AccessMode QIODevicePrivate::accessMode
extern "C" Q_DECL_EXPORT
QIODevicePrivate::AccessMode ritual_get_16QIODevicePrivate10accessMode(
    QIODevicePrivate *self) {
  return self->accessMode;
}

//  writes the data member AccessMode QIODevicePrivate::accessMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QIODevicePrivate10accessMode(
    QIODevicePrivate *self,
    QIODevicePrivate::AccessMode value) {
  self->accessMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QIODevicePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIODevicePrivate() {
  return new QMetaType(QMetaType::fromType<QIODevicePrivate>());
}
