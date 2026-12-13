//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/qcoapresourcediscoveryreply.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCoap/qcoapresourcediscoveryreply.h>
#include <QtCore/qstring.h>
#include <QtCoap/qcoapresource.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QCoapResourceDiscoveryReply that Python can take functions over in. Every QCoapResourceDiscoveryReply
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall0)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall1)(const void *, const char *, qint64, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall2)(const void *, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall3)(const void *, int, int *);
typedef void (*CuteQCoapResourceDiscoveryReplyCall4)(const void *, int *);
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall5)(const void *, int *);
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall6)(const void *, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall7)(const void *, qint64, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall8)(const void *, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall9)(const void *, int *);
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall10)(const void *, int *);
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall11)(const void *, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall12)(const void *, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall13)(const void *, int, int *);
typedef bool (*CuteQCoapResourceDiscoveryReplyCall14)(const void *, int, int *);
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall15)(const void *, char *, qint64, int *);
typedef qint64 (*CuteQCoapResourceDiscoveryReplyCall16)(const void *, qint64, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCoapResourceDiscoveryReplyCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCoapResourceDiscoveryReplyCall18)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoapResourceDiscoveryReplyCall19)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoapResourceDiscoveryReplyCall20)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoapResourceDiscoveryReplyCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoapResourceDiscoveryReplyCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCoapResourceDiscoveryReplyCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCoapResourceDiscoveryReply : public QCoapResourceDiscoveryReply {
public:
  using QCoapResourceDiscoveryReply::QCoapResourceDiscoveryReply;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QIODevice8readDataEPcx")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice9writeDataEPKcx")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12isSequentialEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5closeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice3posEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice4sizeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice4seekEx")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice5atEndEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice5resetEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice14bytesAvailableEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice12bytesToWriteEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QIODevice11canReadLineEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice16waitForReadyReadEi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QIODevice19waitForBytesWrittenEi")) {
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

  //  qint64 QCoapReply::readData(char *data, qint64 maxSize)
  qint64 readData(char *data, qint64 maxSize) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall0 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall0>(taken[0]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCoapReply::readData(data, maxSize);
  }

  //  qint64 QCoapReply::writeData(const char *data, qint64 maxSize)
  qint64 writeData(const char *data, qint64 maxSize) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall1 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall1>(taken[1]);
      qint64 cuteGiven = cuteCall(this, data, maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCoapReply::writeData(data, maxSize);
  }

  //  bool QIODevice::isSequential() const
  bool isSequential() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall2 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::isSequential();
  }

  //  bool QIODevice::open(QIODeviceBase::OpenMode mode)
  bool open(QIODeviceBase::OpenMode mode) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall3 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::open(mode);
  }

  //  void QIODevice::close()
  void close() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall4 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QIODevice::close();
  }

  //  qint64 QIODevice::pos() const
  qint64 pos() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall5 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall5>(taken[5]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::pos();
  }

  //  qint64 QIODevice::size() const
  qint64 size() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall6 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall6>(taken[6]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::size();
  }

  //  bool QIODevice::seek(qint64 pos)
  bool seek(qint64 pos) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall7 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::seek(pos);
  }

  //  bool QIODevice::atEnd() const
  bool atEnd() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall8 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::atEnd();
  }

  //  bool QIODevice::reset()
  bool reset() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall9 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::reset();
  }

  //  qint64 QIODevice::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall10 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall10>(taken[10]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesAvailable();
  }

  //  qint64 QIODevice::bytesToWrite() const
  qint64 bytesToWrite() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall11 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall11>(taken[11]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::bytesToWrite();
  }

  //  bool QIODevice::canReadLine() const
  bool canReadLine() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall12 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::canReadLine();
  }

  //  bool QIODevice::waitForReadyRead(int msecs)
  bool waitForReadyRead(int msecs) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall13 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForReadyRead(msecs);
  }

  //  bool QIODevice::waitForBytesWritten(int msecs)
  bool waitForBytesWritten(int msecs) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall14 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, msecs, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::waitForBytesWritten(msecs);
  }

  //  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
  qint64 readLineData(char *data, qint64 maxlen) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall15 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall15>(taken[15]);
      qint64 cuteGiven = cuteCall(this, data, maxlen, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIODevice::readLineData(data, maxlen);
  }

  //  qint64 QIODevice::skipData(qint64 maxSize)
  qint64 skipData(qint64 maxSize) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQCoapResourceDiscoveryReplyCall16 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall16>(taken[16]);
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
      CuteQCoapResourceDiscoveryReplyCall17 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall17>(taken[17]);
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
      CuteQCoapResourceDiscoveryReplyCall18 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall18>(taken[18]);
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
      CuteQCoapResourceDiscoveryReplyCall19 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall19>(taken[19]);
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
      CuteQCoapResourceDiscoveryReplyCall20 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall20>(taken[20]);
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
      CuteQCoapResourceDiscoveryReplyCall21 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall21>(taken[21]);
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
      CuteQCoapResourceDiscoveryReplyCall22 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall22>(taken[22]);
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
      CuteQCoapResourceDiscoveryReplyCall23 cuteCall = reinterpret_cast<CuteQCoapResourceDiscoveryReplyCall23>(taken[23]);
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
    return cuteClassMeta ? cuteClassMeta : QCoapResourceDiscoveryReply::metaObject();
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
    return QCoapResourceDiscoveryReply::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCoapResourceDiscoveryReply::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QCoapResourceDiscoveryReply10metaObjectEv(
    const QCoapResourceDiscoveryReply *self) {
  return self->metaObject();
}

//  void *QCoapResourceDiscoveryReply::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QCoapResourceDiscoveryReply11qt_metacastEPKc(
    QCoapResourceDiscoveryReply *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCoapResourceDiscoveryReply::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QCoapResourceDiscoveryReply11qt_metacallEN11QMetaObject4CallEiPPv(
    QCoapResourceDiscoveryReply *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCoapResourceDiscoveryReply::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QCoapResourceDiscoveryReply2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCoapResourceDiscoveryReply::tr(s, c, n));
}

//  QList<QCoapResource> QCoapResourceDiscoveryReply::resources() const
extern "C" Q_DECL_EXPORT
QList<QCoapResource> *ritual_ZNK27QCoapResourceDiscoveryReply9resourcesEv(
    const QCoapResourceDiscoveryReply *self) {
  return new QList<QCoapResource>(self->resources());
}

//  void QCoapResourceDiscoveryReply::discovered(QCoapResourceDiscoveryReply
//      *reply, QList<QCoapResource> resources)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QCoapResourceDiscoveryReply10discoveredEPS_5QListI13QCoapResourceE(
    QCoapResourceDiscoveryReply *self,
    QCoapResourceDiscoveryReply *reply,
    const QList<QCoapResource> *resources) {
  self->discovered(reply, *resources);
}

//  a Python function taken by a CuteQCoapResourceDiscoveryReply, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCoapResourceDiscoveryReply(
    QCoapResourceDiscoveryReply *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCoapResourceDiscoveryReply *>(self)->take(key, call);
}

//  the method list moc wrote for QCoapResourceDiscoveryReply, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCoapResourceDiscoveryReply() {
  return &QCoapResourceDiscoveryReply::staticMetaObject;
}
