//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectnode.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QRemoteObjectRegistryHost that Python can take functions over in. Every QRemoteObjectRegistryHost
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQRemoteObjectRegistryHostCall0)(const void *, const QUrl *, int *);
typedef void (*CuteQRemoteObjectRegistryHostCall1)(const void *, const QString *, int *);
typedef const QUrl * (*CuteQRemoteObjectRegistryHostCall2)(const void *, int *);
typedef bool (*CuteQRemoteObjectRegistryHostCall3)(const void *, const QUrl *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryHostCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectRegistryHostCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectRegistryHostCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryHostCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryHostCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryHostCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectRegistryHostCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectRegistryHost : public QRemoteObjectRegistryHost {
public:
  using QRemoteObjectRegistryHost::QRemoteObjectRegistryHost;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QRemoteObjectNode7setNameERK7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QRemoteObjectHostBase7hostUrlEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QRemoteObjectHostBase10setHostUrlERK4QUrlNS_14AllowedSchemasE")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QRemoteObjectRegistryHost::setRegistryUrl(const QUrl
  //      &registryUrl)
  bool setRegistryUrl(const QUrl &registryUrl) override {
    if (taken[0]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall0 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall0>(taken[0]);
      bool given = call(this, &registryUrl, &handled);
      if (handled) return given;
    }
    return QRemoteObjectRegistryHost::setRegistryUrl(registryUrl);
  }

  //  void QRemoteObjectHostBase::setName(const QString &name)
  void setName(const QString &name) override {
    if (taken[1]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall1 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall1>(taken[1]);
      call(this, &name, &handled);
      if (handled) return;
    }
    QRemoteObjectHostBase::setName(name);
  }

  //  QUrl QRemoteObjectHostBase::hostUrl() const
  QUrl hostUrl() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall2 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall2>(taken[2]);
      const QUrl * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QRemoteObjectHostBase::hostUrl();
  }

  //  bool QRemoteObjectHostBase::setHostUrl(const QUrl &hostAddress,
  //      AllowedSchemas allowedSchemas)
  bool setHostUrl(
      const QUrl &hostAddress,
      QRemoteObjectHostBase::AllowedSchemas allowedSchemas) override {
    if (taken[3]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall3 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall3>(taken[3]);
      bool given = call(this, &hostAddress, static_cast<int>(allowedSchemas), &handled);
      if (handled) return given;
    }
    return QRemoteObjectHostBase::setHostUrl(hostAddress, allowedSchemas);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QRemoteObjectNode::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[4]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall4 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall4>(taken[4]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QRemoteObjectNode::timerEvent(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall5 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall5>(taken[5]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall6 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall6>(taken[6]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall7 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall8 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall9 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQRemoteObjectRegistryHostCall10 call = reinterpret_cast<CuteQRemoteObjectRegistryHostCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectRegistryHost::metaObject();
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
    return QRemoteObjectRegistryHost::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectRegistryHost::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QRemoteObjectRegistryHost10metaObjectEv(
    const QRemoteObjectRegistryHost *self) {
  return self->metaObject();
}

//  void *QRemoteObjectRegistryHost::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QRemoteObjectRegistryHost11qt_metacastEPKc(
    QRemoteObjectRegistryHost *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectRegistryHost::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QRemoteObjectRegistryHost11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectRegistryHost *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRemoteObjectRegistryHost::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QRemoteObjectRegistryHost2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRemoteObjectRegistryHost::tr(s, c, n));
}

//  QRemoteObjectRegistryHost::QRemoteObjectRegistryHost(const QUrl
//      &registryAddress, QObject *parent)
extern "C" Q_DECL_EXPORT
QRemoteObjectRegistryHost *ritual_ZN25QRemoteObjectRegistryHostC1ERK4QUrlP7QObject(
    const QUrl *registryAddress,
    QObject *parent) {
  return new CuteQRemoteObjectRegistryHost(*registryAddress, parent);
}

//  QRemoteObjectRegistryHost::~QRemoteObjectRegistryHost()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRemoteObjectRegistryHostD1Ev(
    QRemoteObjectRegistryHost *self) {
  delete self;
}

//  bool QRemoteObjectRegistryHost::setRegistryUrl(const QUrl &registryUrl)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QRemoteObjectRegistryHost14setRegistryUrlERK4QUrl(
    QRemoteObjectRegistryHost *self,
    const QUrl *registryUrl) {
  return self->setRegistryUrl(*registryUrl);
}

//  QRemoteObjectRegistryHost::QRemoteObjectRegistryHost(QRemoteObjectRegistr
//      yHostPrivate &a0, QObject *a1)
extern "C" Q_DECL_EXPORT
QRemoteObjectRegistryHost *ritual_ZN25QRemoteObjectRegistryHostC1ER32QRemoteObjectRegistryHostPrivateP7QObject(
    QRemoteObjectRegistryHostPrivate *a0,
    QObject *a1) {
  return new CuteQRemoteObjectRegistryHost(*a0, a1);
}

//  QRemoteObjectRegistryHostPrivate *QRemoteObjectRegistryHost::d_func()
extern "C" Q_DECL_EXPORT
QRemoteObjectRegistryHostPrivate *ritual_ZN25QRemoteObjectRegistryHost6d_funcEv(
    QRemoteObjectRegistryHost *self) {
  return self->d_func();
}

//  const QRemoteObjectRegistryHostPrivate
//      *QRemoteObjectRegistryHost::d_func() const
extern "C" Q_DECL_EXPORT
const QRemoteObjectRegistryHostPrivate *ritual_ZNK25QRemoteObjectRegistryHost6d_funcEv(
    const QRemoteObjectRegistryHost *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQRemoteObjectRegistryHost, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectRegistryHost(
    QRemoteObjectRegistryHost *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectRegistryHost *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectRegistryHost, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectRegistryHost() {
  return &QRemoteObjectRegistryHost::staticMetaObject;
}

//  bool QRemoteObjectRegistryHost::setRegistryUrl(const QUrl &registryUrl)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN25QRemoteObjectRegistryHost14setRegistryUrlERK4QUrl(
    QRemoteObjectRegistryHost *self,
    const QUrl *registryUrl) {
  return self->QRemoteObjectRegistryHost::setRegistryUrl(*registryUrl);
}
