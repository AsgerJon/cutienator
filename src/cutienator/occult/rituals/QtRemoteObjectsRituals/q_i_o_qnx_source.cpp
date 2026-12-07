//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qconnection_qnx_qiodevices.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtRemoteObjects/qtremoteobjectglobal.h>
#if defined(Q_OS_QNX)
#include <QtRemoteObjects/QtRemoteObjects>
#include <QtRemoteObjects/qconnection_qnx_qiodevices.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QIOQnxSource may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQIOQnxSource : QIOQnxSource {
  using QIOQnxSource::readData;
  using QIOQnxSource::writeData;
  using QIOQnxSource::open;
};

//  A QIOQnxSource that Python can take functions over in. Every QIOQnxSource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQIOQnxSourceCall0)(const void *, int *);
typedef qint64 (*CuteQIOQnxSourceCall1)(const void *, int *);
typedef qint64 (*CuteQIOQnxSourceCall2)(const void *, int *);
typedef void (*CuteQIOQnxSourceCall3)(const void *, int *);
typedef bool (*CuteQIOQnxSourceCall4)(const void *, int, int *);
typedef bool (*CuteQIOQnxSourceCall5)(const void *, int, int *);
typedef qint64 (*CuteQIOQnxSourceCall6)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQIOQnxSourceCall7)(const void *, const char *, qint64, int *);
typedef bool (*CuteQIOQnxSourceCall8)(const void *, int, int *);
typedef qint64 (*CuteQIOQnxSourceCall9)(const void *, int *);
typedef qint64 (*CuteQIOQnxSourceCall10)(const void *, int *);
typedef bool (*CuteQIOQnxSourceCall11)(const void *, qint64, int *);
typedef bool (*CuteQIOQnxSourceCall12)(const void *, int *);
typedef bool (*CuteQIOQnxSourceCall13)(const void *, int *);
typedef bool (*CuteQIOQnxSourceCall14)(const void *, int *);
typedef qint64 (*CuteQIOQnxSourceCall15)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQIOQnxSourceCall16)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQIOQnxSourceCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQIOQnxSourceCall18)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIOQnxSourceCall19)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIOQnxSourceCall20)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIOQnxSourceCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIOQnxSourceCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIOQnxSourceCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQIOQnxSource : public QIOQnxSource {
public:
  using QIOQnxSource::QIOQnxSource;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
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

  //  bool QIOQnxSource::isSequential() const
  bool isSequential() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall0 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::isSequential();
  }

  //  qint64 QIOQnxSource::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall1 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall1>(taken[1]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::bytesAvailable();
  }

  //  qint64 QIOQnxSource::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall2 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall2>(taken[2]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::bytesToWrite();
  }

  //  void QIOQnxSource::close()
  void close() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall3 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QIOQnxSource::close();
  }

  //  bool QIOQnxSource::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall4 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::waitForBytesWritten(msecs);
  }

  //  bool QIOQnxSource::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall5 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::waitForReadyRead(msecs);
  }

  //  qint64 QIOQnxSource::readData(char *a0, qint64 a1)
  qint64 readData(char *a0, qint64 a1) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall6 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall6>(taken[6]);
      qint64 cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::readData(a0, a1);
  }

  //  qint64 QIOQnxSource::writeData(const char *a0, qint64 a1)
  qint64 writeData(const char *a0, qint64 a1) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall7 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall7>(taken[7]);
      qint64 cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::writeData(a0, a1);
  }

  //  bool QIOQnxSource::open(OpenMode openMode)
  bool open(QIODeviceBase::OpenMode openMode) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall8 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, static_cast<int>(openMode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIOQnxSource::open(openMode);
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall9 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall9>(taken[9]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall10 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall11 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall12 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall13 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall14 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall15 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall15>(taken[15]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQIOQnxSourceCall16 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall16>(taken[16]);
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
      CuteQIOQnxSourceCall17 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall17>(taken[17]);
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
      CuteQIOQnxSourceCall18 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall18>(taken[18]);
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
      CuteQIOQnxSourceCall19 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall19>(taken[19]);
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
      CuteQIOQnxSourceCall20 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall20>(taken[20]);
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
      CuteQIOQnxSourceCall21 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall21>(taken[21]);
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
      CuteQIOQnxSourceCall22 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall22>(taken[22]);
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
      CuteQIOQnxSourceCall23 cuteCall = reinterpret_cast<CuteQIOQnxSourceCall23>(taken[23]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QIOQnxSource::metaObject();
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
    return QIOQnxSource::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QIOQnxSource::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QIOQnxSource10metaObjectEv(
    const QIOQnxSource *self) {
  return self->metaObject();
}

//  void *QIOQnxSource::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QIOQnxSource11qt_metacastEPKc(
    QIOQnxSource *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QIOQnxSource::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QIOQnxSource11qt_metacallEN11QMetaObject4CallEiPPv(
    QIOQnxSource *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QIOQnxSource::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QIOQnxSource2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QIOQnxSource::tr(s, c, n));
}

//  QIOQnxSourcePrivate *QIOQnxSource::d_func()
extern "C" Q_DECL_EXPORT
QIOQnxSourcePrivate *ritual_ZN12QIOQnxSource6d_funcEv(QIOQnxSource *self) {
  return self->d_func();
}

//  const QIOQnxSourcePrivate *QIOQnxSource::d_func() const
extern "C" Q_DECL_EXPORT
const QIOQnxSourcePrivate *ritual_ZNK12QIOQnxSource6d_funcEv(
    const QIOQnxSource *self) {
  return self->d_func();
}

//  QIOQnxSource::QIOQnxSource(int rcvid, QObject *parent)
extern "C" Q_DECL_EXPORT
QIOQnxSource *ritual_ZN12QIOQnxSourceC1EiP7QObject(
    int rcvid,
    QObject *parent) {
  return new CuteQIOQnxSource(rcvid, parent);
}

//  QIOQnxSource::~QIOQnxSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIOQnxSourceD1Ev(QIOQnxSource *self) {
  delete self;
}

//  bool QIOQnxSource::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QIOQnxSource12isSequentialEv(const QIOQnxSource *self) {
  return self->isSequential();
}

//  qint64 QIOQnxSource::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QIOQnxSource14bytesAvailableEv(const QIOQnxSource *self) {
  return self->bytesAvailable();
}

//  qint64 QIOQnxSource::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QIOQnxSource12bytesToWriteEv(const QIOQnxSource *self) {
  return self->bytesToWrite();
}

//  void QIOQnxSource::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIOQnxSource5closeEv(QIOQnxSource *self) {
  self->close();
}

//  QAbstractSocket::SocketState QIOQnxSource::state() const
extern "C" Q_DECL_EXPORT
QAbstractSocket::SocketState ritual_ZNK12QIOQnxSource5stateEv(
    const QIOQnxSource *self) {
  return self->state();
}

//  bool QIOQnxSource::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QIOQnxSource19waitForBytesWrittenEi(
    QIOQnxSource *self,
    int msecs) {
  return self->waitForBytesWritten(msecs);
}

//  bool QIOQnxSource::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QIOQnxSource16waitForReadyReadEi(
    QIOQnxSource *self,
    int msecs) {
  return self->waitForReadyRead(msecs);
}

//  void QIOQnxSource::disconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIOQnxSource12disconnectedEv(QIOQnxSource *self) {
  self->disconnected();
}

//  void QIOQnxSource::error(QAbstractSocket::SocketError socketError)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIOQnxSource5errorEN15QAbstractSocket11SocketErrorE(
    QIOQnxSource *self,
    QAbstractSocket::SocketError socketError) {
  self->error(socketError);
}

//  void QIOQnxSource::stateChanged(QAbstractSocket::SocketState socketState)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIOQnxSource12stateChangedEN15QAbstractSocket11SocketStateE(
    QIOQnxSource *self,
    QAbstractSocket::SocketState socketState) {
  self->stateChanged(socketState);
}

//  qint64 QIOQnxSource::readData(char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN12QIOQnxSource8readDataEPcx(
    QIOQnxSource *self,
    char *a0,
    qint64 a1) {
  return self->readData(a0, a1);
}

//  qint64 QIOQnxSource::writeData(const char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN12QIOQnxSource9writeDataEPKcx(
    QIOQnxSource *self,
    const char *a0,
    qint64 a1) {
  return self->writeData(a0, a1);
}

//  bool QIOQnxSource::open(OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QIOQnxSource4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QIOQnxSource *self,
    int openMode) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QIOQnxSource::onDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIOQnxSource14onDisconnectedEv(QIOQnxSource *self) {
  self->onDisconnected();
}

//  a Python function taken by a CuteQIOQnxSource, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QIOQnxSource(
    QIOQnxSource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQIOQnxSource *>(self)->take(key, call);
}

//  the method list moc wrote for QIOQnxSource, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QIOQnxSource() {
  return &QIOQnxSource::staticMetaObject;
}

//  bool QIOQnxSource::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QIOQnxSource12isSequentialEv(const QIOQnxSource *self) {
  return self->QIOQnxSource::isSequential();
}

//  qint64 QIOQnxSource::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK12QIOQnxSource14bytesAvailableEv(
    const QIOQnxSource *self) {
  return self->QIOQnxSource::bytesAvailable();
}

//  qint64 QIOQnxSource::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK12QIOQnxSource12bytesToWriteEv(
    const QIOQnxSource *self) {
  return self->QIOQnxSource::bytesToWrite();
}

//  void QIOQnxSource::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QIOQnxSource5closeEv(QIOQnxSource *self) {
  self->QIOQnxSource::close();
}

//  bool QIOQnxSource::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QIOQnxSource19waitForBytesWrittenEi(
    QIOQnxSource *self,
    int msecs) {
  return self->QIOQnxSource::waitForBytesWritten(msecs);
}

//  bool QIOQnxSource::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QIOQnxSource16waitForReadyReadEi(
    QIOQnxSource *self,
    int msecs) {
  return self->QIOQnxSource::waitForReadyRead(msecs);
}

//  qint64 QIOQnxSource::readData(char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN12QIOQnxSource8readDataEPcx(
    QIOQnxSource *self,
    char *a0,
    qint64 a1) {
  return static_cast<OwnQIOQnxSource *>(self)->OwnQIOQnxSource::readData(
      a0,
      a1);
}

//  bool QIOQnxSource::open(OpenMode openMode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QIOQnxSource4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QIOQnxSource *self,
    int openMode) {
  return static_cast<OwnQIOQnxSource *>(self)->OwnQIOQnxSource::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

#endif  // defined(Q_OS_QNX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_QNX)

//  qint64 QIOQnxSource::writeData(const char *a0, qint64 a1)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN12QIOQnxSource9writeDataEPKcx(
    QIOQnxSource *self,
    const char *a0,
    qint64 a1) {
  return static_cast<OwnQIOQnxSource *>(self)->OwnQIOQnxSource::writeData(
      a0,
      a1);
}

#endif  // defined(Q_OS_QNX)
