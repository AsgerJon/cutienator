//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qfiledevice.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, rituals for functions the generator leaves out: 1. Kept as it is
//  when the generator runs again.
#include <QtCore/qfiledevice.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QFileDevice may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFileDevice : QFileDevice {
  using QFileDevice::readData;
  using QFileDevice::writeData;
  using QFileDevice::readLineData;
};

//  A QFileDevice that Python can take functions over in. Every QFileDevice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQFileDeviceCall0)(const void *, int *);
typedef bool (*CuteQFileDeviceCall1)(const void *, int *);
typedef QString * (*CuteQFileDeviceCall2)(const void *, int *);
typedef qint64 (*CuteQFileDeviceCall3)(const void *, int *);
typedef bool (*CuteQFileDeviceCall4)(const void *, qint64, int *);
typedef bool (*CuteQFileDeviceCall5)(const void *, int *);
typedef qint64 (*CuteQFileDeviceCall6)(const void *, int *);
typedef bool (*CuteQFileDeviceCall7)(const void *, qint64, int *);
typedef int (*CuteQFileDeviceCall8)(const void *, int *);
typedef bool (*CuteQFileDeviceCall9)(const void *, int, int *);
typedef qint64 (*CuteQFileDeviceCall10)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQFileDeviceCall11)(const void *, const char *, qint64, int *);
typedef qint64 (*CuteQFileDeviceCall12)(const void *, char *, qint64, int *);
typedef bool (*CuteQFileDeviceCall13)(const void *, int, int *);
typedef bool (*CuteQFileDeviceCall14)(const void *, int *);
typedef qint64 (*CuteQFileDeviceCall15)(const void *, int *);
typedef qint64 (*CuteQFileDeviceCall16)(const void *, int *);
typedef bool (*CuteQFileDeviceCall17)(const void *, int *);
typedef bool (*CuteQFileDeviceCall18)(const void *, int, int *);
typedef bool (*CuteQFileDeviceCall19)(const void *, int, int *);
typedef qint64 (*CuteQFileDeviceCall20)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFileDeviceCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFileDeviceCall22)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDeviceCall23)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDeviceCall24)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDeviceCall25)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDeviceCall26)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDeviceCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFileDevice : public QFileDevice {
public:
  using QFileDevice::QFileDevice;
  void *taken[28] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFileDevice8fileNameEv")) {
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
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFileDevice6resizeEx")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFileDevice11permissionsEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFileDevice14setPermissionsE6QFlagsINS_10PermissionEE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[20] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QFileDevice::close()
  void close() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall0 cuteCall = reinterpret_cast<CuteQFileDeviceCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFileDevice::close();
  }

  //  bool QFileDevice::isSequential() const
  bool isSequential() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall1 cuteCall = reinterpret_cast<CuteQFileDeviceCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::isSequential();
  }

  //  QString QFileDevice::fileName() const
  QString fileName() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall2 cuteCall = reinterpret_cast<CuteQFileDeviceCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QFileDevice::fileName();
  }

  //  qint64 QFileDevice::pos() const
  qint64 pos() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall3 cuteCall = reinterpret_cast<CuteQFileDeviceCall3>(taken[3]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::pos();
  }

  //  bool QFileDevice::seek(qint64 offset)
  bool seek(qint64 offset) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall4 cuteCall = reinterpret_cast<CuteQFileDeviceCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::seek(offset);
  }

  //  bool QFileDevice::atEnd() const
  bool atEnd() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall5 cuteCall = reinterpret_cast<CuteQFileDeviceCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::atEnd();
  }

  //  qint64 QFileDevice::size() const
  qint64 size() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall6 cuteCall = reinterpret_cast<CuteQFileDeviceCall6>(taken[6]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::size();
  }

  //  bool QFileDevice::resize(qint64 sz)
  bool resize(qint64 sz) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall7 cuteCall = reinterpret_cast<CuteQFileDeviceCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, sz, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::resize(sz);
  }

  //  Permissions QFileDevice::permissions() const
  QFileDevice::Permissions permissions() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall8 cuteCall = reinterpret_cast<CuteQFileDeviceCall8>(taken[8]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QFileDevice::Permission>::fromInt(cuteGiven);
    }
    return QFileDevice::permissions();
  }

  //  bool QFileDevice::setPermissions(Permissions permissionSpec)
  bool setPermissions(QFileDevice::Permissions permissionSpec) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall9 cuteCall = reinterpret_cast<CuteQFileDeviceCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, static_cast<int>(permissionSpec.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::setPermissions(permissionSpec);
  }

  //  qint64 QFileDevice::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall10 cuteCall = reinterpret_cast<CuteQFileDeviceCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::readData(data, maxlen);
  }

  //  qint64 QFileDevice::writeData(const char *data, qint64 len)
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall11 cuteCall = reinterpret_cast<CuteQFileDeviceCall11>(taken[11]);
      qint64 cuteGiven = cuteCall(this, data, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::writeData(data, len);
  }

  //  qint64 QFileDevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall12 cuteCall = reinterpret_cast<CuteQFileDeviceCall12>(taken[12]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFileDevice::readLineData(data, maxlen);
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall13 cuteCall = reinterpret_cast<CuteQFileDeviceCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall14 cuteCall = reinterpret_cast<CuteQFileDeviceCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall15 cuteCall = reinterpret_cast<CuteQFileDeviceCall15>(taken[15]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesAvailable();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall16 cuteCall = reinterpret_cast<CuteQFileDeviceCall16>(taken[16]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall17 cuteCall = reinterpret_cast<CuteQFileDeviceCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall18 cuteCall = reinterpret_cast<CuteQFileDeviceCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall19 cuteCall = reinterpret_cast<CuteQFileDeviceCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall20 cuteCall = reinterpret_cast<CuteQFileDeviceCall20>(taken[20]);
      qint64 cuteGiven = cuteCall(this, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::skipData(maxSize);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall21 cuteCall = reinterpret_cast<CuteQFileDeviceCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall22 cuteCall = reinterpret_cast<CuteQFileDeviceCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall23 cuteCall = reinterpret_cast<CuteQFileDeviceCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall24 cuteCall = reinterpret_cast<CuteQFileDeviceCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall25 cuteCall = reinterpret_cast<CuteQFileDeviceCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall26 cuteCall = reinterpret_cast<CuteQFileDeviceCall26>(taken[26]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQFileDeviceCall27 cuteCall = reinterpret_cast<CuteQFileDeviceCall27>(taken[27]);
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
    return cuteClassMeta ? cuteClassMeta : QFileDevice::metaObject();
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
    return QFileDevice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

#if !defined(QT_NO_QOBJECT)
//  const QMetaObject *QFileDevice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QFileDevice10metaObjectEv(
    const QFileDevice *self) {
  return self->metaObject();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void *QFileDevice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QFileDevice11qt_metacastEPKc(
    QFileDevice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  int QFileDevice::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QFileDevice11qt_metacallEN11QMetaObject4CallEiPPv(
    QFileDevice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QString QFileDevice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QFileDevice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QFileDevice::tr(s, c, n));
}
#endif  // !defined(QT_NO_QOBJECT)

//  QFileDevicePrivate *QFileDevice::d_func()
extern "C" Q_DECL_EXPORT
QFileDevicePrivate *ritual_ZN11QFileDevice6d_funcEv(QFileDevice *self) {
  return self->d_func();
}

//  const QFileDevicePrivate *QFileDevice::d_func() const
extern "C" Q_DECL_EXPORT
const QFileDevicePrivate *ritual_ZNK11QFileDevice6d_funcEv(
    const QFileDevice *self) {
  return self->d_func();
}

//  QFileDevice::~QFileDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDeviceD1Ev(QFileDevice *self) {
  delete self;
}

//  FileError QFileDevice::error() const
extern "C" Q_DECL_EXPORT
QFileDevice::FileError ritual_ZNK11QFileDevice5errorEv(
    const QFileDevice *self) {
  return self->error();
}

//  void QFileDevice::unsetError()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDevice10unsetErrorEv(QFileDevice *self) {
  self->unsetError();
}

//  void QFileDevice::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDevice5closeEv(QFileDevice *self) {
  self->close();
}

//  bool QFileDevice::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFileDevice12isSequentialEv(const QFileDevice *self) {
  return self->isSequential();
}

//  int QFileDevice::handle() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QFileDevice6handleEv(const QFileDevice *self) {
  return self->handle();
}

//  QString QFileDevice::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QFileDevice8fileNameEv(const QFileDevice *self) {
  return new QString(self->fileName());
}

//  qint64 QFileDevice::pos() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK11QFileDevice3posEv(const QFileDevice *self) {
  return self->pos();
}

//  bool QFileDevice::seek(qint64 offset)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFileDevice4seekEx(QFileDevice *self, qint64 offset) {
  return self->seek(offset);
}

//  bool QFileDevice::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFileDevice5atEndEv(const QFileDevice *self) {
  return self->atEnd();
}

//  bool QFileDevice::flush()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFileDevice5flushEv(QFileDevice *self) {
  return self->flush();
}

//  qint64 QFileDevice::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK11QFileDevice4sizeEv(const QFileDevice *self) {
  return self->size();
}

//  bool QFileDevice::resize(qint64 sz)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFileDevice6resizeEx(QFileDevice *self, qint64 sz) {
  return self->resize(sz);
}

//  Permissions QFileDevice::permissions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QFileDevice11permissionsEv(const QFileDevice *self) {
  return static_cast<int>(self->permissions().toInt());
}

//  bool QFileDevice::setPermissions(Permissions permissionSpec)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFileDevice14setPermissionsE6QFlagsINS_10PermissionEE(
    QFileDevice *self,
    int permissionSpec) {
  return self->setPermissions(
      QFlags<QFileDevice::Permission>::fromInt(permissionSpec));
}

//  bool QFileDevice::unmap(uchar *address)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFileDevice5unmapEPh(QFileDevice *self, uchar *address) {
  return self->unmap(address);
}

//  QDateTime QFileDevice::fileTime(QFileDevice::FileTime time) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK11QFileDevice8fileTimeENS_8FileTimeE(
    const QFileDevice *self,
    QFileDevice::FileTime time) {
  return new QDateTime(self->fileTime(time));
}

//  bool QFileDevice::setFileTime(const QDateTime &newDate,
//      QFileDevice::FileTime fileTime)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFileDevice11setFileTimeERK9QDateTimeNS_8FileTimeE(
    QFileDevice *self,
    const QDateTime *newDate,
    QFileDevice::FileTime fileTime) {
  return self->setFileTime(*newDate, fileTime);
}

//  QFileDevice::QFileDevice()
extern "C" Q_DECL_EXPORT
QFileDevice *ritual_ZN11QFileDeviceC1Ev() {
  return new CuteQFileDevice();
}

#if !(defined(QT_NO_QOBJECT))
//  QFileDevice::QFileDevice(QObject *parent)
extern "C" Q_DECL_EXPORT
QFileDevice *ritual_ZN11QFileDeviceC1EP7QObject(QObject *parent) {
  return new CuteQFileDevice(parent);
}
#endif  // !(defined(QT_NO_QOBJECT))

#if !(defined(QT_NO_QOBJECT))
//  QFileDevice::QFileDevice(QFileDevicePrivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QFileDevice *ritual_ZN11QFileDeviceC1ER18QFileDevicePrivateP7QObject(
    QFileDevicePrivate *dd,
    QObject *parent) {
  return new CuteQFileDevice(*dd, parent);
}
#endif  // !(defined(QT_NO_QOBJECT))

//  qint64 QFileDevice::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QFileDevice8readDataEPcx(
    QFileDevice *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  qint64 QFileDevice::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QFileDevice9writeDataEPKcx(
    QFileDevice *self,
    const char *data,
    qint64 len) {
  return self->writeData(data, len);
}

//  qint64 QFileDevice::readLineData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN11QFileDevice12readLineDataEPcx(
    QFileDevice *self,
    char *data,
    qint64 maxlen) {
  return self->readLineData(data, maxlen);
}

//  a Python function taken by a CuteQFileDevice, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileDevice(
    QFileDevice *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileDevice *>(self)->take(key, call);
}

//  the method list moc wrote for QFileDevice, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFileDevice() {
  return &QFileDevice::staticMetaObject;
}

//  void QFileDevice::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFileDevice5closeEv(QFileDevice *self) {
  self->QFileDevice::close();
}

//  bool QFileDevice::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFileDevice12isSequentialEv(const QFileDevice *self) {
  return self->QFileDevice::isSequential();
}

//  QString QFileDevice::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK11QFileDevice8fileNameEv(const QFileDevice *self) {
  return new QString(self->QFileDevice::fileName());
}

//  qint64 QFileDevice::pos() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK11QFileDevice3posEv(const QFileDevice *self) {
  return self->QFileDevice::pos();
}

//  bool QFileDevice::seek(qint64 offset)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QFileDevice4seekEx(QFileDevice *self, qint64 offset) {
  return self->QFileDevice::seek(offset);
}

//  bool QFileDevice::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFileDevice5atEndEv(const QFileDevice *self) {
  return self->QFileDevice::atEnd();
}

//  qint64 QFileDevice::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK11QFileDevice4sizeEv(const QFileDevice *self) {
  return self->QFileDevice::size();
}

//  bool QFileDevice::resize(qint64 sz)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QFileDevice6resizeEx(QFileDevice *self, qint64 sz) {
  return self->QFileDevice::resize(sz);
}

//  Permissions QFileDevice::permissions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QFileDevice11permissionsEv(const QFileDevice *self) {
  return static_cast<int>(self->QFileDevice::permissions().toInt());
}

//  bool QFileDevice::setPermissions(Permissions permissionSpec)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QFileDevice14setPermissionsE6QFlagsINS_10PermissionEE(
    QFileDevice *self,
    int permissionSpec) {
  return self->QFileDevice::setPermissions(
      QFlags<QFileDevice::Permission>::fromInt(permissionSpec));
}

//  qint64 QFileDevice::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QFileDevice8readDataEPcx(
    QFileDevice *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQFileDevice *>(self)->OwnQFileDevice::readData(
      data,
      maxlen);
}

//  qint64 QFileDevice::readLineData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QFileDevice12readLineDataEPcx(
    QFileDevice *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQFileDevice *>(self)->OwnQFileDevice::readLineData(
      data,
      maxlen);
}

//  uchar *QFileDevice::map(qint64 offset, qint64 size, MemoryMapFlags flags)
extern "C" Q_DECL_EXPORT
uchar *ritual_ZN11QFileDevice3mapExx6QFlagsINS_13MemoryMapFlagEE(
    QFileDevice *self,
    qint64 offset,
    qint64 size,
    int flags) {
  return self->map(
      offset, size, QFlags<QFileDevice::MemoryMapFlag>::fromInt(flags));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qint64 QFileDevice::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN11QFileDevice9writeDataEPKcx(
    QFileDevice *self,
    const char *data,
    qint64 len) {
  return static_cast<OwnQFileDevice *>(self)->OwnQFileDevice::writeData(
      data,
      len);
}
