//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialPort/qserialport.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQSerialPort', 'CutePlacedQSerialPort',
//  'ritual_cute_placed_size_QSerialPort', 'ritual_cute_place_QSerialPort',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Edited by hand on 2026-12-08 (Qt's public
//  API alone): the ritual of handle spells its type as what handle() gives,
//  not by the private name Handle.
#include <new>
#include <utility>
#include <QtSerialPort/qserialport.h>
#include <QtCore/qstring.h>
#include <QtSerialPort/qserialportinfo.h>
#include <QtCore/qnamespace.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtSerialPort/QSerialPort>
#include <QtCore/Qt>

//  Only a class built on QSerialPort may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSerialPort : QSerialPort {
  using QSerialPort::readData;
  using QSerialPort::readLineData;
  using QSerialPort::writeData;
};

//  A QSerialPort that Python can take functions over in. Every QSerialPort
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSerialPortCall0)(const void *, int, int *);
typedef void (*CuteQSerialPortCall1)(const void *, int *);
typedef bool (*CuteQSerialPortCall2)(const void *, int *);
typedef qint64 (*CuteQSerialPortCall3)(const void *, int *);
typedef qint64 (*CuteQSerialPortCall4)(const void *, int *);
typedef bool (*CuteQSerialPortCall5)(const void *, int *);
typedef bool (*CuteQSerialPortCall6)(const void *, int, int *);
typedef bool (*CuteQSerialPortCall7)(const void *, int, int *);
typedef qint64 (*CuteQSerialPortCall8)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQSerialPortCall9)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQSerialPortCall10)(const void *, const char *, qint64, int *);
typedef qint64 (*CuteQSerialPortCall11)(const void *, int *);
typedef qint64 (*CuteQSerialPortCall12)(const void *, int *);
typedef bool (*CuteQSerialPortCall13)(const void *, qint64, int *);
typedef bool (*CuteQSerialPortCall14)(const void *, int *);
typedef bool (*CuteQSerialPortCall15)(const void *, int *);
typedef qint64 (*CuteQSerialPortCall16)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSerialPortCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSerialPortCall18)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSerialPortCall19)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSerialPortCall20)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSerialPortCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSerialPortCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSerialPortCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSerialPort : public QSerialPort {
public:
  using QSerialPort::QSerialPort;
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
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[16] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QSerialPort::open(OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSerialPortCall0 cuteCall = reinterpret_cast<CuteQSerialPortCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::open(mode);
  }

  //  void QSerialPort::close()
  void close() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSerialPortCall1 cuteCall = reinterpret_cast<CuteQSerialPortCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSerialPort::close();
  }

  //  bool QSerialPort::isSequential() const
  bool isSequential() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSerialPortCall2 cuteCall = reinterpret_cast<CuteQSerialPortCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::isSequential();
  }

  //  qint64 QSerialPort::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSerialPortCall3 cuteCall = reinterpret_cast<CuteQSerialPortCall3>(taken[3]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::bytesAvailable();
  }

  //  qint64 QSerialPort::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSerialPortCall4 cuteCall = reinterpret_cast<CuteQSerialPortCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::bytesToWrite();
  }

  //  bool QSerialPort::canReadLine() const
  bool canReadLine() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSerialPortCall5 cuteCall = reinterpret_cast<CuteQSerialPortCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::canReadLine();
  }

  //  bool QSerialPort::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSerialPortCall6 cuteCall = reinterpret_cast<CuteQSerialPortCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::waitForReadyRead(msecs);
  }

  //  bool QSerialPort::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSerialPortCall7 cuteCall = reinterpret_cast<CuteQSerialPortCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::waitForBytesWritten(msecs);
  }

  //  qint64 QSerialPort::readData(char *data, qint64 maxSize)
  qint64 readData(char *data, qint64 maxSize) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSerialPortCall8 cuteCall = reinterpret_cast<CuteQSerialPortCall8>(taken[8]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::readData(data, maxSize);
  }

  //  qint64 QSerialPort::readLineData(char *data, qint64 maxSize)
  qint64 readLineData(char *data, qint64 maxSize) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSerialPortCall9 cuteCall = reinterpret_cast<CuteQSerialPortCall9>(taken[9]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::readLineData(data, maxSize);
  }

  //  qint64 QSerialPort::writeData(const char *data, qint64 maxSize)
  qint64 writeData(const char *data, qint64 maxSize) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSerialPortCall10 cuteCall = reinterpret_cast<CuteQSerialPortCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSerialPort::writeData(data, maxSize);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSerialPortCall11 cuteCall = reinterpret_cast<CuteQSerialPortCall11>(taken[11]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSerialPortCall12 cuteCall = reinterpret_cast<CuteQSerialPortCall12>(taken[12]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSerialPortCall13 cuteCall = reinterpret_cast<CuteQSerialPortCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSerialPortCall14 cuteCall = reinterpret_cast<CuteQSerialPortCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSerialPortCall15 cuteCall = reinterpret_cast<CuteQSerialPortCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSerialPortCall16 cuteCall = reinterpret_cast<CuteQSerialPortCall16>(taken[16]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::skipData(maxSize);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSerialPortCall17 cuteCall = reinterpret_cast<CuteQSerialPortCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSerialPortCall18 cuteCall = reinterpret_cast<CuteQSerialPortCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSerialPortCall19 cuteCall = reinterpret_cast<CuteQSerialPortCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSerialPortCall20 cuteCall = reinterpret_cast<CuteQSerialPortCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSerialPortCall21 cuteCall = reinterpret_cast<CuteQSerialPortCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSerialPortCall22 cuteCall = reinterpret_cast<CuteQSerialPortCall22>(taken[22]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSerialPortCall23 cuteCall = reinterpret_cast<CuteQSerialPortCall23>(taken[23]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return QSerialPort::metaObject();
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
    return QSerialPort::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSerialPort::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QSerialPort10metaObjectEv(
    const QSerialPort *self) {
  return self->metaObject();
}

//  void *QSerialPort::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QSerialPort11qt_metacastEPKc(
    QSerialPort *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSerialPort::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QSerialPort11qt_metacallEN11QMetaObject4CallEiPPv(
    QSerialPort *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSerialPort::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QSerialPort2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSerialPort::tr(s, c, n));
}

//  QSerialPort::QSerialPort(QObject *parent)
extern "C" Q_DECL_EXPORT
QSerialPort *ritual_ZN11QSerialPortC1EP7QObject(QObject *parent) {
  return new CuteQSerialPort(parent);
}

//  QSerialPort::QSerialPort(const QString &name, QObject *parent)
extern "C" Q_DECL_EXPORT
QSerialPort *ritual_ZN11QSerialPortC1ERK7QStringP7QObject(
    const QString *name,
    QObject *parent) {
  return new CuteQSerialPort(*name, parent);
}

//  QSerialPort::QSerialPort(const QSerialPortInfo &info, QObject *parent)
extern "C" Q_DECL_EXPORT
QSerialPort *ritual_ZN11QSerialPortC1ERK15QSerialPortInfoP7QObject(
    const QSerialPortInfo *info,
    QObject *parent) {
  return new CuteQSerialPort(*info, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQSerialPort final : public CuteQSerialPort {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQSerialPort(CuteEnd end)
      : CuteQSerialPort(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQSerialPort() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QSerialPort(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQSerialPort));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QSerialPort *ritual_cute_place_QSerialPort(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQSerialPort(
      reinterpret_cast<CutePlacedQSerialPort::CuteEnd>(end));
}

//  QSerialPort::~QSerialPort()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPortD1Ev(QSerialPort *self) {
  delete self;
}

//  void QSerialPort::setPortName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort11setPortNameERK7QString(
    QSerialPort *self,
    const QString *name) {
  self->setPortName(*name);
}

//  QString QSerialPort::portName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QSerialPort8portNameEv(const QSerialPort *self) {
  return new QString(self->portName());
}

//  void QSerialPort::setPort(const QSerialPortInfo &info)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort7setPortERK15QSerialPortInfo(
    QSerialPort *self,
    const QSerialPortInfo *info) {
  self->setPort(*info);
}

//  bool QSerialPort::open(OpenMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QSerialPort *self,
    int mode) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QSerialPort::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort5closeEv(QSerialPort *self) {
  self->close();
}

//  bool QSerialPort::setBaudRate(qint32 baudRate, Directions directions)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort11setBaudRateEi6QFlagsINS_9DirectionEE(
    QSerialPort *self,
    qint32 baudRate,
    int directions) {
  return self->setBaudRate(
      baudRate,
      QFlags<QSerialPort::Direction>::fromInt(directions));
}

//  qint32 QSerialPort::baudRate(Directions directions) const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK11QSerialPort8baudRateE6QFlagsINS_9DirectionEE(
    const QSerialPort *self,
    int directions) {
  return self->baudRate(QFlags<QSerialPort::Direction>::fromInt(directions));
}

//  bool QSerialPort::setDataBits(DataBits dataBits)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort11setDataBitsENS_8DataBitsE(
    QSerialPort *self,
    QSerialPort::DataBits dataBits) {
  return self->setDataBits(dataBits);
}

//  DataBits QSerialPort::dataBits() const
extern "C" Q_DECL_EXPORT
QSerialPort::DataBits ritual_ZNK11QSerialPort8dataBitsEv(
    const QSerialPort *self) {
  return self->dataBits();
}

//  QBindable<DataBits> QSerialPort::bindableDataBits()
extern "C" Q_DECL_EXPORT
QBindable<QSerialPort::DataBits> *ritual_ZN11QSerialPort16bindableDataBitsEv(
    QSerialPort *self) {
  return new QBindable<QSerialPort::DataBits>(self->bindableDataBits());
}

//  bool QSerialPort::setParity(Parity parity)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort9setParityENS_6ParityE(
    QSerialPort *self,
    QSerialPort::Parity parity) {
  return self->setParity(parity);
}

//  Parity QSerialPort::parity() const
extern "C" Q_DECL_EXPORT
QSerialPort::Parity ritual_ZNK11QSerialPort6parityEv(
    const QSerialPort *self) {
  return self->parity();
}

//  QBindable<Parity> QSerialPort::bindableParity()
extern "C" Q_DECL_EXPORT
QBindable<QSerialPort::Parity> *ritual_ZN11QSerialPort14bindableParityEv(
    QSerialPort *self) {
  return new QBindable<QSerialPort::Parity>(self->bindableParity());
}

//  bool QSerialPort::setStopBits(StopBits stopBits)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort11setStopBitsENS_8StopBitsE(
    QSerialPort *self,
    QSerialPort::StopBits stopBits) {
  return self->setStopBits(stopBits);
}

//  StopBits QSerialPort::stopBits() const
extern "C" Q_DECL_EXPORT
QSerialPort::StopBits ritual_ZNK11QSerialPort8stopBitsEv(
    const QSerialPort *self) {
  return self->stopBits();
}

//  QBindable<StopBits> QSerialPort::bindableStopBits(Qt::Disambiguated_t a0)
extern "C" Q_DECL_EXPORT
QBindable<QSerialPort::StopBits> *ritual_ZN11QSerialPort16bindableStopBitsEN2Qt15Disambiguated_tE(
    QSerialPort *self,
    const Qt::Disambiguated_t *a0) {
  return new QBindable<QSerialPort::StopBits>(self->bindableStopBits(*a0));
}

//  bool QSerialPort::setFlowControl(FlowControl flowControl)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort14setFlowControlENS_11FlowControlE(
    QSerialPort *self,
    QSerialPort::FlowControl flowControl) {
  return self->setFlowControl(flowControl);
}

//  FlowControl QSerialPort::flowControl() const
extern "C" Q_DECL_EXPORT
QSerialPort::FlowControl ritual_ZNK11QSerialPort11flowControlEv(
    const QSerialPort *self) {
  return self->flowControl();
}

//  QBindable<FlowControl> QSerialPort::bindableFlowControl()
extern "C" Q_DECL_EXPORT
QBindable<QSerialPort::FlowControl> *ritual_ZN11QSerialPort19bindableFlowControlEv(
    QSerialPort *self) {
  return new QBindable<QSerialPort::FlowControl>(
      self->bindableFlowControl());
}

//  bool QSerialPort::setDataTerminalReady(bool set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort20setDataTerminalReadyEb(
    QSerialPort *self,
    bool set) {
  return self->setDataTerminalReady(set);
}

//  bool QSerialPort::isDataTerminalReady()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort19isDataTerminalReadyEv(QSerialPort *self) {
  return self->isDataTerminalReady();
}

//  bool QSerialPort::setRequestToSend(bool set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort16setRequestToSendEb(
    QSerialPort *self,
    bool set) {
  return self->setRequestToSend(set);
}

//  bool QSerialPort::isRequestToSend()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort15isRequestToSendEv(QSerialPort *self) {
  return self->isRequestToSend();
}

//  PinoutSignals QSerialPort::pinoutSignals()
extern "C" Q_DECL_EXPORT
int ritual_ZN11QSerialPort13pinoutSignalsEv(QSerialPort *self) {
  return static_cast<int>(self->pinoutSignals().toInt());
}

//  bool QSerialPort::flush()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort5flushEv(QSerialPort *self) {
  return self->flush();
}

//  bool QSerialPort::clear(Directions directions)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort5clearE6QFlagsINS_9DirectionEE(
    QSerialPort *self,
    int directions) {
  return self->clear(QFlags<QSerialPort::Direction>::fromInt(directions));
}

//  SerialPortError QSerialPort::error() const
extern "C" Q_DECL_EXPORT
QSerialPort::SerialPortError ritual_ZNK11QSerialPort5errorEv(
    const QSerialPort *self) {
  return self->error();
}

//  void QSerialPort::clearError()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort10clearErrorEv(QSerialPort *self) {
  self->clearError();
}

//  QBindable<SerialPortError> QSerialPort::bindableError() const
extern "C" Q_DECL_EXPORT
QBindable<QSerialPort::SerialPortError> *ritual_ZNK11QSerialPort13bindableErrorEv(
    const QSerialPort *self) {
  return new QBindable<QSerialPort::SerialPortError>(self->bindableError());
}

//  qint64 QSerialPort::readBufferSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK11QSerialPort14readBufferSizeEv(const QSerialPort *self) {
  return self->readBufferSize();
}

//  void QSerialPort::setReadBufferSize(qint64 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort17setReadBufferSizeEx(
    QSerialPort *self,
    qint64 size) {
  self->setReadBufferSize(size);
}

//  qint64 QSerialPort::writeBufferSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK11QSerialPort15writeBufferSizeEv(const QSerialPort *self) {
  return self->writeBufferSize();
}

//  void QSerialPort::setWriteBufferSize(qint64 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort18setWriteBufferSizeEx(
    QSerialPort *self,
    qint64 size) {
  self->setWriteBufferSize(size);
}

//  bool QSerialPort::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSerialPort12isSequentialEv(const QSerialPort *self) {
  return self->isSequential();
}

//  qint64 QSerialPort::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK11QSerialPort14bytesAvailableEv(const QSerialPort *self) {
  return self->bytesAvailable();
}

//  qint64 QSerialPort::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK11QSerialPort12bytesToWriteEv(const QSerialPort *self) {
  return self->bytesToWrite();
}

//  bool QSerialPort::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSerialPort11canReadLineEv(const QSerialPort *self) {
  return self->canReadLine();
}

//  bool QSerialPort::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort16waitForReadyReadEi(
    QSerialPort *self,
    int msecs) {
  return self->waitForReadyRead(msecs);
}

//  bool QSerialPort::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort19waitForBytesWrittenEi(
    QSerialPort *self,
    int msecs) {
  return self->waitForBytesWritten(msecs);
}

//  bool QSerialPort::setBreakEnabled(bool set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QSerialPort15setBreakEnabledEb(QSerialPort *self, bool set) {
  return self->setBreakEnabled(set);
}

//  bool QSerialPort::isBreakEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSerialPort14isBreakEnabledEv(const QSerialPort *self) {
  return self->isBreakEnabled();
}

//  QBindable<bool> QSerialPort::bindableIsBreakEnabled()
extern "C" Q_DECL_EXPORT
QBindable<bool> *ritual_ZN11QSerialPort22bindableIsBreakEnabledEv(
    QSerialPort *self) {
  return new QBindable<bool>(self->bindableIsBreakEnabled());
}

//  bool QSerialPort::settingsRestoredOnClose() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSerialPort23settingsRestoredOnCloseEv(
    const QSerialPort *self) {
  return self->settingsRestoredOnClose();
}

//  void QSerialPort::setSettingsRestoredOnClose(bool restore)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort26setSettingsRestoredOnCloseEb(
    QSerialPort *self,
    bool restore) {
  self->setSettingsRestoredOnClose(restore);
}

//  Handle QSerialPort::handle() const
//  Its type is spelled as what Qt's public handle() gives, not by the name
//  Qt declares private, Handle (by hand on 2026-12-08).
extern "C" Q_DECL_EXPORT
decltype(std::declval<const QSerialPort &>().handle())
ritual_ZNK11QSerialPort6handleEv(const QSerialPort *self) {
  return self->handle();
}

//  void QSerialPort::baudRateChanged(qint32 baudRate,
//      QSerialPort::Directions directions)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort15baudRateChangedEi6QFlagsINS_9DirectionEE(
    QSerialPort *self,
    qint32 baudRate,
    int directions) {
  self->baudRateChanged(
      baudRate,
      QFlags<QSerialPort::Direction>::fromInt(directions));
}

//  void QSerialPort::dataBitsChanged(QSerialPort::DataBits dataBits)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort15dataBitsChangedENS_8DataBitsE(
    QSerialPort *self,
    QSerialPort::DataBits dataBits) {
  self->dataBitsChanged(dataBits);
}

//  void QSerialPort::parityChanged(QSerialPort::Parity parity)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort13parityChangedENS_6ParityE(
    QSerialPort *self,
    QSerialPort::Parity parity) {
  self->parityChanged(parity);
}

//  void QSerialPort::stopBitsChanged(QSerialPort::StopBits stopBits)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort15stopBitsChangedENS_8StopBitsE(
    QSerialPort *self,
    QSerialPort::StopBits stopBits) {
  self->stopBitsChanged(stopBits);
}

//  void QSerialPort::flowControlChanged(QSerialPort::FlowControl
//      flowControl)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort18flowControlChangedENS_11FlowControlE(
    QSerialPort *self,
    QSerialPort::FlowControl flowControl) {
  self->flowControlChanged(flowControl);
}

//  void QSerialPort::dataTerminalReadyChanged(bool set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort24dataTerminalReadyChangedEb(
    QSerialPort *self,
    bool set) {
  self->dataTerminalReadyChanged(set);
}

//  void QSerialPort::requestToSendChanged(bool set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort20requestToSendChangedEb(
    QSerialPort *self,
    bool set) {
  self->requestToSendChanged(set);
}

//  void QSerialPort::errorOccurred(QSerialPort::SerialPortError error)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort13errorOccurredENS_15SerialPortErrorE(
    QSerialPort *self,
    QSerialPort::SerialPortError error) {
  self->errorOccurred(error);
}

//  void QSerialPort::breakEnabledChanged(bool set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort19breakEnabledChangedEb(
    QSerialPort *self,
    bool set) {
  self->breakEnabledChanged(set);
}

//  void QSerialPort::settingsRestoredOnCloseChanged(bool restore)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSerialPort30settingsRestoredOnCloseChangedEb(
    QSerialPort *self,
    bool restore) {
  self->settingsRestoredOnCloseChanged(restore);
}

//  qint64 QSerialPort::readData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QSerialPort8readDataEPcx(
    QSerialPort *self,
    char *data,
    qint64 maxSize) {
  return self->readData(data, maxSize);
}

//  qint64 QSerialPort::readLineData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QSerialPort12readLineDataEPcx(
    QSerialPort *self,
    char *data,
    qint64 maxSize) {
  return self->readLineData(data, maxSize);
}

//  qint64 QSerialPort::writeData(const char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QSerialPort9writeDataEPKcx(
    QSerialPort *self,
    const char *data,
    qint64 maxSize) {
  return self->writeData(data, maxSize);
}

//  a Python function taken by a CuteQSerialPort, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSerialPort(
    QSerialPort *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSerialPort *>(self)->take(key, call);
}

//  the method list moc wrote for QSerialPort, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSerialPort() {
  return &QSerialPort::staticMetaObject;
}

//  bool QSerialPort::open(OpenMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QSerialPort4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QSerialPort *self,
    int mode) {
  return self->QSerialPort::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QSerialPort::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QSerialPort5closeEv(QSerialPort *self) {
  self->QSerialPort::close();
}

//  bool QSerialPort::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSerialPort12isSequentialEv(const QSerialPort *self) {
  return self->QSerialPort::isSequential();
}

//  qint64 QSerialPort::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK11QSerialPort14bytesAvailableEv(
    const QSerialPort *self) {
  return self->QSerialPort::bytesAvailable();
}

//  qint64 QSerialPort::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK11QSerialPort12bytesToWriteEv(const QSerialPort *self) {
  return self->QSerialPort::bytesToWrite();
}

//  bool QSerialPort::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSerialPort11canReadLineEv(const QSerialPort *self) {
  return self->QSerialPort::canReadLine();
}

//  bool QSerialPort::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QSerialPort16waitForReadyReadEi(
    QSerialPort *self,
    int msecs) {
  return self->QSerialPort::waitForReadyRead(msecs);
}

//  bool QSerialPort::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QSerialPort19waitForBytesWrittenEi(
    QSerialPort *self,
    int msecs) {
  return self->QSerialPort::waitForBytesWritten(msecs);
}

//  qint64 QSerialPort::readData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QSerialPort8readDataEPcx(
    QSerialPort *self,
    char *data,
    qint64 maxSize) {
  return static_cast<OwnQSerialPort *>(self)->OwnQSerialPort::readData(
      data,
      maxSize);
}

//  qint64 QSerialPort::readLineData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QSerialPort12readLineDataEPcx(
    QSerialPort *self,
    char *data,
    qint64 maxSize) {
  return static_cast<OwnQSerialPort *>(self)->OwnQSerialPort::readLineData(
      data,
      maxSize);
}

//  qint64 QSerialPort::writeData(const char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QSerialPort9writeDataEPKcx(
    QSerialPort *self,
    const char *data,
    qint64 maxSize) {
  return static_cast<OwnQSerialPort *>(self)->OwnQSerialPort::writeData(
      data,
      maxSize);
}

//  a QBindable<QSerialPort::DataBits> a ritual of QSerialPort gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSerialPort__QBindable_QSerialPort_DataBits(
    QBindable<QSerialPort::DataBits> *self) {
  delete self;
}

//  a QBindable<QSerialPort::Parity> a ritual of QSerialPort gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSerialPort__QBindable_QSerialPort_Parity(
    QBindable<QSerialPort::Parity> *self) {
  delete self;
}

//  a QBindable<QSerialPort::StopBits> a ritual of QSerialPort gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSerialPort__QBindable_QSerialPort_StopBits(
    QBindable<QSerialPort::StopBits> *self) {
  delete self;
}

//  a QBindable<QSerialPort::FlowControl> a ritual of QSerialPort gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSerialPort__QBindable_QSerialPort_FlowControl(
    QBindable<QSerialPort::FlowControl> *self) {
  delete self;
}

//  a QBindable<QSerialPort::SerialPortError> a ritual of QSerialPort gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSerialPort__QBindable_QSerialPort_SerialPortError(
    QBindable<QSerialPort::SerialPortError> *self) {
  delete self;
}

//  a QBindable<bool> a ritual of QSerialPort gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSerialPort__QBindable_bool(QBindable<bool> *self) {
  delete self;
}
