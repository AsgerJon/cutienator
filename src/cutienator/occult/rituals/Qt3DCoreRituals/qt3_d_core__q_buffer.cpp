//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qbuffer.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DCore/qbuffer.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DCore::QBuffer that Python can take functions over in. Every Qt3DCore::QBuffer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QBufferCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QBufferCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QBufferCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QBufferCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QBufferCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QBufferCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QBufferCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QBuffer : public Qt3DCore::QBuffer {
public:
  using Qt3DCore::QBuffer::QBuffer;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QBufferCall0 call = reinterpret_cast<CuteQt3DCore_QBufferCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QBufferCall1 call = reinterpret_cast<CuteQt3DCore_QBufferCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QBufferCall2 call = reinterpret_cast<CuteQt3DCore_QBufferCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DCore_QBufferCall3 call = reinterpret_cast<CuteQt3DCore_QBufferCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DCore_QBufferCall4 call = reinterpret_cast<CuteQt3DCore_QBufferCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DCore_QBufferCall5 call = reinterpret_cast<CuteQt3DCore_QBufferCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DCore_QBufferCall6 call = reinterpret_cast<CuteQt3DCore_QBufferCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DCore::QBuffer::metaObject();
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
    return Qt3DCore::QBuffer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QBuffer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore7QBuffer10metaObjectEv(
    const Qt3DCore::QBuffer *self) {
  return self->metaObject();
}

//  void *Qt3DCore::QBuffer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore7QBuffer11qt_metacastEPKc(
    Qt3DCore::QBuffer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QBuffer::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore7QBuffer11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QBuffer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DCore::QBuffer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore7QBuffer2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QBuffer::tr(s, c, n));
}

//  Qt3DCore::QBuffer::QBuffer(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_ZN8Qt3DCore7QBufferC1EPNS_5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DCore_QBuffer(parent);
}

//  Qt3DCore::QBuffer::~QBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBufferD1Ev(Qt3DCore::QBuffer *self) {
  delete self;
}

//  UsageType Qt3DCore::QBuffer::usage() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer::UsageType ritual_ZNK8Qt3DCore7QBuffer5usageEv(
    const Qt3DCore::QBuffer *self) {
  return self->usage();
}

//  AccessType Qt3DCore::QBuffer::accessType() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer::AccessType ritual_ZNK8Qt3DCore7QBuffer10accessTypeEv(
    const Qt3DCore::QBuffer *self) {
  return self->accessType();
}

//  void Qt3DCore::QBuffer::setData(const QByteArray &bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer7setDataERK10QByteArray(
    Qt3DCore::QBuffer *self,
    const QByteArray *bytes) {
  self->setData(*bytes);
}

//  QByteArray Qt3DCore::QBuffer::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK8Qt3DCore7QBuffer4dataEv(
    const Qt3DCore::QBuffer *self) {
  return new QByteArray(self->data());
}

//  void Qt3DCore::QBuffer::updateData(int offset, const QByteArray &bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer10updateDataEiRK10QByteArray(
    Qt3DCore::QBuffer *self,
    int offset,
    const QByteArray *bytes) {
  self->updateData(offset, *bytes);
}

//  void Qt3DCore::QBuffer::setUsage(UsageType usage)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer8setUsageENS0_9UsageTypeE(
    Qt3DCore::QBuffer *self,
    Qt3DCore::QBuffer::UsageType usage) {
  self->setUsage(usage);
}

//  void Qt3DCore::QBuffer::setAccessType(AccessType access)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer13setAccessTypeENS0_10AccessTypeE(
    Qt3DCore::QBuffer *self,
    Qt3DCore::QBuffer::AccessType access) {
  self->setAccessType(access);
}

//  void Qt3DCore::QBuffer::dataChanged(const QByteArray &bytes)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer11dataChangedERK10QByteArray(
    Qt3DCore::QBuffer *self,
    const QByteArray *bytes) {
  self->dataChanged(*bytes);
}

//  void Qt3DCore::QBuffer::usageChanged(UsageType usage)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer12usageChangedENS0_9UsageTypeE(
    Qt3DCore::QBuffer *self,
    Qt3DCore::QBuffer::UsageType usage) {
  self->usageChanged(usage);
}

//  void Qt3DCore::QBuffer::accessTypeChanged(AccessType access)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer17accessTypeChangedENS0_10AccessTypeE(
    Qt3DCore::QBuffer *self,
    Qt3DCore::QBuffer::AccessType access) {
  self->accessTypeChanged(access);
}

//  void Qt3DCore::QBuffer::dataAvailable()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QBuffer13dataAvailableEv(Qt3DCore::QBuffer *self) {
  self->dataAvailable();
}

//  QBufferPrivate *Qt3DCore::QBuffer::d_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QBufferPrivate *ritual_ZN8Qt3DCore7QBuffer6d_funcEv(
    Qt3DCore::QBuffer *self) {
  return self->d_func();
}

//  const QBufferPrivate *Qt3DCore::QBuffer::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QBufferPrivate *ritual_ZNK8Qt3DCore7QBuffer6d_funcEv(
    const Qt3DCore::QBuffer *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DCore_QBuffer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QBuffer(
    Qt3DCore::QBuffer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QBuffer *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QBuffer, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QBuffer() {
  return &Qt3DCore::QBuffer::staticMetaObject;
}
