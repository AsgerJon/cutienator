//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qlocalsocket.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQLocalSocket', 'CutePlacedQLocalSocket',
//  'ritual_cute_placed_size_QLocalSocket', 'ritual_cute_place_QLocalSocket',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
#include <QtNetwork/qlocalsocket.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtNetwork/QLocalSocket>

//  Only a class built on QLocalSocket may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQLocalSocket : QLocalSocket {
  using QLocalSocket::readData;
  using QLocalSocket::readLineData;
  using QLocalSocket::skipData;
  using QLocalSocket::writeData;
};

//  A QLocalSocket that Python can take functions over in. Every QLocalSocket
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(localserver)
typedef bool (*CuteQLocalSocketCall0)(const void *, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef qint64 (*CuteQLocalSocketCall1)(const void *, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef qint64 (*CuteQLocalSocketCall2)(const void *, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef bool (*CuteQLocalSocketCall3)(const void *, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef bool (*CuteQLocalSocketCall4)(const void *, int, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef void (*CuteQLocalSocketCall5)(const void *, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef bool (*CuteQLocalSocketCall6)(const void *, int, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef bool (*CuteQLocalSocketCall7)(const void *, int, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef qint64 (*CuteQLocalSocketCall8)(const void *, char *, qint64, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef qint64 (*CuteQLocalSocketCall9)(const void *, char *, qint64, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef qint64 (*CuteQLocalSocketCall10)(const void *, qint64, int *);
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
typedef qint64 (*CuteQLocalSocketCall11)(const void *, const char *, qint64, int *);
#endif  // QT_CONFIG(localserver)
typedef qint64 (*CuteQLocalSocketCall12)(const void *, int *);
typedef qint64 (*CuteQLocalSocketCall13)(const void *, int *);
typedef bool (*CuteQLocalSocketCall14)(const void *, qint64, int *);
typedef bool (*CuteQLocalSocketCall15)(const void *, int *);
typedef bool (*CuteQLocalSocketCall16)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLocalSocketCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLocalSocketCall18)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalSocketCall19)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalSocketCall20)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalSocketCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalSocketCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLocalSocketCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLocalSocket : public QLocalSocket {
public:
  using QLocalSocket::QLocalSocket;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
#if QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(localserver)
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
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

#if QT_CONFIG(localserver)
  //  bool QLocalSocket::isSequential() const
  bool isSequential() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall0 cuteCall = reinterpret_cast<CuteQLocalSocketCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::isSequential();
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  qint64 QLocalSocket::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall1 cuteCall = reinterpret_cast<CuteQLocalSocketCall1>(taken[1]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::bytesAvailable();
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  qint64 QLocalSocket::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall2 cuteCall = reinterpret_cast<CuteQLocalSocketCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::bytesToWrite();
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  bool QLocalSocket::canReadLine() const
  bool canReadLine() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall3 cuteCall = reinterpret_cast<CuteQLocalSocketCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::canReadLine();
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  bool QLocalSocket::open(OpenMode openMode)
  bool open(QIODeviceBase::OpenMode openMode) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall4 cuteCall = reinterpret_cast<CuteQLocalSocketCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::open(openMode);
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  void QLocalSocket::close()
  void close() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall5 cuteCall = reinterpret_cast<CuteQLocalSocketCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QLocalSocket::close();
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  bool QLocalSocket::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall6 cuteCall = reinterpret_cast<CuteQLocalSocketCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::waitForBytesWritten(msecs);
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  bool QLocalSocket::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall7 cuteCall = reinterpret_cast<CuteQLocalSocketCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::waitForReadyRead(msecs);
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  qint64 QLocalSocket::readData(char *a0, qint64 a1)
  qint64 readData(char *a0, qint64 a1) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall8 cuteCall = reinterpret_cast<CuteQLocalSocketCall8>(taken[8]);
      qint64 cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::readData(a0, a1);
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  qint64 QLocalSocket::readLineData(char *data, qint64 maxSize)
  qint64 readLineData(char *data, qint64 maxSize) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall9 cuteCall = reinterpret_cast<CuteQLocalSocketCall9>(taken[9]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::readLineData(data, maxSize);
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  qint64 QLocalSocket::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall10 cuteCall = reinterpret_cast<CuteQLocalSocketCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::skipData(maxSize);
  }
#endif  // QT_CONFIG(localserver)

#if QT_CONFIG(localserver)
  //  qint64 QLocalSocket::writeData(const char *a0, qint64 a1)
  qint64 writeData(const char *a0, qint64 a1) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall11 cuteCall = reinterpret_cast<CuteQLocalSocketCall11>(taken[11]);
      qint64 cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLocalSocket::writeData(a0, a1);
  }
#endif  // QT_CONFIG(localserver)

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall12 cuteCall = reinterpret_cast<CuteQLocalSocketCall12>(taken[12]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall13 cuteCall = reinterpret_cast<CuteQLocalSocketCall13>(taken[13]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall14 cuteCall = reinterpret_cast<CuteQLocalSocketCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall15 cuteCall = reinterpret_cast<CuteQLocalSocketCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall16 cuteCall = reinterpret_cast<CuteQLocalSocketCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQLocalSocketCall17 cuteCall = reinterpret_cast<CuteQLocalSocketCall17>(taken[17]);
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
      CuteQLocalSocketCall18 cuteCall = reinterpret_cast<CuteQLocalSocketCall18>(taken[18]);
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
      CuteQLocalSocketCall19 cuteCall = reinterpret_cast<CuteQLocalSocketCall19>(taken[19]);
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
      CuteQLocalSocketCall20 cuteCall = reinterpret_cast<CuteQLocalSocketCall20>(taken[20]);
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
      CuteQLocalSocketCall21 cuteCall = reinterpret_cast<CuteQLocalSocketCall21>(taken[21]);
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
      CuteQLocalSocketCall22 cuteCall = reinterpret_cast<CuteQLocalSocketCall22>(taken[22]);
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
      CuteQLocalSocketCall23 cuteCall = reinterpret_cast<CuteQLocalSocketCall23>(taken[23]);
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
    return QLocalSocket::metaObject();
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
    return QLocalSocket::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLocalSocket::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QLocalSocket10metaObjectEv(
    const QLocalSocket *self) {
  return self->metaObject();
}

//  void *QLocalSocket::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QLocalSocket11qt_metacastEPKc(
    QLocalSocket *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLocalSocket::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QLocalSocket11qt_metacallEN11QMetaObject4CallEiPPv(
    QLocalSocket *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLocalSocket::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QLocalSocket2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QLocalSocket::tr(s, c, n));
}

//  QLocalSocket::QLocalSocket(QObject *parent)
extern "C" Q_DECL_EXPORT
QLocalSocket *ritual_ZN12QLocalSocketC1EP7QObject(QObject *parent) {
  return new CuteQLocalSocket(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQLocalSocket final : public CuteQLocalSocket {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQLocalSocket(CuteEnd end)
      : CuteQLocalSocket(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQLocalSocket() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QLocalSocket(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQLocalSocket));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QLocalSocket *ritual_cute_place_QLocalSocket(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQLocalSocket(
      reinterpret_cast<CutePlacedQLocalSocket::CuteEnd>(end));
}

//  QLocalSocket::~QLocalSocket()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocketD1Ev(QLocalSocket *self) {
  delete self;
}

//  void QLocalSocket::connectToServer(OpenMode openMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket15connectToServerE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QLocalSocket *self,
    int openMode) {
  self->connectToServer(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QLocalSocket::connectToServer(const QString &name, OpenMode
//      openMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket15connectToServerERK7QString6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QLocalSocket *self,
    const QString *name,
    int openMode) {
  self->connectToServer(
      *name,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QLocalSocket::disconnectFromServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket20disconnectFromServerEv(QLocalSocket *self) {
  self->disconnectFromServer();
}

//  void QLocalSocket::setServerName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket13setServerNameERK7QString(
    QLocalSocket *self,
    const QString *name) {
  self->setServerName(*name);
}

//  QString QLocalSocket::serverName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QLocalSocket10serverNameEv(const QLocalSocket *self) {
  return new QString(self->serverName());
}

//  QString QLocalSocket::fullServerName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QLocalSocket14fullServerNameEv(
    const QLocalSocket *self) {
  return new QString(self->fullServerName());
}

//  void QLocalSocket::abort()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket5abortEv(QLocalSocket *self) {
  self->abort();
}

//  bool QLocalSocket::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QLocalSocket12isSequentialEv(const QLocalSocket *self) {
  return self->isSequential();
}

//  qint64 QLocalSocket::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QLocalSocket14bytesAvailableEv(const QLocalSocket *self) {
  return self->bytesAvailable();
}

//  qint64 QLocalSocket::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QLocalSocket12bytesToWriteEv(const QLocalSocket *self) {
  return self->bytesToWrite();
}

//  bool QLocalSocket::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QLocalSocket11canReadLineEv(const QLocalSocket *self) {
  return self->canReadLine();
}

//  bool QLocalSocket::open(OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalSocket4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QLocalSocket *self,
    int openMode) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QLocalSocket::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket5closeEv(QLocalSocket *self) {
  self->close();
}

//  LocalSocketError QLocalSocket::error() const
extern "C" Q_DECL_EXPORT
QLocalSocket::LocalSocketError ritual_ZNK12QLocalSocket5errorEv(
    const QLocalSocket *self) {
  return self->error();
}

//  bool QLocalSocket::flush()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalSocket5flushEv(QLocalSocket *self) {
  return self->flush();
}

//  bool QLocalSocket::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QLocalSocket7isValidEv(const QLocalSocket *self) {
  return self->isValid();
}

//  qint64 QLocalSocket::readBufferSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QLocalSocket14readBufferSizeEv(const QLocalSocket *self) {
  return self->readBufferSize();
}

//  void QLocalSocket::setReadBufferSize(qint64 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket17setReadBufferSizeEx(
    QLocalSocket *self,
    qint64 size) {
  self->setReadBufferSize(size);
}

//  bool QLocalSocket::setSocketDescriptor(qintptr socketDescriptor,
//      LocalSocketState socketState, OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalSocket19setSocketDescriptorExNS_16LocalSocketStateE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QLocalSocket *self,
    qintptr socketDescriptor,
    QLocalSocket::LocalSocketState socketState,
    int openMode) {
  return self->setSocketDescriptor(
      socketDescriptor,
      socketState,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  qintptr QLocalSocket::socketDescriptor() const
extern "C" Q_DECL_EXPORT
qintptr ritual_ZNK12QLocalSocket16socketDescriptorEv(
    const QLocalSocket *self) {
  return self->socketDescriptor();
}

//  void QLocalSocket::setSocketOptions(SocketOptions option)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket16setSocketOptionsE6QFlagsINS_12SocketOptionEE(
    QLocalSocket *self,
    int option) {
  self->setSocketOptions(
      QFlags<QLocalSocket::SocketOption>::fromInt(option));
}

//  SocketOptions QLocalSocket::socketOptions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QLocalSocket13socketOptionsEv(const QLocalSocket *self) {
  return static_cast<int>(self->socketOptions().toInt());
}

//  QBindable<SocketOptions> QLocalSocket::bindableSocketOptions()
extern "C" Q_DECL_EXPORT
QBindable<QLocalSocket::SocketOptions> *ritual_ZN12QLocalSocket21bindableSocketOptionsEv(
    QLocalSocket *self) {
  return new QBindable<QLocalSocket::SocketOptions>(
      self->bindableSocketOptions());
}

//  LocalSocketState QLocalSocket::state() const
extern "C" Q_DECL_EXPORT
QLocalSocket::LocalSocketState ritual_ZNK12QLocalSocket5stateEv(
    const QLocalSocket *self) {
  return self->state();
}

//  bool QLocalSocket::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalSocket19waitForBytesWrittenEi(
    QLocalSocket *self,
    int msecs) {
  return self->waitForBytesWritten(msecs);
}

//  bool QLocalSocket::waitForConnected(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalSocket16waitForConnectedEi(
    QLocalSocket *self,
    int msecs) {
  return self->waitForConnected(msecs);
}

//  bool QLocalSocket::waitForDisconnected(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalSocket19waitForDisconnectedEi(
    QLocalSocket *self,
    int msecs) {
  return self->waitForDisconnected(msecs);
}

//  bool QLocalSocket::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLocalSocket16waitForReadyReadEi(
    QLocalSocket *self,
    int msecs) {
  return self->waitForReadyRead(msecs);
}

//  void QLocalSocket::connected()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket9connectedEv(QLocalSocket *self) {
  self->connected();
}

//  void QLocalSocket::disconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket12disconnectedEv(QLocalSocket *self) {
  self->disconnected();
}

//  void QLocalSocket::errorOccurred(QLocalSocket::LocalSocketError
//      socketError)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket13errorOccurredENS_16LocalSocketErrorE(
    QLocalSocket *self,
    QLocalSocket::LocalSocketError socketError) {
  self->errorOccurred(socketError);
}

//  void QLocalSocket::stateChanged(QLocalSocket::LocalSocketState
//      socketState)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLocalSocket12stateChangedENS_16LocalSocketStateE(
    QLocalSocket *self,
    QLocalSocket::LocalSocketState socketState) {
  self->stateChanged(socketState);
}

//  qint64 QLocalSocket::readData(char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN12QLocalSocket8readDataEPcx(
    QLocalSocket *self,
    char *a0,
    qint64 a1) {
  return self->readData(a0, a1);
}

//  qint64 QLocalSocket::readLineData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN12QLocalSocket12readLineDataEPcx(
    QLocalSocket *self,
    char *data,
    qint64 maxSize) {
  return self->readLineData(data, maxSize);
}

//  qint64 QLocalSocket::skipData(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN12QLocalSocket8skipDataEx(
    QLocalSocket *self,
    qint64 maxSize) {
  return self->skipData(maxSize);
}

//  qint64 QLocalSocket::writeData(const char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN12QLocalSocket9writeDataEPKcx(
    QLocalSocket *self,
    const char *a0,
    qint64 a1) {
  return self->writeData(a0, a1);
}

//  a Python function taken by a CuteQLocalSocket, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLocalSocket(
    QLocalSocket *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLocalSocket *>(self)->take(key, call);
}

//  the method list moc wrote for QLocalSocket, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLocalSocket() {
  return &QLocalSocket::staticMetaObject;
}

//  bool QLocalSocket::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QLocalSocket12isSequentialEv(const QLocalSocket *self) {
  return self->QLocalSocket::isSequential();
}

//  qint64 QLocalSocket::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK12QLocalSocket14bytesAvailableEv(
    const QLocalSocket *self) {
  return self->QLocalSocket::bytesAvailable();
}

//  qint64 QLocalSocket::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK12QLocalSocket12bytesToWriteEv(
    const QLocalSocket *self) {
  return self->QLocalSocket::bytesToWrite();
}

//  bool QLocalSocket::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QLocalSocket11canReadLineEv(const QLocalSocket *self) {
  return self->QLocalSocket::canReadLine();
}

//  bool QLocalSocket::open(OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QLocalSocket4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QLocalSocket *self,
    int openMode) {
  return self->QLocalSocket::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QLocalSocket::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QLocalSocket5closeEv(QLocalSocket *self) {
  self->QLocalSocket::close();
}

//  bool QLocalSocket::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QLocalSocket19waitForBytesWrittenEi(
    QLocalSocket *self,
    int msecs) {
  return self->QLocalSocket::waitForBytesWritten(msecs);
}

//  bool QLocalSocket::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QLocalSocket16waitForReadyReadEi(
    QLocalSocket *self,
    int msecs) {
  return self->QLocalSocket::waitForReadyRead(msecs);
}

//  qint64 QLocalSocket::readData(char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN12QLocalSocket8readDataEPcx(
    QLocalSocket *self,
    char *a0,
    qint64 a1) {
  return static_cast<OwnQLocalSocket *>(self)->OwnQLocalSocket::readData(
      a0,
      a1);
}

//  qint64 QLocalSocket::readLineData(char *data, qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN12QLocalSocket12readLineDataEPcx(
    QLocalSocket *self,
    char *data,
    qint64 maxSize) {
  return static_cast<OwnQLocalSocket *>(self)->OwnQLocalSocket::readLineData(
      data,
      maxSize);
}

//  qint64 QLocalSocket::skipData(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN12QLocalSocket8skipDataEx(
    QLocalSocket *self,
    qint64 maxSize) {
  return static_cast<OwnQLocalSocket *>(self)->OwnQLocalSocket::skipData(
      maxSize);
}

//  qint64 QLocalSocket::writeData(const char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN12QLocalSocket9writeDataEPKcx(
    QLocalSocket *self,
    const char *a0,
    qint64 a1) {
  return static_cast<OwnQLocalSocket *>(self)->OwnQLocalSocket::writeData(
      a0,
      a1);
}

//  a QBindable<QLocalSocket::SocketOptions> a ritual of QLocalSocket gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLocalSocket__QBindable_QLocalSocket_SocketOptions(
    QBindable<QLocalSocket::SocketOptions> *self) {
  delete self;
}

#endif  // QT_CONFIG(localserver)
#endif  // QT_CONFIG(localserver)
