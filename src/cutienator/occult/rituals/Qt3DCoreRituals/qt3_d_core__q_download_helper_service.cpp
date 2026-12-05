//  Written by hand on 2026-11-25 from
//  Qt3DCore/6.12.0/Qt3DCore/private/qdownloadhelperservice_p.h, Qt 6.12.0,
//  from Qt's source. Kept as it is when the generator runs again. Not
//  written: 'submitRequest' and 'cancelRequest' (they take a QSharedPointer,
//  a template).
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/6.12.0/Qt3DCore/private/qdownloadhelperservice_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qurl.h>
#include <cstring>

//  A Qt3DCore::QDownloadHelperService that Python can take functions over in.
//  Every Qt3DCore::QDownloadHelperService Python makes is one. Each
//  function below asks the Python function handed over for it, and runs
//  Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QDownloadHelperServiceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QDownloadHelperServiceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QDownloadHelperServiceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QDownloadHelperServiceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QDownloadHelperServiceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QDownloadHelperServiceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QDownloadHelperServiceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QDownloadHelperService : public Qt3DCore::QDownloadHelperService {
public:
  using Qt3DCore::QDownloadHelperService::QDownloadHelperService;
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
      CuteQt3DCore_QDownloadHelperServiceCall0 call = reinterpret_cast<CuteQt3DCore_QDownloadHelperServiceCall0>(taken[0]);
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
      CuteQt3DCore_QDownloadHelperServiceCall1 call = reinterpret_cast<CuteQt3DCore_QDownloadHelperServiceCall1>(taken[1]);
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
      CuteQt3DCore_QDownloadHelperServiceCall2 call = reinterpret_cast<CuteQt3DCore_QDownloadHelperServiceCall2>(taken[2]);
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
      CuteQt3DCore_QDownloadHelperServiceCall3 call = reinterpret_cast<CuteQt3DCore_QDownloadHelperServiceCall3>(taken[3]);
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
      CuteQt3DCore_QDownloadHelperServiceCall4 call = reinterpret_cast<CuteQt3DCore_QDownloadHelperServiceCall4>(taken[4]);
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
      CuteQt3DCore_QDownloadHelperServiceCall5 call = reinterpret_cast<CuteQt3DCore_QDownloadHelperServiceCall5>(taken[5]);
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
      CuteQt3DCore_QDownloadHelperServiceCall6 call = reinterpret_cast<CuteQt3DCore_QDownloadHelperServiceCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DCore::QDownloadHelperService::metaObject();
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
    return Qt3DCore::QDownloadHelperService::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QDownloadHelperService::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore22QDownloadHelperService10metaObjectEv(
    const Qt3DCore::QDownloadHelperService *self) {
  return self->metaObject();
}

//  QString Qt3DCore::QDownloadHelperService::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore22QDownloadHelperService2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QDownloadHelperService::tr(s, c, n));
}

//  QDownloadHelperService::QDownloadHelperService(const QString &description)
extern "C" Q_DECL_EXPORT
Qt3DCore::QDownloadHelperService *ritual_ZN8Qt3DCore22QDownloadHelperServiceC1ERK7QString(
    const QString *description) {
  return new CuteQt3DCore_QDownloadHelperService(*description);
}

//  QDownloadHelperService::~QDownloadHelperService()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QDownloadHelperServiceD1Ev(
    Qt3DCore::QDownloadHelperService *self) {
  delete self;
}

//  void QDownloadHelperService::cancelAllRequests()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QDownloadHelperService17cancelAllRequestsEv(
    Qt3DCore::QDownloadHelperService *self) {
  self->cancelAllRequests();
}

//  QString QDownloadHelperService::urlToLocalFileOrQrc(const QUrl &url)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore22QDownloadHelperService19urlToLocalFileOrQrcERK4QUrl(
    const QUrl *url) {
  return new QString(Qt3DCore::QDownloadHelperService::urlToLocalFileOrQrc(*url));
}

//  bool QDownloadHelperService::isLocal(const QUrl &url)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8Qt3DCore22QDownloadHelperService7isLocalERK4QUrl(
    const QUrl *url) {
  return Qt3DCore::QDownloadHelperService::isLocal(*url);
}

//  QDownloadHelperService *QDownloadHelperService::getService(QAspectEngine
//      *engine)
extern "C" Q_DECL_EXPORT
Qt3DCore::QDownloadHelperService *ritual_ZN8Qt3DCore22QDownloadHelperService10getServiceEPNS_13QAspectEngineE(
    Qt3DCore::QAspectEngine *engine) {
  return Qt3DCore::QDownloadHelperService::getService(engine);
}

//  QDownloadHelperServicePrivate *Qt3DCore::QDownloadHelperService::d_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QDownloadHelperServicePrivate *ritual_ZN8Qt3DCore22QDownloadHelperService6d_funcEv(
    Qt3DCore::QDownloadHelperService *self) {
  return self->d_func();
}

//  const QDownloadHelperServicePrivate
//      *Qt3DCore::QDownloadHelperService::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QDownloadHelperServicePrivate *ritual_ZNK8Qt3DCore22QDownloadHelperService6d_funcEv(
    const Qt3DCore::QDownloadHelperService *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DCore_QDownloadHelperService, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QDownloadHelperService(
    Qt3DCore::QDownloadHelperService *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QDownloadHelperService *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QDownloadHelperService, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QDownloadHelperService() {
  return &Qt3DCore::QDownloadHelperService::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void *Qt3DCore::QDownloadHelperService::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore22QDownloadHelperService11qt_metacastEPKc(
    Qt3DCore::QDownloadHelperService *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QDownloadHelperService::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore22QDownloadHelperService11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QDownloadHelperService *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void Qt3DCore::QDownloadHelperService::submitRequest(const
//      QDownloadRequestPtr &request)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QDownloadHelperService13submitRequestERK14QSharedPointerINS_16QDownloadRequestEE(
    Qt3DCore::QDownloadHelperService *self,
    const Qt3DCore::QDownloadRequestPtr *request) {
  self->submitRequest(*request);
}

//  void Qt3DCore::QDownloadHelperService::cancelRequest(const
//      QDownloadRequestPtr &request)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore22QDownloadHelperService13cancelRequestERK14QSharedPointerINS_16QDownloadRequestEE(
    Qt3DCore::QDownloadHelperService *self,
    const Qt3DCore::QDownloadRequestPtr *request) {
  self->cancelRequest(*request);
}
