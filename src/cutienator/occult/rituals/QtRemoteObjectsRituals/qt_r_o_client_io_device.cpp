//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
//  lost.
//  Edited by hand on 2026-12-23 (the ledger's P247): the destructor of the
//  Cute++ class, which closes the device; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qset.h>
#include <iterator>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QtROClientIoDevice may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQtROClientIoDevice : QtROClientIoDevice {
  using QtROClientIoDevice::deviceType;
};

//  A QtROClientIoDevice that Python can take functions over in. Every QtROClientIoDevice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQtROClientIoDeviceCall0)(const void *, int *);
typedef void (*CuteQtROClientIoDeviceCall1)(const void *, int *);
typedef QString * (*CuteQtROClientIoDeviceCall2)(const void *, int *);
typedef void (*CuteQtROClientIoDeviceCall3)(const void *, const QByteArray *, int *);
typedef void (*CuteQtROClientIoDeviceCall4)(const void *, const QByteArray *, qint64, int *);
typedef bool (*CuteQtROClientIoDeviceCall5)(const void *, int *);
typedef void (*CuteQtROClientIoDeviceCall6)(const void *, int *);
typedef qint64 (*CuteQtROClientIoDeviceCall7)(const void *, int *);
typedef void * (*CuteQtROClientIoDeviceCall8)(const void *, int *);
typedef void (*CuteQtROClientIoDeviceCall9)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtROClientIoDeviceCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtROClientIoDeviceCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROClientIoDeviceCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROClientIoDeviceCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROClientIoDeviceCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROClientIoDeviceCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROClientIoDeviceCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtROClientIoDevice : public QtROClientIoDevice {
public:
  using QtROClientIoDevice::QtROClientIoDevice;
  void *taken[17] = {};

  //  Written by hand on 2026-12-23 (the ledger's P247). Qt's destructor
  //  closes a device that is still open, by 'doClose', which no class writes
  //  any more by then, and the program ends. A class of C++ closes it in its
  //  own, as is done here. Python's 'doClose' is not asked: its object goes.
  ~CuteQtROClientIoDevice() override {
    taken[9] = nullptr;
    if (!isClosing())
      QtROIoDeviceBase::close();
  }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18QtROClientIoDevice15connectToServerEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QtROClientIoDevice22doDisconnectFromServerEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase10deviceTypeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase5writeERK10QByteArray")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase5writeERK10QByteArrayx")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase6isOpenEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase5closeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase14bytesAvailableEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase10connectionEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase7doCloseEv")) {
      taken[9] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QtROClientIoDevice::connectToServer()
  void connectToServer() override {
    if (taken[0]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall0 call = reinterpret_cast<CuteQtROClientIoDeviceCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QtROClientIoDevice::doDisconnectFromServer()
  void doDisconnectFromServer() override {
    if (taken[1]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall1 call = reinterpret_cast<CuteQtROClientIoDeviceCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  QString QtROClientIoDevice::deviceType() const
  QString deviceType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall2 call = reinterpret_cast<CuteQtROClientIoDeviceCall2>(taken[2]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QtROClientIoDevice::deviceType();
  }

  //  void QtROIoDeviceBase::write(const QByteArray &data)
  void write(const QByteArray &data) override {
    if (taken[3]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall3 call = reinterpret_cast<CuteQtROClientIoDeviceCall3>(taken[3]);
      call(this, &data, &handled);
      if (handled) return;
    }
    QtROIoDeviceBase::write(data);
  }

  //  void QtROIoDeviceBase::write(const QByteArray &data, qint64 a1)
  void write(const QByteArray &data, qint64 a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall4 call = reinterpret_cast<CuteQtROClientIoDeviceCall4>(taken[4]);
      call(this, &data, a1, &handled);
      if (handled) return;
    }
    QtROIoDeviceBase::write(data, a1);
  }

  //  bool QtROIoDeviceBase::isOpen() const
  bool isOpen() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall5 call = reinterpret_cast<CuteQtROClientIoDeviceCall5>(taken[5]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QtROIoDeviceBase::isOpen();
  }

  //  void QtROIoDeviceBase::close()
  void close() override {
    if (taken[6]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall6 call = reinterpret_cast<CuteQtROClientIoDeviceCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QtROIoDeviceBase::close();
  }

  //  qint64 QtROIoDeviceBase::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall7 call = reinterpret_cast<CuteQtROClientIoDeviceCall7>(taken[7]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QtROIoDeviceBase::bytesAvailable();
  }

  //  QIODevice *QtROIoDeviceBase::connection() const
  QIODevice *connection() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall8 call = reinterpret_cast<CuteQtROClientIoDeviceCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QIODevice *>(given);
    }
    return {};
  }

  //  void QtROIoDeviceBase::doClose()
  void doClose() override {
    if (taken[9]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall9 call = reinterpret_cast<CuteQtROClientIoDeviceCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall10 call = reinterpret_cast<CuteQtROClientIoDeviceCall10>(taken[10]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall11 call = reinterpret_cast<CuteQtROClientIoDeviceCall11>(taken[11]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall12 call = reinterpret_cast<CuteQtROClientIoDeviceCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall13 call = reinterpret_cast<CuteQtROClientIoDeviceCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall14 call = reinterpret_cast<CuteQtROClientIoDeviceCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall15 call = reinterpret_cast<CuteQtROClientIoDeviceCall15>(taken[15]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int handled = 0;
      CuteQtROClientIoDeviceCall16 call = reinterpret_cast<CuteQtROClientIoDeviceCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QtROClientIoDevice::metaObject();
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
    return QtROClientIoDevice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtROClientIoDevice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QtROClientIoDevice10metaObjectEv(
    const QtROClientIoDevice *self) {
  return self->metaObject();
}

//  void *QtROClientIoDevice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QtROClientIoDevice11qt_metacastEPKc(
    QtROClientIoDevice *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtROClientIoDevice::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QtROClientIoDevice11qt_metacallEN11QMetaObject4CallEiPPv(
    QtROClientIoDevice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QtROClientIoDevice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QtROClientIoDevice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtROClientIoDevice::tr(s, c, n));
}

//  QtROClientIoDevice::QtROClientIoDevice(QObject *parent)
extern "C" Q_DECL_EXPORT
QtROClientIoDevice *ritual_ZN18QtROClientIoDeviceC1EP7QObject(
    QObject *parent) {
  return new CuteQtROClientIoDevice(parent);
}

//  QtROClientIoDevice::~QtROClientIoDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QtROClientIoDeviceD1Ev(QtROClientIoDevice *self) {
  delete self;
}

//  void QtROClientIoDevice::disconnectFromServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QtROClientIoDevice20disconnectFromServerEv(
    QtROClientIoDevice *self) {
  self->disconnectFromServer();
}

//  void QtROClientIoDevice::connectToServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QtROClientIoDevice15connectToServerEv(
    QtROClientIoDevice *self) {
  self->connectToServer();
}

//  QUrl QtROClientIoDevice::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK18QtROClientIoDevice3urlEv(const QtROClientIoDevice *self) {
  return new QUrl(self->url());
}

//  void QtROClientIoDevice::shouldReconnect(QtROClientIoDevice *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QtROClientIoDevice15shouldReconnectEPS_(
    QtROClientIoDevice *self,
    QtROClientIoDevice *a0) {
  self->shouldReconnect(a0);
}

//  void QtROClientIoDevice::setError(QRemoteObjectNode::ErrorCode a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QtROClientIoDevice8setErrorEN17QRemoteObjectNode9ErrorCodeE(
    QtROClientIoDevice *self,
    QRemoteObjectNode::ErrorCode a0) {
  self->setError(a0);
}

//  void QtROClientIoDevice::doDisconnectFromServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QtROClientIoDevice22doDisconnectFromServerEv(
    QtROClientIoDevice *self) {
  self->doDisconnectFromServer();
}

//  QString QtROClientIoDevice::deviceType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QtROClientIoDevice10deviceTypeEv(
    const QtROClientIoDevice *self) {
  return new QString(self->deviceType());
}

//  void QtROClientIoDevice::setUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QtROClientIoDevice6setUrlERK4QUrl(
    QtROClientIoDevice *self,
    const QUrl *url) {
  self->setUrl(*url);
}



//  a Python function taken by a CuteQtROClientIoDevice, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtROClientIoDevice(
    QtROClientIoDevice *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtROClientIoDevice *>(self)->take(key, call);
}

//  the method list moc wrote for QtROClientIoDevice, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtROClientIoDevice() {
  return &QtROClientIoDevice::staticMetaObject;
}

//  QString QtROClientIoDevice::deviceType() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18QtROClientIoDevice10deviceTypeEv(
    const QtROClientIoDevice *self) {
  return new QString(
      static_cast<const OwnQtROClientIoDevice *>(self)->OwnQtROClientIoDevice::deviceType());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QtROClientIoDevice *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QtROClientIoDevice *> *ritual_qset_make_QtROClientIoDevice_ptr() {
  return new QSet<QtROClientIoDevice *>();
}

//  void QSet<QtROClientIoDevice *>::insert(const QtROClientIoDevice *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QtROClientIoDevice_ptr(
    QSet<QtROClientIoDevice *> *self,
    QtROClientIoDevice *element) {
  self->insert(element);
}

//  qsizetype QSet<QtROClientIoDevice *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QtROClientIoDevice_ptr(
    const QSet<QtROClientIoDevice *> *self) {
  return self->size();
}

//  const QtROClientIoDevice * &QSet<QtROClientIoDevice
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QtROClientIoDevice *ritual_qset_at_QtROClientIoDevice_ptr(
    const QSet<QtROClientIoDevice *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QtROClientIoDevice *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QtROClientIoDevice_ptr(
    QSet<QtROClientIoDevice *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSet<QtROClientIoDevice *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QtROClientIoDevice_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QtROClientIoDevice *>>());
}

//  the QMetaSequence of QSet<QtROClientIoDevice *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QtROClientIoDevice_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QtROClientIoDevice *>>());
}

//  the QMetaAssociation of QSet<QtROClientIoDevice *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QtROClientIoDevice_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QtROClientIoDevice *>>());
}
