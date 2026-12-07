//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectnode.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand: 'ritual_callback_ZN21QRemoteObjectHostBase5pro
//  xyERK4QUrlS2_St8functionIFb11QStringViewS4_EE', 'ritual_callback_ZN21QRem
//  oteObjectHostBase12reverseProxyESt8functionIFb11QStringViewS1_EE'. Kept
//  as it is when the generator runs again.
//  Edited by hand on 2026-12-06: ritual_cute_host_proxy, for
//  QRemoteObjectHostBase.proxy, and ritual_cute_host_reverse_proxy, for
//  QRemoteObjectHostBase.reverseProxy.
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QString>
#include <QtCore/QList>
#include <QtCore/QUrl>
#include <QtRemoteObjects/QRemoteObjectHostBase>
#include <functional>
#include <memory>

//  Only a class built on QRemoteObjectHostBase may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRemoteObjectHostBase : QRemoteObjectHostBase {
  using QRemoteObjectHostBase::hostUrl;
  using QRemoteObjectHostBase::setHostUrl;
};

//  A QRemoteObjectHostBase that Python can take functions over in. Every QRemoteObjectHostBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRemoteObjectHostBaseCall0)(const void *, const QString *, int *);
typedef const QUrl * (*CuteQRemoteObjectHostBaseCall1)(const void *, int *);
typedef bool (*CuteQRemoteObjectHostBaseCall2)(const void *, const QUrl *, int, int *);
typedef bool (*CuteQRemoteObjectHostBaseCall3)(const void *, const QUrl *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectHostBaseCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectHostBaseCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectHostBaseCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectHostBaseCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectHostBaseCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectHostBaseCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectHostBaseCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectHostBase : public QRemoteObjectHostBase {
public:
  using QRemoteObjectHostBase::QRemoteObjectHostBase;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QRemoteObjectNode7setNameERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QRemoteObjectHostBase7hostUrlEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QRemoteObjectHostBase10setHostUrlERK4QUrlNS_14AllowedSchemasE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QRemoteObjectNode14setRegistryUrlERK4QUrl")) {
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

  //  void QRemoteObjectHostBase::setName(const QString &name)
  void setName(const QString &name) override {
    if (taken[0]) {
      int handled = 0;
      CuteQRemoteObjectHostBaseCall0 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall0>(taken[0]);
      call(this, &name, &handled);
      if (handled) return;
    }
    QRemoteObjectHostBase::setName(name);
  }

  //  QUrl QRemoteObjectHostBase::hostUrl() const
  QUrl hostUrl() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQRemoteObjectHostBaseCall1 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall1>(taken[1]);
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
    if (taken[2]) {
      int handled = 0;
      CuteQRemoteObjectHostBaseCall2 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall2>(taken[2]);
      bool given = call(this, &hostAddress, static_cast<int>(allowedSchemas), &handled);
      if (handled) return given;
    }
    return QRemoteObjectHostBase::setHostUrl(hostAddress, allowedSchemas);
  }

  //  bool QRemoteObjectNode::setRegistryUrl(const QUrl &registryAddress)
  bool setRegistryUrl(const QUrl &registryAddress) override {
    if (taken[3]) {
      int handled = 0;
      CuteQRemoteObjectHostBaseCall3 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall3>(taken[3]);
      bool given = call(this, &registryAddress, &handled);
      if (handled) return given;
    }
    return QRemoteObjectNode::setRegistryUrl(registryAddress);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QRemoteObjectNode::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[4]) {
      int handled = 0;
      CuteQRemoteObjectHostBaseCall4 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall4>(taken[4]);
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
      CuteQRemoteObjectHostBaseCall5 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall5>(taken[5]);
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
      CuteQRemoteObjectHostBaseCall6 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall6>(taken[6]);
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
      CuteQRemoteObjectHostBaseCall7 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall7>(taken[7]);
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
      CuteQRemoteObjectHostBaseCall8 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall8>(taken[8]);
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
      CuteQRemoteObjectHostBaseCall9 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall9>(taken[9]);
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
      CuteQRemoteObjectHostBaseCall10 call = reinterpret_cast<CuteQRemoteObjectHostBaseCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectHostBase::metaObject();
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
    return QRemoteObjectHostBase::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectHostBase::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QRemoteObjectHostBase10metaObjectEv(
    const QRemoteObjectHostBase *self) {
  return self->metaObject();
}

//  void *QRemoteObjectHostBase::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QRemoteObjectHostBase11qt_metacastEPKc(
    QRemoteObjectHostBase *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectHostBase::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QRemoteObjectHostBase11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectHostBase *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRemoteObjectHostBase::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QRemoteObjectHostBase2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRemoteObjectHostBase::tr(s, c, n));
}

//  QRemoteObjectHostBase::~QRemoteObjectHostBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectHostBaseD1Ev(QRemoteObjectHostBase *self) {
  delete self;
}

//  void QRemoteObjectHostBase::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectHostBase7setNameERK7QString(
    QRemoteObjectHostBase *self,
    const QString *name) {
  self->setName(*name);
}

//  bool QRemoteObjectHostBase::enableRemoting(QObject *object, const QString
//      &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectHostBase14enableRemotingEP7QObjectRK7QString(
    QRemoteObjectHostBase *self,
    QObject *object,
    const QString *name) {
  return self->enableRemoting(object, *name);
}

//  bool QRemoteObjectHostBase::enableRemoting(QAbstractItemModel *model,
//      const QString &name, const QList<int> roles, QItemSelectionModel
//      *selectionModel)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectHostBase14enableRemotingEP18QAbstractItemModelRK7QString5QListIiEP19QItemSelectionModel(
    QRemoteObjectHostBase *self,
    QAbstractItemModel *model,
    const QString *name,
    const QList<int> *roles,
    QItemSelectionModel *selectionModel) {
  return self->enableRemoting(model, *name, *roles, selectionModel);
}

//  bool QRemoteObjectHostBase::disableRemoting(QObject *remoteObject)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectHostBase15disableRemotingEP7QObject(
    QRemoteObjectHostBase *self,
    QObject *remoteObject) {
  return self->disableRemoting(remoteObject);
}

//  void QRemoteObjectHostBase::addHostSideConnection(QIODevice *ioDevice)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectHostBase21addHostSideConnectionEP9QIODevice(
    QRemoteObjectHostBase *self,
    QIODevice *ioDevice) {
  self->addHostSideConnection(ioDevice);
}

//  bool QRemoteObjectHostBase::proxy(const QUrl &registryUrl, const QUrl
//      &hostUrl, RemoteObjectNameFilter filter)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectHostBase5proxyERK4QUrlS2_St8functionIFb11QStringViewS4_EE(
    QRemoteObjectHostBase *self,
    const QUrl *registryUrl,
    const QUrl *hostUrl,
    const QRemoteObjectHostBase::RemoteObjectNameFilter *filter) {
  return self->proxy(*registryUrl, *hostUrl, *filter);
}

//  bool QRemoteObjectHostBase::reverseProxy(RemoteObjectNameFilter filter)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectHostBase12reverseProxyESt8functionIFb11QStringViewS1_EE(
    QRemoteObjectHostBase *self,
    const QRemoteObjectHostBase::RemoteObjectNameFilter *filter) {
  return self->reverseProxy(*filter);
}

//  QUrl QRemoteObjectHostBase::hostUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK21QRemoteObjectHostBase7hostUrlEv(
    const QRemoteObjectHostBase *self) {
  return new QUrl(self->hostUrl());
}

//  bool QRemoteObjectHostBase::setHostUrl(const QUrl &hostAddress,
//      AllowedSchemas allowedSchemas)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectHostBase10setHostUrlERK4QUrlNS_14AllowedSchemasE(
    QRemoteObjectHostBase *self,
    const QUrl *hostAddress,
    QRemoteObjectHostBase::AllowedSchemas allowedSchemas) {
  return self->setHostUrl(*hostAddress, allowedSchemas);
}

//  QRemoteObjectHostBase::QRemoteObjectHostBase(QRemoteObjectHostBasePrivate
//      &a0, QObject *a1)
extern "C" Q_DECL_EXPORT
QRemoteObjectHostBase *ritual_ZN21QRemoteObjectHostBaseC1ER28QRemoteObjectHostBasePrivateP7QObject(
    QRemoteObjectHostBasePrivate *a0,
    QObject *a1) {
  return new CuteQRemoteObjectHostBase(*a0, a1);
}

//  bool QRemoteObjectHostBase::enableRemoting(QObject *object, const
//      SourceApiMap *a1, QObject *adapter)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectHostBase14enableRemotingEP7QObjectPK12SourceApiMapS1_(
    QRemoteObjectHostBase *self,
    QObject *object,
    const SourceApiMap *a1,
    QObject *adapter) {
  return self->enableRemoting(object, a1, adapter);
}

//  QRemoteObjectHostBasePrivate *QRemoteObjectHostBase::d_func()
extern "C" Q_DECL_EXPORT
QRemoteObjectHostBasePrivate *ritual_ZN21QRemoteObjectHostBase6d_funcEv(
    QRemoteObjectHostBase *self) {
  return self->d_func();
}

//  const QRemoteObjectHostBasePrivate *QRemoteObjectHostBase::d_func() const
extern "C" Q_DECL_EXPORT
const QRemoteObjectHostBasePrivate *ritual_ZNK21QRemoteObjectHostBase6d_funcEv(
    const QRemoteObjectHostBase *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQRemoteObjectHostBase, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectHostBase(
    QRemoteObjectHostBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectHostBase *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectHostBase, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectHostBase() {
  return &QRemoteObjectHostBase::staticMetaObject;
}

//  void QRemoteObjectHostBase::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QRemoteObjectHostBase7setNameERK7QString(
    QRemoteObjectHostBase *self,
    const QString *name) {
  self->QRemoteObjectHostBase::setName(*name);
}

//  QUrl QRemoteObjectHostBase::hostUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_own_ZNK21QRemoteObjectHostBase7hostUrlEv(
    const QRemoteObjectHostBase *self) {
  return new QUrl(
      static_cast<const OwnQRemoteObjectHostBase *>(self)->OwnQRemoteObjectHostBase::hostUrl());
}

//  bool QRemoteObjectHostBase::setHostUrl(const QUrl &hostAddress,
//      AllowedSchemas allowedSchemas)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QRemoteObjectHostBase10setHostUrlERK4QUrlNS_14AllowedSchemasE(
    QRemoteObjectHostBase *self,
    const QUrl *hostAddress,
    QRemoteObjectHostBase::AllowedSchemas allowedSchemas) {
  return static_cast<OwnQRemoteObjectHostBase *>(self)->OwnQRemoteObjectHostBase::setHostUrl(
      *hostAddress,
      allowedSchemas);
}

//  bool QRemoteObjectHostBase::proxy(const QUrl &registryUrl, const QUrl
//      &hostUrl, RemoteObjectNameFilter filter)
extern "C" Q_DECL_EXPORT
bool ritual_callback_ZN21QRemoteObjectHostBase5proxyERK4QUrlS2_St8functionIFb11QStringViewS4_EE(
    QRemoteObjectHostBase *self,
    const QUrl *registryUrl,
    const QUrl *hostUrl,
    void *call,
    void *context) {
  auto function = reinterpret_cast<bool (*)(
      void *, const QString *, const QString *)>(call);
  auto filter = [function, context](QStringView a, QStringView b) {
    const QString first = a.toString();
    const QString second = b.toString();
    return function(context, &first, &second);
  };
  return self->proxy(*registryUrl, *hostUrl, filter);
}

//  bool QRemoteObjectHostBase::reverseProxy(RemoteObjectNameFilter filter)
extern "C" Q_DECL_EXPORT
bool ritual_callback_ZN21QRemoteObjectHostBase12reverseProxyESt8functionIFb11QStringViewS1_EE(
    QRemoteObjectHostBase *self,
    void *call,
    void *context) {
  auto function = reinterpret_cast<bool (*)(
      void *, const QString *, const QString *)>(call);
  auto filter = [function, context](QStringView a, QStringView b) {
    const QString first = a.toString();
    const QString second = b.toString();
    return function(context, &first, &second);
  };
  return self->reverseProxy(filter);
}

//  The name filter of ritual_cute_host_proxy and
//  ritual_cute_host_reverse_proxy, written by hand on 2026-12-06: a
//  functor of C++ calling 'call' with 'key' and a copy, as a QString, of
//  each of the two texts Qt hands it (the name of the object and the name
//  of its type), and giving Qt what that gives. Qt copies the filter as it
//  sees fit; 'drop' is called with 'key' when the last copy goes, which
//  the shared pointer counts, so Python holds its function exactly as
//  long as Qt may call it.
namespace {
QRemoteObjectHostBase::RemoteObjectNameFilter cuteNameFilter(
    bool (*call)(void *, const QString *, const QString *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return [call, held](QStringView name, QStringView typeName) {
    const QString first = name.toString();
    const QString second = typeName.toString();
    return call(held.get(), &first, &second);
  };
}
}  // namespace

//  bool QRemoteObjectHostBase::proxy(const QUrl &registryUrl, const QUrl
//      &hostUrl, RemoteObjectNameFilter filter), written by hand on
//  2026-12-06, for QRemoteObjectHostBase.proxy: the filter is the functor
//  of cuteNameFilter. Qt keeps it in its proxy until the node goes, and
//  lets go of it at once where it refuses to proxy. Without 'call', Qt's
//  own default filter runs, taking every object, as when the filter is
//  left out in C++; nothing is kept then.
extern "C" Q_DECL_EXPORT
bool ritual_cute_host_proxy(
    QRemoteObjectHostBase *self,
    bool (*call)(void *, const QString *, const QString *),
    void (*drop)(void *),
    void *key,
    const QUrl *registryUrl,
    const QUrl *hostUrl) {
  if (!call)
    return self->proxy(*registryUrl, *hostUrl);
  return self->proxy(
      *registryUrl, *hostUrl, cuteNameFilter(call, drop, key));
}

//  bool QRemoteObjectHostBase::reverseProxy(RemoteObjectNameFilter
//      filter), written by hand on 2026-12-06, for
//  QRemoteObjectHostBase.reverseProxy: the filter is the functor of
//  cuteNameFilter, kept and let go as for ritual_cute_host_proxy. Without
//  'call', Qt's own default filter runs, taking every object.
extern "C" Q_DECL_EXPORT
bool ritual_cute_host_reverse_proxy(
    QRemoteObjectHostBase *self,
    bool (*call)(void *, const QString *, const QString *),
    void (*drop)(void *),
    void *key) {
  if (!call)
    return self->reverseProxy();
  return self->reverseProxy(cuteNameFilter(call, drop, key));
}
