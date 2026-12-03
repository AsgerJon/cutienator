//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSharedPointer>
#include <QtWebEngineCore/QtWebEngineCore>

//  A QQuickWebEngineAuthenticationDialogRequest that Python can take functions over in. Every QQuickWebEngineAuthenticationDialogRequest
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWebEngineAuthenticationDialogRequestCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWebEngineAuthenticationDialogRequestCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWebEngineAuthenticationDialogRequestCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWebEngineAuthenticationDialogRequestCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWebEngineAuthenticationDialogRequestCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWebEngineAuthenticationDialogRequestCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWebEngineAuthenticationDialogRequestCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickWebEngineAuthenticationDialogRequest : public QQuickWebEngineAuthenticationDialogRequest {
public:
  using QQuickWebEngineAuthenticationDialogRequest::QQuickWebEngineAuthenticationDialogRequest;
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
      CuteQQuickWebEngineAuthenticationDialogRequestCall0 call = reinterpret_cast<CuteQQuickWebEngineAuthenticationDialogRequestCall0>(taken[0]);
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
      CuteQQuickWebEngineAuthenticationDialogRequestCall1 call = reinterpret_cast<CuteQQuickWebEngineAuthenticationDialogRequestCall1>(taken[1]);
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
      CuteQQuickWebEngineAuthenticationDialogRequestCall2 call = reinterpret_cast<CuteQQuickWebEngineAuthenticationDialogRequestCall2>(taken[2]);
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
      CuteQQuickWebEngineAuthenticationDialogRequestCall3 call = reinterpret_cast<CuteQQuickWebEngineAuthenticationDialogRequestCall3>(taken[3]);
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
      CuteQQuickWebEngineAuthenticationDialogRequestCall4 call = reinterpret_cast<CuteQQuickWebEngineAuthenticationDialogRequestCall4>(taken[4]);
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
      CuteQQuickWebEngineAuthenticationDialogRequestCall5 call = reinterpret_cast<CuteQQuickWebEngineAuthenticationDialogRequestCall5>(taken[5]);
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
      CuteQQuickWebEngineAuthenticationDialogRequestCall6 call = reinterpret_cast<CuteQQuickWebEngineAuthenticationDialogRequestCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickWebEngineAuthenticationDialogRequest::metaObject();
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
    return QQuickWebEngineAuthenticationDialogRequest::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *QQuickWebEngineAuthenticationDialogRequest::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK42QQuickWebEngineAuthenticationDialogRequest10metaObjectEv(
    const QQuickWebEngineAuthenticationDialogRequest *self) {
  return self->metaObject();
}

//  void *QQuickWebEngineAuthenticationDialogRequest::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN42QQuickWebEngineAuthenticationDialogRequest11qt_metacastEPKc(
    QQuickWebEngineAuthenticationDialogRequest *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QQuickWebEngineAuthenticationDialogRequest::qt_metacall(QMetaObject::
//      Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN42QQuickWebEngineAuthenticationDialogRequest11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickWebEngineAuthenticationDialogRequest *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickWebEngineAuthenticationDialogRequest::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN42QQuickWebEngineAuthenticationDialogRequest2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      QQuickWebEngineAuthenticationDialogRequest::tr(
          s,
          c,
          n));
}

//  void
//      QQuickWebEngineAuthenticationDialogRequest::qt_qmlMarker_uncreatable(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN42QQuickWebEngineAuthenticationDialogRequest24qt_qmlMarker_uncreatableEv(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickWebEngineAuthenticationDialogRequest::~QQuickWebEngineAuthenticatio
//      nDialogRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN42QQuickWebEngineAuthenticationDialogRequestD1Ev(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  delete self;
}

//  QUrl QQuickWebEngineAuthenticationDialogRequest::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK42QQuickWebEngineAuthenticationDialogRequest3urlEv(
    const QQuickWebEngineAuthenticationDialogRequest *self) {
  return new QUrl(self->url());
}

//  QString QQuickWebEngineAuthenticationDialogRequest::realm() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK42QQuickWebEngineAuthenticationDialogRequest5realmEv(
    const QQuickWebEngineAuthenticationDialogRequest *self) {
  return new QString(self->realm());
}

//  QString QQuickWebEngineAuthenticationDialogRequest::proxyHost() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK42QQuickWebEngineAuthenticationDialogRequest9proxyHostEv(
    const QQuickWebEngineAuthenticationDialogRequest *self) {
  return new QString(self->proxyHost());
}

//  AuthenticationType QQuickWebEngineAuthenticationDialogRequest::type()
//      const
extern "C" Q_DECL_EXPORT
QQuickWebEngineAuthenticationDialogRequest::AuthenticationType ritual_ZNK42QQuickWebEngineAuthenticationDialogRequest4typeEv(
    const QQuickWebEngineAuthenticationDialogRequest *self) {
  return self->type();
}

//  bool QQuickWebEngineAuthenticationDialogRequest::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK42QQuickWebEngineAuthenticationDialogRequest10isAcceptedEv(
    const QQuickWebEngineAuthenticationDialogRequest *self) {
  return self->isAccepted();
}

//  void QQuickWebEngineAuthenticationDialogRequest::setAccepted(bool
//      accepted)
extern "C" Q_DECL_EXPORT
void ritual_ZN42QQuickWebEngineAuthenticationDialogRequest11setAcceptedEb(
    QQuickWebEngineAuthenticationDialogRequest *self,
    bool accepted) {
  self->setAccepted(accepted);
}

//  void QQuickWebEngineAuthenticationDialogRequest::dialogAccept(const
//      QString &user, const QString &password)
extern "C" Q_DECL_EXPORT
void ritual_ZN42QQuickWebEngineAuthenticationDialogRequest12dialogAcceptERK7QStringS2_(
    QQuickWebEngineAuthenticationDialogRequest *self,
    const QString *user,
    const QString *password) {
  self->dialogAccept(*user, *password);
}

//  void QQuickWebEngineAuthenticationDialogRequest::dialogReject()
extern "C" Q_DECL_EXPORT
void ritual_ZN42QQuickWebEngineAuthenticationDialogRequest12dialogRejectEv(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  self->dialogReject();
}

//  QQuickWebEngineAuthenticationDialogRequest::QQuickWebEngineAuthentication
//      DialogRequest(QSharedPointer<QtWebEngineCore::AuthenticationDialogCon
//      troller> controller, QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickWebEngineAuthenticationDialogRequest *ritual_ZN42QQuickWebEngineAuthenticationDialogRequestC1E14QSharedPointerIN15QtWebEngineCore30AuthenticationDialogControllerEEP7QObject(
    const QSharedPointer<QtWebEngineCore::AuthenticationDialogController> *controller,
    QObject *parent) {
  return new CuteQQuickWebEngineAuthenticationDialogRequest(
      *controller,
      parent);
}

//  a Python function taken by a
//      CuteQQuickWebEngineAuthenticationDialogRequest, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWebEngineAuthenticationDialogRequest(
    QQuickWebEngineAuthenticationDialogRequest *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWebEngineAuthenticationDialogRequest *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickWebEngineAuthenticationDialogRequest,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickWebEngineAuthenticationDialogRequest() {
  return &QQuickWebEngineAuthenticationDialogRequest::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QUrl
//      QQuickWebEngineAuthenticationDialogRequest::m_url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_42QQuickWebEngineAuthenticationDialogRequest5m_url(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  return &self->m_url;
}

//  writes the data member QUrl
//      QQuickWebEngineAuthenticationDialogRequest::m_url
extern "C" Q_DECL_EXPORT
void ritual_set_42QQuickWebEngineAuthenticationDialogRequest5m_url(
    QQuickWebEngineAuthenticationDialogRequest *self,
    const QUrl *value) {
  self->m_url = *value;
}

//  reads the data member QString
//      QQuickWebEngineAuthenticationDialogRequest::m_realm
extern "C" Q_DECL_EXPORT
QString *ritual_get_42QQuickWebEngineAuthenticationDialogRequest7m_realm(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  return new QString(self->m_realm);
}

//  writes the data member QString
//      QQuickWebEngineAuthenticationDialogRequest::m_realm
extern "C" Q_DECL_EXPORT
void ritual_set_42QQuickWebEngineAuthenticationDialogRequest7m_realm(
    QQuickWebEngineAuthenticationDialogRequest *self,
    const QString *value) {
  self->m_realm = *value;
}

//  reads the data member AuthenticationType
//      QQuickWebEngineAuthenticationDialogRequest::m_type
extern "C" Q_DECL_EXPORT
QQuickWebEngineAuthenticationDialogRequest::AuthenticationType ritual_get_42QQuickWebEngineAuthenticationDialogRequest6m_type(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  return self->m_type;
}

//  writes the data member AuthenticationType
//      QQuickWebEngineAuthenticationDialogRequest::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_42QQuickWebEngineAuthenticationDialogRequest6m_type(
    QQuickWebEngineAuthenticationDialogRequest *self,
    QQuickWebEngineAuthenticationDialogRequest::AuthenticationType value) {
  self->m_type = value;
}

//  reads the data member QString
//      QQuickWebEngineAuthenticationDialogRequest::m_host
extern "C" Q_DECL_EXPORT
QString *ritual_get_42QQuickWebEngineAuthenticationDialogRequest6m_host(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  return new QString(self->m_host);
}

//  writes the data member QString
//      QQuickWebEngineAuthenticationDialogRequest::m_host
extern "C" Q_DECL_EXPORT
void ritual_set_42QQuickWebEngineAuthenticationDialogRequest6m_host(
    QQuickWebEngineAuthenticationDialogRequest *self,
    const QString *value) {
  self->m_host = *value;
}

//  reads the data member bool
//      QQuickWebEngineAuthenticationDialogRequest::m_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_42QQuickWebEngineAuthenticationDialogRequest10m_accepted(
    QQuickWebEngineAuthenticationDialogRequest *self) {
  return self->m_accepted;
}

//  writes the data member bool
//      QQuickWebEngineAuthenticationDialogRequest::m_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_42QQuickWebEngineAuthenticationDialogRequest10m_accepted(
    QQuickWebEngineAuthenticationDialogRequest *self,
    bool value) {
  self->m_accepted = value;
}
