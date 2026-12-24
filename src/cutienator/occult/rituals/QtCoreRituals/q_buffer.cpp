//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbuffer.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQBuffer', 'CutePlacedQBuffer', 'ritual_cute_placed_size_QBuffer',
//  'ritual_cute_place_QBuffer', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <new>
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
  using QBuffer::writeData;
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
typedef qint64 (*CuteQBufferCall10)(const void *, const char *, qint64, int *);
typedef bool (*CuteQBufferCall11)(const void *, int *);
typedef bool (*CuteQBufferCall12)(const void *, int *);
typedef qint64 (*CuteQBufferCall13)(const void *, int *);
typedef qint64 (*CuteQBufferCall14)(const void *, int *);
typedef bool (*CuteQBufferCall15)(const void *, int, int *);
typedef bool (*CuteQBufferCall16)(const void *, int, int *);
typedef qint64 (*CuteQBufferCall17)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQBufferCall18)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBufferCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBufferCall20)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall21)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall22)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBufferCall23)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBuffer : public QBuffer {
public:
  using QBuffer::QBuffer;
  void *taken[24] = {};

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
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[18] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QBuffer::open(OpenMode openMode)
  bool open(QIODeviceBase::OpenMode openMode) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQBufferCall0 cuteCall = reinterpret_cast<CuteQBufferCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::open(openMode);
  }

  //  void QBuffer::close()
  void close() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQBufferCall1 cuteCall = reinterpret_cast<CuteQBufferCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QBuffer::close();
  }

  //  qint64 QBuffer::size() const
  qint64 size() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQBufferCall2 cuteCall = reinterpret_cast<CuteQBufferCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::size();
  }

  //  qint64 QBuffer::pos() const
  qint64 pos() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQBufferCall3 cuteCall = reinterpret_cast<CuteQBufferCall3>(taken[3]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::pos();
  }

  //  bool QBuffer::seek(qint64 off)
  bool seek(qint64 off) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQBufferCall4 cuteCall = reinterpret_cast<CuteQBufferCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, off, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::seek(off);
  }

  //  bool QBuffer::atEnd() const
  bool atEnd() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQBufferCall5 cuteCall = reinterpret_cast<CuteQBufferCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::atEnd();
  }

  //  bool QBuffer::canReadLine() const
  bool canReadLine() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQBufferCall6 cuteCall = reinterpret_cast<CuteQBufferCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::canReadLine();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QBuffer::connectNotify(const QMetaMethod &a0)
  void connectNotify(const QMetaMethod &a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQBufferCall7 cuteCall = reinterpret_cast<CuteQBufferCall7>(taken[7]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QBuffer::connectNotify(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QBuffer::disconnectNotify(const QMetaMethod &a0)
  void disconnectNotify(const QMetaMethod &a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQBufferCall8 cuteCall = reinterpret_cast<CuteQBufferCall8>(taken[8]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QBuffer::disconnectNotify(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  qint64 QBuffer::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQBufferCall9 cuteCall = reinterpret_cast<CuteQBufferCall9>(taken[9]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::readData(data, maxlen);
  }

  //  qint64 QBuffer::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQBufferCall10 cuteCall = reinterpret_cast<CuteQBufferCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBuffer::writeData(data, len);
  }

  //  bool QIODevice::isSequential() const
  bool isSequential() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQBufferCall11 cuteCall = reinterpret_cast<CuteQBufferCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::isSequential();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQBufferCall12 cuteCall = reinterpret_cast<CuteQBufferCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQBufferCall13 cuteCall = reinterpret_cast<CuteQBufferCall13>(taken[13]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesAvailable();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQBufferCall14 cuteCall = reinterpret_cast<CuteQBufferCall14>(taken[14]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQBufferCall15 cuteCall = reinterpret_cast<CuteQBufferCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQBufferCall16 cuteCall = reinterpret_cast<CuteQBufferCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQBufferCall17 cuteCall = reinterpret_cast<CuteQBufferCall17>(taken[17]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQBufferCall18 cuteCall = reinterpret_cast<CuteQBufferCall18>(taken[18]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::skipData(maxSize);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQBufferCall19 cuteCall = reinterpret_cast<CuteQBufferCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQBufferCall20 cuteCall = reinterpret_cast<CuteQBufferCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQBufferCall21 cuteCall = reinterpret_cast<CuteQBufferCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQBufferCall22 cuteCall = reinterpret_cast<CuteQBufferCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQBufferCall23 cuteCall = reinterpret_cast<CuteQBufferCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QBuffer::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQBuffer final : public CuteQBuffer {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQBuffer(CuteEnd end)
      : CuteQBuffer(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQBuffer() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QBuffer(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQBuffer));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QBuffer *ritual_cute_place_QBuffer(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQBuffer(
      reinterpret_cast<CutePlacedQBuffer::CuteEnd>(end));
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

//  qint64 QBuffer::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN7QBuffer9writeDataEPKcx(
    QBuffer *self,
    const char *data,
    qint64 len) {
  return static_cast<OwnQBuffer *>(self)->OwnQBuffer::writeData(data, len);
}
