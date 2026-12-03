//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbuffer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbuffer.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QBuffer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQBuffer : QBuffer {
  using QBuffer::connectNotify;
  using QBuffer::disconnectNotify;
  using QBuffer::readData;
};

//  A QBuffer that Python can take functions over in. Every QBuffer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQBufferCall0)(const void *, int, int *);
typedef void (*CuteQBufferCall1)(const void *, int *);
typedef qint64 (*CuteQBufferCall2)(const void *, int *);
typedef qint64 (*CuteQBufferCall3)(const void *, int *);
typedef bool (*CuteQBufferCall4)(const void *, qint64, int *);
typedef bool (*CuteQBufferCall5)(const void *, int *);
typedef bool (*CuteQBufferCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef qint64 (*CuteQBufferCall9)(const void *, char *, qint64, int *);
typedef bool (*CuteQBufferCall10)(const void *, int *);
typedef bool (*CuteQBufferCall11)(const void *, int *);
typedef qint64 (*CuteQBufferCall12)(const void *, int *);
typedef qint64 (*CuteQBufferCall13)(const void *, int *);
typedef bool (*CuteQBufferCall14)(const void *, int, int *);
typedef bool (*CuteQBufferCall15)(const void *, int, int *);
typedef qint64 (*CuteQBufferCall16)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQBufferCall17)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBufferCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBufferCall19)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall20)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall21)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall22)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBuffer : public QBuffer {
public:
  using QBuffer::QBuffer;
  void *taken[23] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QBuffer::open(OpenMode openMode)
  bool open(QIODeviceBase::OpenMode openMode) override {
    if (taken[0]) {
      int handled = 0;
      CuteQBufferCall0 call = reinterpret_cast<CuteQBufferCall0>(taken[0]);
      bool given = call(this, static_cast<int>(openMode.toInt()), &handled);
      if (handled) return given;
    }
    return QBuffer::open(openMode);
  }

  //  void QBuffer::close()
  void close() override {
    if (taken[1]) {
      int handled = 0;
      CuteQBufferCall1 call = reinterpret_cast<CuteQBufferCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QBuffer::close();
  }

  //  qint64 QBuffer::size() const
  qint64 size() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQBufferCall2 call = reinterpret_cast<CuteQBufferCall2>(taken[2]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QBuffer::size();
  }

  //  qint64 QBuffer::pos() const
  qint64 pos() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQBufferCall3 call = reinterpret_cast<CuteQBufferCall3>(taken[3]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QBuffer::pos();
  }

  //  bool QBuffer::seek(qint64 off)
  bool seek(qint64 off) override {
    if (taken[4]) {
      int handled = 0;
      CuteQBufferCall4 call = reinterpret_cast<CuteQBufferCall4>(taken[4]);
      bool given = call(this, off, &handled);
      if (handled) return given;
    }
    return QBuffer::seek(off);
  }

  //  bool QBuffer::atEnd() const
  bool atEnd() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQBufferCall5 call = reinterpret_cast<CuteQBufferCall5>(taken[5]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QBuffer::atEnd();
  }

  //  bool QBuffer::canReadLine() const
  bool canReadLine() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQBufferCall6 call = reinterpret_cast<CuteQBufferCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QBuffer::canReadLine();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QBuffer::connectNotify(const QMetaMethod &a0)
  void connectNotify(const QMetaMethod &a0) override {
    if (taken[7]) {
      int handled = 0;
      CuteQBufferCall7 call = reinterpret_cast<CuteQBufferCall7>(taken[7]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QBuffer::connectNotify(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QBuffer::disconnectNotify(const QMetaMethod &a0)
  void disconnectNotify(const QMetaMethod &a0) override {
    if (taken[8]) {
      int handled = 0;
      CuteQBufferCall8 call = reinterpret_cast<CuteQBufferCall8>(taken[8]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QBuffer::disconnectNotify(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  qint64 QBuffer::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[9]) {
      int handled = 0;
      CuteQBufferCall9 call = reinterpret_cast<CuteQBufferCall9>(taken[9]);
      qint64 given = call(this, data, maxlen, &handled);
      if (handled) return given;
    }
    return QBuffer::readData(data, maxlen);
  }

  //  bool QIODevice::isSequential() const
  bool isSequential() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQBufferCall10 call = reinterpret_cast<CuteQBufferCall10>(taken[10]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::isSequential();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[11]) {
      int handled = 0;
      CuteQBufferCall11 call = reinterpret_cast<CuteQBufferCall11>(taken[11]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[12]) {
      int handled = 0;
      CuteQBufferCall12 call = reinterpret_cast<CuteQBufferCall12>(taken[12]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::bytesAvailable();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[13]) {
      int handled = 0;
      CuteQBufferCall13 call = reinterpret_cast<CuteQBufferCall13>(taken[13]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[14]) {
      int handled = 0;
      CuteQBufferCall14 call = reinterpret_cast<CuteQBufferCall14>(taken[14]);
      bool given = call(this, msecs, &handled);
      if (handled) return given;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[15]) {
      int handled = 0;
      CuteQBufferCall15 call = reinterpret_cast<CuteQBufferCall15>(taken[15]);
      bool given = call(this, msecs, &handled);
      if (handled) return given;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[16]) {
      int handled = 0;
      CuteQBufferCall16 call = reinterpret_cast<CuteQBufferCall16>(taken[16]);
      qint64 given = call(this, data, maxlen, &handled);
      if (handled) return given;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[17]) {
      int handled = 0;
      CuteQBufferCall17 call = reinterpret_cast<CuteQBufferCall17>(taken[17]);
      qint64 given = call(this, maxSize, &handled);
      if (handled) return given;
    }
    return QIODevice::skipData(maxSize);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQBufferCall18 call = reinterpret_cast<CuteQBufferCall18>(taken[18]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      CuteQBufferCall19 call = reinterpret_cast<CuteQBufferCall19>(taken[19]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      CuteQBufferCall20 call = reinterpret_cast<CuteQBufferCall20>(taken[20]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[21]) {
      int handled = 0;
      CuteQBufferCall21 call = reinterpret_cast<CuteQBufferCall21>(taken[21]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQBufferCall22 call = reinterpret_cast<CuteQBufferCall22>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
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
    return cuteClassMeta ? cuteClassMeta : QBuffer::metaObject();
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
    return QBuffer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

#if !defined(QT_NO_QOBJECT)
//  const QMetaObject *QBuffer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QBuffer10metaObjectEv(const QBuffer *self) {
  return self->metaObject();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void *QBuffer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QBuffer11qt_metacastEPKc(QBuffer *self, const char *a0) {
  return self->qt_metacast(a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  int QBuffer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QBuffer11qt_metacallEN11QMetaObject4CallEiPPv(
    QBuffer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QString QBuffer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QBuffer2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QBuffer::tr(s, c, n));
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QBuffer::QBuffer(QObject *parent)
extern "C" Q_DECL_EXPORT
QBuffer *ritual_ZN7QBufferC1EP7QObject(QObject *parent) {
  return new CuteQBuffer(parent);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QBuffer::QBuffer(QByteArray *buf, QObject *parent)
extern "C" Q_DECL_EXPORT
QBuffer *ritual_ZN7QBufferC1EP10QByteArrayP7QObject(
    QByteArray *buf,
    QObject *parent) {
  return new CuteQBuffer(buf, parent);
}
#endif  // !defined(QT_NO_QOBJECT)

//  QBuffer::~QBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBufferD1Ev(QBuffer *self) {
  delete self;
}

//  QByteArray &QBuffer::buffer()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN7QBuffer6bufferEv(QBuffer *self) {
  return &(self->buffer());
}

//  const QByteArray &QBuffer::buffer() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK7QBuffer6bufferEv(const QBuffer *self) {
  return new QByteArray(self->buffer());
}

//  void QBuffer::setBuffer(QByteArray *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBuffer9setBufferEP10QByteArray(
    QBuffer *self,
    QByteArray *a) {
  self->setBuffer(a);
}

//  void QBuffer::setData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBuffer7setDataERK10QByteArray(
    QBuffer *self,
    const QByteArray *data) {
  self->setData(*data);
}

//  void QBuffer::setData(const char *data, qsizetype len)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBuffer7setDataEPKcx(
    QBuffer *self,
    const char *data,
    qsizetype len) {
  self->setData(data, len);
}

//  const QByteArray &QBuffer::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK7QBuffer4dataEv(const QBuffer *self) {
  return new QByteArray(self->data());
}

//  bool QBuffer::open(OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QBuffer4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QBuffer *self,
    int openMode) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QBuffer::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBuffer5closeEv(QBuffer *self) {
  self->close();
}

//  qint64 QBuffer::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK7QBuffer4sizeEv(const QBuffer *self) {
  return self->size();
}

//  qint64 QBuffer::pos() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK7QBuffer3posEv(const QBuffer *self) {
  return self->pos();
}

//  bool QBuffer::seek(qint64 off)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QBuffer4seekEx(QBuffer *self, qint64 off) {
  return self->seek(off);
}

//  bool QBuffer::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QBuffer5atEndEv(const QBuffer *self) {
  return self->atEnd();
}

//  bool QBuffer::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QBuffer11canReadLineEv(const QBuffer *self) {
  return self->canReadLine();
}

#if !defined(QT_NO_QOBJECT)
//  void QBuffer::connectNotify(const QMetaMethod &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBuffer13connectNotifyERK11QMetaMethod(
    QBuffer *self,
    const QMetaMethod *a0) {
  self->connectNotify(*a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QBuffer::disconnectNotify(const QMetaMethod &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBuffer16disconnectNotifyERK11QMetaMethod(
    QBuffer *self,
    const QMetaMethod *a0) {
  self->disconnectNotify(*a0);
}
#endif  // !defined(QT_NO_QOBJECT)

//  qint64 QBuffer::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN7QBuffer8readDataEPcx(
    QBuffer *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  qint64 QBuffer::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN7QBuffer9writeDataEPKcx(
    QBuffer *self,
    const char *data,
    qint64 len) {
  return self->writeData(data, len);
}

//  QBufferPrivate *QBuffer::d_func()
extern "C" Q_DECL_EXPORT
QBufferPrivate *ritual_ZN7QBuffer6d_funcEv(QBuffer *self) {
  return self->d_func();
}

//  const QBufferPrivate *QBuffer::d_func() const
extern "C" Q_DECL_EXPORT
const QBufferPrivate *ritual_ZNK7QBuffer6d_funcEv(const QBuffer *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQBuffer, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBuffer(QBuffer *self, const char *key, void *call) {
  return static_cast<CuteQBuffer *>(self)->take(key, call);
}

//  the method list moc wrote for QBuffer, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBuffer() {
  return &QBuffer::staticMetaObject;
}

//  bool QBuffer::open(OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QBuffer4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QBuffer *self,
    int openMode) {
  return self->QBuffer::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QBuffer::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QBuffer5closeEv(QBuffer *self) {
  self->QBuffer::close();
}

//  qint64 QBuffer::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK7QBuffer4sizeEv(const QBuffer *self) {
  return self->QBuffer::size();
}

//  qint64 QBuffer::pos() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK7QBuffer3posEv(const QBuffer *self) {
  return self->QBuffer::pos();
}

//  bool QBuffer::seek(qint64 off)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QBuffer4seekEx(QBuffer *self, qint64 off) {
  return self->QBuffer::seek(off);
}

//  bool QBuffer::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK7QBuffer5atEndEv(const QBuffer *self) {
  return self->QBuffer::atEnd();
}

//  bool QBuffer::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK7QBuffer11canReadLineEv(const QBuffer *self) {
  return self->QBuffer::canReadLine();
}

#if !defined(QT_NO_QOBJECT)
//  void QBuffer::connectNotify(const QMetaMethod &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QBuffer13connectNotifyERK11QMetaMethod(
    QBuffer *self,
    const QMetaMethod *a0) {
  static_cast<OwnQBuffer *>(self)->OwnQBuffer::connectNotify(*a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QBuffer::disconnectNotify(const QMetaMethod &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QBuffer16disconnectNotifyERK11QMetaMethod(
    QBuffer *self,
    const QMetaMethod *a0) {
  static_cast<OwnQBuffer *>(self)->OwnQBuffer::disconnectNotify(*a0);
}
#endif  // !defined(QT_NO_QOBJECT)

//  qint64 QBuffer::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN7QBuffer8readDataEPcx(
    QBuffer *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQBuffer *>(self)->OwnQBuffer::readData(data, maxlen);
}
