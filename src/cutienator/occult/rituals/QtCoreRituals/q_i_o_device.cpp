//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qiodevice.h, Qt 6.12.0. Changes made here are lost, save
//  writeData of CuteQIODevice with its place in take, and
//  ritual_ZN9QIODeviceC1Ev and ritual_ZN9QIODeviceC1EP7QObject, written by
//  hand on 2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qiodevice.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QByteArrayView>
#include <QtCore/QSpan>
#include <cstddef>

//  Only a class built on QIODevice may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQIODevice : QIODevice {
  using QIODevice::readLineData;
  using QIODevice::skipData;
};

//  A QIODevice that Python can take functions over in. Every QIODevice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQIODeviceCall0)(const void *, int *);
typedef bool (*CuteQIODeviceCall1)(const void *, int, int *);
typedef void (*CuteQIODeviceCall2)(const void *, int *);
typedef qint64 (*CuteQIODeviceCall3)(const void *, int *);
typedef qint64 (*CuteQIODeviceCall4)(const void *, int *);
typedef bool (*CuteQIODeviceCall5)(const void *, qint64, int *);
typedef bool (*CuteQIODeviceCall6)(const void *, int *);
typedef bool (*CuteQIODeviceCall7)(const void *, int *);
typedef qint64 (*CuteQIODeviceCall8)(const void *, int *);
typedef qint64 (*CuteQIODeviceCall9)(const void *, int *);
typedef bool (*CuteQIODeviceCall10)(const void *, int *);
typedef bool (*CuteQIODeviceCall11)(const void *, int, int *);
typedef bool (*CuteQIODeviceCall12)(const void *, int, int *);
typedef qint64 (*CuteQIODeviceCall13)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQIODeviceCall14)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQIODeviceCall15)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQIODeviceCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQIODeviceCall17)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIODeviceCall18)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIODeviceCall19)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIODeviceCall20)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIODeviceCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIODeviceCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  Written by hand on 2026-12-07: writeData hands Python the address of
//  the bytes and their count; see 'CuteMixin._turnMemory'.
typedef qint64 (*CuteQIODeviceCall23)(
    const void *, const char *, qint64, int *);
class CuteQIODevice : public QIODevice {
public:
  using QIODevice::QIODevice;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice12readLineDataEPcx")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice8skipDataEx")) {
      taken[15] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[23] = call;
      return true;
    }
    return false;
  }

  //  bool QIODevice::isSequential() const
  bool isSequential() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQIODeviceCall0 call = reinterpret_cast<CuteQIODeviceCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::isSequential();
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[1]) {
      int handled = 0;
      CuteQIODeviceCall1 call = reinterpret_cast<CuteQIODeviceCall1>(taken[1]);
      bool given = call(this, static_cast<int>(mode.toInt()), &handled);
      if (handled) return given;
    }
    return QIODevice::open(mode);
  }

  //  void QIODevice::close()
  void close() override {
    if (taken[2]) {
      int handled = 0;
      CuteQIODeviceCall2 call = reinterpret_cast<CuteQIODeviceCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QIODevice::close();
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQIODeviceCall3 call = reinterpret_cast<CuteQIODeviceCall3>(taken[3]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQIODeviceCall4 call = reinterpret_cast<CuteQIODeviceCall4>(taken[4]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[5]) {
      int handled = 0;
      CuteQIODeviceCall5 call = reinterpret_cast<CuteQIODeviceCall5>(taken[5]);
      bool given = call(this, pos, &handled);
      if (handled) return given;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQIODeviceCall6 call = reinterpret_cast<CuteQIODeviceCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[7]) {
      int handled = 0;
      CuteQIODeviceCall7 call = reinterpret_cast<CuteQIODeviceCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQIODeviceCall8 call = reinterpret_cast<CuteQIODeviceCall8>(taken[8]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::bytesAvailable();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQIODeviceCall9 call = reinterpret_cast<CuteQIODeviceCall9>(taken[9]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQIODeviceCall10 call = reinterpret_cast<CuteQIODeviceCall10>(taken[10]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QIODevice::canReadLine();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[11]) {
      int handled = 0;
      CuteQIODeviceCall11 call = reinterpret_cast<CuteQIODeviceCall11>(taken[11]);
      bool given = call(this, msecs, &handled);
      if (handled) return given;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[12]) {
      int handled = 0;
      CuteQIODeviceCall12 call = reinterpret_cast<CuteQIODeviceCall12>(taken[12]);
      bool given = call(this, msecs, &handled);
      if (handled) return given;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::readData(char *data, qint64 maxlen)
  qint64 readData(char *data, qint64 maxlen) override {
    if (taken[13]) {
      int handled = 0;
      CuteQIODeviceCall13 call = reinterpret_cast<CuteQIODeviceCall13>(taken[13]);
      qint64 given = call(this, data, maxlen, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[14]) {
      int handled = 0;
      CuteQIODeviceCall14 call = reinterpret_cast<CuteQIODeviceCall14>(taken[14]);
      qint64 given = call(this, data, maxlen, &handled);
      if (handled) return given;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[15]) {
      int handled = 0;
      CuteQIODeviceCall15 call = reinterpret_cast<CuteQIODeviceCall15>(taken[15]);
      qint64 given = call(this, maxSize, &handled);
      if (handled) return given;
    }
    return QIODevice::skipData(maxSize);
  }

  //  qint64 QIODevice::writeData(const char *data, qint64 len)
  //  Written by hand on 2026-12-07. Qt has no function of its own here:
  //  without an answer from Python, no byte is written.
  qint64 writeData(const char *data, qint64 len) override {
    if (taken[23]) {
      int handled = 0;
      CuteQIODeviceCall23 call = reinterpret_cast<CuteQIODeviceCall23>(
          taken[23]);
      qint64 given = call(this, data, len, &handled);
      if (handled) return given;
    }
    return {};
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[16]) {
      int handled = 0;
      CuteQIODeviceCall16 call = reinterpret_cast<CuteQIODeviceCall16>(taken[16]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[17]) {
      int handled = 0;
      CuteQIODeviceCall17 call = reinterpret_cast<CuteQIODeviceCall17>(taken[17]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQIODeviceCall18 call = reinterpret_cast<CuteQIODeviceCall18>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      CuteQIODeviceCall19 call = reinterpret_cast<CuteQIODeviceCall19>(taken[19]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      CuteQIODeviceCall20 call = reinterpret_cast<CuteQIODeviceCall20>(taken[20]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int handled = 0;
      CuteQIODeviceCall21 call = reinterpret_cast<CuteQIODeviceCall21>(taken[21]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[22]) {
      int handled = 0;
      CuteQIODeviceCall22 call = reinterpret_cast<CuteQIODeviceCall22>(taken[22]);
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
    return cuteClassMeta ? cuteClassMeta : QIODevice::metaObject();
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
    return QIODevice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

#if !defined(QT_NO_QOBJECT)
//  const QMetaObject *QIODevice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QIODevice10metaObjectEv(
    const QIODevice *self) {
  return self->metaObject();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void *QIODevice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QIODevice11qt_metacastEPKc(QIODevice *self, const char *a0) {
  return self->qt_metacast(a0);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  int QIODevice::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QIODevice11qt_metacallEN11QMetaObject4CallEiPPv(
    QIODevice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  QString QIODevice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QIODevice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QIODevice::tr(s, c, n));
}
#endif  // !defined(QT_NO_QOBJECT)

//  QIODevice::~QIODevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODeviceD1Ev(QIODevice *self) {
  delete self;
}

//  QIODeviceBase::OpenMode QIODevice::openMode() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QIODevice8openModeEv(const QIODevice *self) {
  return static_cast<int>(self->openMode().toInt());
}

//  void QIODevice::setTextModeEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice18setTextModeEnabledEb(
    QIODevice *self,
    bool enabled) {
  self->setTextModeEnabled(enabled);
}

//  bool QIODevice::isTextModeEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice17isTextModeEnabledEv(const QIODevice *self) {
  return self->isTextModeEnabled();
}

//  bool QIODevice::isOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice6isOpenEv(const QIODevice *self) {
  return self->isOpen();
}

//  bool QIODevice::isReadable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice10isReadableEv(const QIODevice *self) {
  return self->isReadable();
}

//  bool QIODevice::isWritable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice10isWritableEv(const QIODevice *self) {
  return self->isWritable();
}

//  bool QIODevice::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice12isSequentialEv(const QIODevice *self) {
  return self->isSequential();
}

//  int QIODevice::readChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QIODevice16readChannelCountEv(const QIODevice *self) {
  return self->readChannelCount();
}

//  int QIODevice::writeChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QIODevice17writeChannelCountEv(const QIODevice *self) {
  return self->writeChannelCount();
}

//  int QIODevice::currentReadChannel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QIODevice18currentReadChannelEv(const QIODevice *self) {
  return self->currentReadChannel();
}

//  void QIODevice::setCurrentReadChannel(int channel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice21setCurrentReadChannelEi(
    QIODevice *self,
    int channel) {
  self->setCurrentReadChannel(channel);
}

//  int QIODevice::currentWriteChannel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QIODevice19currentWriteChannelEv(const QIODevice *self) {
  return self->currentWriteChannel();
}

//  void QIODevice::setCurrentWriteChannel(int channel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice22setCurrentWriteChannelEi(
    QIODevice *self,
    int channel) {
  self->setCurrentWriteChannel(channel);
}

//  bool QIODevice::open(QIODeviceBase::OpenMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QIODevice *self,
    int mode) {
  return self->open(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QIODevice::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice5closeEv(QIODevice *self) {
  self->close();
}

//  qint64 QIODevice::pos() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK9QIODevice3posEv(const QIODevice *self) {
  return self->pos();
}

//  qint64 QIODevice::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK9QIODevice4sizeEv(const QIODevice *self) {
  return self->size();
}

//  bool QIODevice::seek(qint64 pos)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice4seekEx(QIODevice *self, qint64 pos) {
  return self->seek(pos);
}

//  bool QIODevice::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice5atEndEv(const QIODevice *self) {
  return self->atEnd();
}

//  bool QIODevice::reset()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice5resetEv(QIODevice *self) {
  return self->reset();
}

//  qint64 QIODevice::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK9QIODevice14bytesAvailableEv(const QIODevice *self) {
  return self->bytesAvailable();
}

//  qint64 QIODevice::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK9QIODevice12bytesToWriteEv(const QIODevice *self) {
  return self->bytesToWrite();
}

//  qint64 QIODevice::read(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice4readEPcx(
    QIODevice *self,
    char *data,
    qint64 maxlen) {
  return self->read(data, maxlen);
}

//  QByteArray QIODevice::read(qint64 maxlen)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN9QIODevice4readEx(QIODevice *self, qint64 maxlen) {
  return new QByteArray(self->read(maxlen));
}

//  QByteArray QIODevice::readAll()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN9QIODevice7readAllEv(QIODevice *self) {
  return new QByteArray(self->readAll());
}

//  qint64 QIODevice::readLine(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice8readLineEPcx(
    QIODevice *self,
    char *data,
    qint64 maxlen) {
  return self->readLine(data, maxlen);
}

//  QByteArray QIODevice::readLine(qint64 maxlen)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN9QIODevice8readLineEx(QIODevice *self, qint64 maxlen) {
  return new QByteArray(self->readLine(maxlen));
}

//  bool QIODevice::readLineInto(QByteArray *result, qint64 maxlen)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice12readLineIntoEP10QByteArrayx(
    QIODevice *self,
    QByteArray *result,
    qint64 maxlen) {
  return self->readLineInto(result, maxlen);
}

//  QByteArrayView QIODevice::readLineInto(QSpan<char> buffer)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN9QIODevice12readLineIntoE5QSpanIcLm18446744073709551615EE(
    QIODevice *self,
    const QSpan<char> *buffer) {
  return new QByteArrayView(self->readLineInto(*buffer));
}

//  QByteArrayView QIODevice::readLineInto(QSpan<uchar> buffer)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN9QIODevice12readLineIntoE5QSpanIhLm18446744073709551615EE(
    QIODevice *self,
    const QSpan<uchar> *buffer) {
  return new QByteArrayView(self->readLineInto(*buffer));
}

//  QByteArrayView QIODevice::readLineInto(QSpan<std::byte> buffer)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN9QIODevice12readLineIntoE5QSpanISt4byteLm18446744073709551615EE(
    QIODevice *self,
    const QSpan<std::byte> *buffer) {
  return new QByteArrayView(self->readLineInto(*buffer));
}

//  bool QIODevice::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice11canReadLineEv(const QIODevice *self) {
  return self->canReadLine();
}

//  void QIODevice::startTransaction()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice16startTransactionEv(QIODevice *self) {
  self->startTransaction();
}

//  void QIODevice::commitTransaction()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice17commitTransactionEv(QIODevice *self) {
  self->commitTransaction();
}

//  void QIODevice::rollbackTransaction()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice19rollbackTransactionEv(QIODevice *self) {
  self->rollbackTransaction();
}

//  bool QIODevice::isTransactionStarted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QIODevice20isTransactionStartedEv(const QIODevice *self) {
  return self->isTransactionStarted();
}

//  qint64 QIODevice::write(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice5writeEPKcx(
    QIODevice *self,
    const char *data,
    qint64 len) {
  return self->write(data, len);
}

//  qint64 QIODevice::write(const char *data)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice5writeEPKc(QIODevice *self, const char *data) {
  return self->write(data);
}

//  qint64 QIODevice::write(const QByteArray &data)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice5writeERK10QByteArray(
    QIODevice *self,
    const QByteArray *data) {
  return self->write(*data);
}

//  qint64 QIODevice::peek(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice4peekEPcx(
    QIODevice *self,
    char *data,
    qint64 maxlen) {
  return self->peek(data, maxlen);
}

//  QByteArray QIODevice::peek(qint64 maxlen)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN9QIODevice4peekEx(QIODevice *self, qint64 maxlen) {
  return new QByteArray(self->peek(maxlen));
}

//  qint64 QIODevice::skip(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice4skipEx(QIODevice *self, qint64 maxSize) {
  return self->skip(maxSize);
}

//  bool QIODevice::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice16waitForReadyReadEi(QIODevice *self, int msecs) {
  return self->waitForReadyRead(msecs);
}

//  bool QIODevice::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice19waitForBytesWrittenEi(QIODevice *self, int msecs) {
  return self->waitForBytesWritten(msecs);
}

//  void QIODevice::ungetChar(char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice9ungetCharEc(QIODevice *self, char c) {
  self->ungetChar(c);
}

//  bool QIODevice::putChar(char c)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice7putCharEc(QIODevice *self, char c) {
  return self->putChar(c);
}

//  bool QIODevice::getChar(char *c)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QIODevice7getCharEPc(QIODevice *self, char *c) {
  return self->getChar(c);
}

//  QString QIODevice::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QIODevice11errorStringEv(const QIODevice *self) {
  return new QString(self->errorString());
}

#if !defined(QT_NO_QOBJECT)
//  void QIODevice::readyRead()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice9readyReadEv(QIODevice *self) {
  self->readyRead();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QIODevice::channelReadyRead(int channel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice16channelReadyReadEi(QIODevice *self, int channel) {
  self->channelReadyRead(channel);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QIODevice::bytesWritten(qint64 bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice12bytesWrittenEx(QIODevice *self, qint64 bytes) {
  self->bytesWritten(bytes);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QIODevice::channelBytesWritten(int channel, qint64 bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice19channelBytesWrittenEix(
    QIODevice *self,
    int channel,
    qint64 bytes) {
  self->channelBytesWritten(channel, bytes);
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QIODevice::aboutToClose()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice12aboutToCloseEv(QIODevice *self) {
  self->aboutToClose();
}
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
//  void QIODevice::readChannelFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice19readChannelFinishedEv(QIODevice *self) {
  self->readChannelFinished();
}
#endif  // !defined(QT_NO_QOBJECT)

//  qint64 QIODevice::readData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice8readDataEPcx(
    QIODevice *self,
    char *data,
    qint64 maxlen) {
  return self->readData(data, maxlen);
}

//  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice12readLineDataEPcx(
    QIODevice *self,
    char *data,
    qint64 maxlen) {
  return self->readLineData(data, maxlen);
}

//  qint64 QIODevice::skipData(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice8skipDataEx(QIODevice *self, qint64 maxSize) {
  return self->skipData(maxSize);
}

//  qint64 QIODevice::writeData(const char *data, qint64 len)
extern "C" Q_DECL_EXPORT
qint64 ritual_ZN9QIODevice9writeDataEPKcx(
    QIODevice *self,
    const char *data,
    qint64 len) {
  return self->writeData(data, len);
}

//  void QIODevice::setOpenMode(QIODeviceBase::OpenMode openMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice11setOpenModeE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QIODevice *self,
    int openMode) {
  self->setOpenMode(QFlags<QIODeviceBase::OpenModeFlag>::fromInt(openMode));
}

//  void QIODevice::setErrorString(const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QIODevice14setErrorStringERK7QString(
    QIODevice *self,
    const QString *errorString) {
  self->setErrorString(*errorString);
}

//  QIODevicePrivate *QIODevice::d_func()
extern "C" Q_DECL_EXPORT
QIODevicePrivate *ritual_ZN9QIODevice6d_funcEv(QIODevice *self) {
  return self->d_func();
}

//  const QIODevicePrivate *QIODevice::d_func() const
extern "C" Q_DECL_EXPORT
const QIODevicePrivate *ritual_ZNK9QIODevice6d_funcEv(
    const QIODevice *self) {
  return self->d_func();
}

//  QIODevice as the QIODeviceBase it is built on
extern "C" Q_DECL_EXPORT
QIODeviceBase *ritual_cast_QIODevice_QIODeviceBase(QIODevice *self) {
  return static_cast<QIODeviceBase *>(self);
}

//  a Python function taken by a CuteQIODevice, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QIODevice(QIODevice *self, const char *key, void *call) {
  return static_cast<CuteQIODevice *>(self)->take(key, call);
}

//  the method list moc wrote for QIODevice, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QIODevice() {
  return &QIODevice::staticMetaObject;
}

//  bool QIODevice::isSequential() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QIODevice12isSequentialEv(const QIODevice *self) {
  return self->QIODevice::isSequential();
}

//  bool QIODevice::open(QIODeviceBase::OpenMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QIODevice *self,
    int mode) {
  return self->QIODevice::open(
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  void QIODevice::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QIODevice5closeEv(QIODevice *self) {
  self->QIODevice::close();
}

//  qint64 QIODevice::pos() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK9QIODevice3posEv(const QIODevice *self) {
  return self->QIODevice::pos();
}

//  qint64 QIODevice::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK9QIODevice4sizeEv(const QIODevice *self) {
  return self->QIODevice::size();
}

//  bool QIODevice::seek(qint64 pos)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QIODevice4seekEx(QIODevice *self, qint64 pos) {
  return self->QIODevice::seek(pos);
}

//  bool QIODevice::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QIODevice5atEndEv(const QIODevice *self) {
  return self->QIODevice::atEnd();
}

//  bool QIODevice::reset()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QIODevice5resetEv(QIODevice *self) {
  return self->QIODevice::reset();
}

//  qint64 QIODevice::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK9QIODevice14bytesAvailableEv(const QIODevice *self) {
  return self->QIODevice::bytesAvailable();
}

//  qint64 QIODevice::bytesToWrite() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK9QIODevice12bytesToWriteEv(const QIODevice *self) {
  return self->QIODevice::bytesToWrite();
}

//  bool QIODevice::canReadLine() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QIODevice11canReadLineEv(const QIODevice *self) {
  return self->QIODevice::canReadLine();
}

//  bool QIODevice::waitForReadyRead(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QIODevice16waitForReadyReadEi(
    QIODevice *self,
    int msecs) {
  return self->QIODevice::waitForReadyRead(msecs);
}

//  bool QIODevice::waitForBytesWritten(int msecs)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QIODevice19waitForBytesWrittenEi(
    QIODevice *self,
    int msecs) {
  return self->QIODevice::waitForBytesWritten(msecs);
}

//  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN9QIODevice12readLineDataEPcx(
    QIODevice *self,
    char *data,
    qint64 maxlen) {
  return static_cast<OwnQIODevice *>(self)->OwnQIODevice::readLineData(
      data,
      maxlen);
}

//  qint64 QIODevice::skipData(qint64 maxSize)
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZN9QIODevice8skipDataEx(QIODevice *self, qint64 maxSize) {
  return static_cast<OwnQIODevice *>(self)->OwnQIODevice::skipData(maxSize);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QIODevice *, quint32>: QHash<QIODevice *, quint32>()
extern "C" Q_DECL_EXPORT
QHash<QIODevice *, quint32> *ritual_map_make_QHash_QIODevice_ptr_quint32() {
  return new QHash<QIODevice *, quint32>();
}

//  QHash<QIODevice *, quint32>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QIODevice_ptr_quint32(
    QHash<QIODevice *, quint32> *self,
    QIODevice *key,
    quint32 value) {
  self->insert(key, value);
}

//  QHash<QIODevice *, quint32>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QIODevice_ptr_quint32(
    const QHash<QIODevice *, quint32> *self) {
  return self->size();
}

//  QHash<QIODevice *, quint32>: the key at a place
extern "C" Q_DECL_EXPORT
QIODevice *ritual_map_key_QHash_QIODevice_ptr_quint32(
    const QHash<QIODevice *, quint32> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QIODevice *, quint32>: the value at a place
extern "C" Q_DECL_EXPORT
quint32 ritual_map_value_QHash_QIODevice_ptr_quint32(
    const QHash<QIODevice *, quint32> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QIODevice *, quint32>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QIODevice_ptr_quint32(
    const QHash<QIODevice *, quint32> *self,
    QIODevice *key) {
  return self->contains(key);
}

//  QHash<QIODevice *, quint32>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
quint32 ritual_map_get_QHash_QIODevice_ptr_quint32(
    const QHash<QIODevice *, quint32> *self,
    QIODevice *key) {
  return self->value(key);
}

//  QHash<QIODevice *, quint32>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QIODevice_ptr_quint32(
    QHash<QIODevice *, quint32> *self) {
  delete self;
}

//  Written by hand on 2026-12-07: the constructors, now that
//  CuteQIODevice fills in every function QIODevice leaves open
//  (readData and writeData, which Python writes).

//  QIODevice::QIODevice()
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN9QIODeviceC1Ev() {
  return new CuteQIODevice();
}

#if !defined(QT_NO_QOBJECT)
//  QIODevice::QIODevice(QObject *parent)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN9QIODeviceC1EP7QObject(QObject *parent) {
  return new CuteQIODevice(parent);
}
#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHash<QIODevice *, quint32>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QIODevice_ptr_quint32() {
  return new QMetaType(QMetaType::fromType<QHash<QIODevice *, quint32>>());
}

//  the QMetaAssociation of QHash<QIODevice *, quint32>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QIODevice_ptr_quint32() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QIODevice *, quint32>>());
}
