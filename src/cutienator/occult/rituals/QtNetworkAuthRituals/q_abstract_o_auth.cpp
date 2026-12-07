//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/qabstractoauth.h, Qt 6.12.0. Changes made here are lost,
//  save CuteModifyParametersFunction, ritual_cute_set_modify_parameters,
//  ritual_cute_modify_parameters_key and ritual_cute_modify_parameters_call,
//  written by hand on 2026-12-06 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtNetworkAuth/qoauthglobal.h>
#if !defined(QT_NO_HTTP)
#include <QtNetworkAuth/qabstractoauth.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtNetworkAuth/QAbstractOAuth>

//  Only a class built on QAbstractOAuth may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAbstractOAuth : QAbstractOAuth {
  using QAbstractOAuth::resourceOwnerAuthorization;
};

//  A QAbstractOAuth that Python can take functions over in. Every QAbstractOAuth
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuthCall0)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuthCall1)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuthCall2)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuthCall3)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuthCall4)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQAbstractOAuthCall5)(const void *, QNetworkRequest *, const QByteArray *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQAbstractOAuthCall6)(const void *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQAbstractOAuthCall7)(const void *, const QUrl *, const QMultiMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractOAuthCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractOAuthCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractOAuth : public QAbstractOAuth {
public:
  using QAbstractOAuth::QAbstractOAuth;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth4headERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth3getERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth4postERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth3putERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14deleteResourceERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14prepareRequestEP15QNetworkRequestRK10QByteArrayS4_")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth5grantEv")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth::head(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *head(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall0 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth::get(const QUrl &url, const QVariantMap
  //      &parameters)
  QNetworkReply *get(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall1 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth::post(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *post(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall2 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth::put(const QUrl &url, const QVariantMap
  //      &parameters)
  QNetworkReply *put(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall3 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth::deleteResource(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *deleteResource(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall4 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QAbstractOAuth::prepareRequest(QNetworkRequest *request, const
  //      QByteArray &verb, const QByteArray &body)
  void prepareRequest(
      QNetworkRequest *request,
      const QByteArray &verb,
      const QByteArray &body) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall5 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall5>(taken[5]);
      cuteCall(this, request, &verb, &body, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QAbstractOAuth::grant()
  void grant() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall6 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QAbstractOAuth::resourceOwnerAuthorization(const QUrl &url,
  //      const QMultiMap<QString, QVariant> &parameters)
  void resourceOwnerAuthorization(
      const QUrl &url,
      const QMultiMap<QString, QVariant> &parameters) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall7 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall7>(taken[7]);
      cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractOAuth::resourceOwnerAuthorization(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall8 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall9 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall10 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall11 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall12 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall13 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall13>(taken[13]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractOAuthCall14 cuteCall = reinterpret_cast<CuteQAbstractOAuthCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractOAuth::metaObject();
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
    return QAbstractOAuth::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractOAuth::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QAbstractOAuth10metaObjectEv(
    const QAbstractOAuth *self) {
  return self->metaObject();
}

//  void *QAbstractOAuth::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QAbstractOAuth11qt_metacastEPKc(
    QAbstractOAuth *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractOAuth::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QAbstractOAuth11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractOAuth *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractOAuth::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QAbstractOAuth2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractOAuth::tr(s, c, n));
}

//  QAbstractOAuth::~QAbstractOAuth()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuthD1Ev(QAbstractOAuth *self) {
  delete self;
}

//  QString QAbstractOAuth::clientIdentifier() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QAbstractOAuth16clientIdentifierEv(
    const QAbstractOAuth *self) {
  return new QString(self->clientIdentifier());
}

//  void QAbstractOAuth::setClientIdentifier(const QString &clientIdentifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth19setClientIdentifierERK7QString(
    QAbstractOAuth *self,
    const QString *clientIdentifier) {
  self->setClientIdentifier(*clientIdentifier);
}

//  QString QAbstractOAuth::token() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QAbstractOAuth5tokenEv(const QAbstractOAuth *self) {
  return new QString(self->token());
}

//  void QAbstractOAuth::setToken(const QString &token)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth8setTokenERK7QString(
    QAbstractOAuth *self,
    const QString *token) {
  self->setToken(*token);
}

//  QNetworkAccessManager *QAbstractOAuth::networkAccessManager() const
extern "C" Q_DECL_EXPORT
QNetworkAccessManager *ritual_ZNK14QAbstractOAuth20networkAccessManagerEv(
    const QAbstractOAuth *self) {
  return self->networkAccessManager();
}

//  void QAbstractOAuth::setNetworkAccessManager(QNetworkAccessManager
//      *networkAccessManager)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth23setNetworkAccessManagerEP21QNetworkAccessManager(
    QAbstractOAuth *self,
    QNetworkAccessManager *networkAccessManager) {
  self->setNetworkAccessManager(networkAccessManager);
}

//  Status QAbstractOAuth::status() const
extern "C" Q_DECL_EXPORT
QAbstractOAuth::Status ritual_ZNK14QAbstractOAuth6statusEv(
    const QAbstractOAuth *self) {
  return self->status();
}

//  QUrl QAbstractOAuth::authorizationUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK14QAbstractOAuth16authorizationUrlEv(
    const QAbstractOAuth *self) {
  return new QUrl(self->authorizationUrl());
}

//  void QAbstractOAuth::setAuthorizationUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth19setAuthorizationUrlERK4QUrl(
    QAbstractOAuth *self,
    const QUrl *url) {
  self->setAuthorizationUrl(*url);
}

//  QVariantMap QAbstractOAuth::extraTokens() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK14QAbstractOAuth11extraTokensEv(
    const QAbstractOAuth *self) {
  return new QMap<QString, QVariant>(self->extraTokens());
}

//  QAbstractOAuthReplyHandler *QAbstractOAuth::replyHandler() const
extern "C" Q_DECL_EXPORT
QAbstractOAuthReplyHandler *ritual_ZNK14QAbstractOAuth12replyHandlerEv(
    const QAbstractOAuth *self) {
  return self->replyHandler();
}

//  void QAbstractOAuth::setReplyHandler(QAbstractOAuthReplyHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth15setReplyHandlerEP26QAbstractOAuthReplyHandler(
    QAbstractOAuth *self,
    QAbstractOAuthReplyHandler *handler) {
  self->setReplyHandler(handler);
}

//  QNetworkReply *QAbstractOAuth::head(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN14QAbstractOAuth4headERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->head(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth::get(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN14QAbstractOAuth3getERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->get(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth::post(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN14QAbstractOAuth4postERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->post(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth::put(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN14QAbstractOAuth3putERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->put(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth::deleteResource(const QUrl &url, const
//      QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN14QAbstractOAuth14deleteResourceERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->deleteResource(*url, *parameters);
}

//  void QAbstractOAuth::prepareRequest(QNetworkRequest *request, const
//      QByteArray &verb, const QByteArray &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth14prepareRequestEP15QNetworkRequestRK10QByteArrayS4_(
    QAbstractOAuth *self,
    QNetworkRequest *request,
    const QByteArray *verb,
    const QByteArray *body) {
  self->prepareRequest(request, *verb, *body);
}

//  ModifyParametersFunction QAbstractOAuth::modifyParametersFunction() const
extern "C" Q_DECL_EXPORT
QAbstractOAuth::ModifyParametersFunction *ritual_ZNK14QAbstractOAuth24modifyParametersFunctionEv(
    const QAbstractOAuth *self) {
  return new QAbstractOAuth::ModifyParametersFunction(
      self->modifyParametersFunction());
}

//  void QAbstractOAuth::setModifyParametersFunction(const
//      ModifyParametersFunction &modifyParametersFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth27setModifyParametersFunctionERKSt8functionIFvNS_5StageEP9QMultiMapI7QString8QVariantEEE(
    QAbstractOAuth *self,
    const QAbstractOAuth::ModifyParametersFunction *modifyParametersFunction) {
  self->setModifyParametersFunction(*modifyParametersFunction);
}

//  ContentType QAbstractOAuth::contentType() const
extern "C" Q_DECL_EXPORT
QAbstractOAuth::ContentType ritual_ZNK14QAbstractOAuth11contentTypeEv(
    const QAbstractOAuth *self) {
  return self->contentType();
}

//  void QAbstractOAuth::setContentType(ContentType contentType)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth14setContentTypeENS_11ContentTypeE(
    QAbstractOAuth *self,
    QAbstractOAuth::ContentType contentType) {
  self->setContentType(contentType);
}

//  void QAbstractOAuth::grant()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth5grantEv(QAbstractOAuth *self) {
  self->grant();
}

//  void QAbstractOAuth::clientIdentifierChanged(const QString
//      &clientIdentifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth23clientIdentifierChangedERK7QString(
    QAbstractOAuth *self,
    const QString *clientIdentifier) {
  self->clientIdentifierChanged(*clientIdentifier);
}

//  void QAbstractOAuth::tokenChanged(const QString &token)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth12tokenChangedERK7QString(
    QAbstractOAuth *self,
    const QString *token) {
  self->tokenChanged(*token);
}

//  void QAbstractOAuth::statusChanged(Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth13statusChangedENS_6StatusE(
    QAbstractOAuth *self,
    QAbstractOAuth::Status status) {
  self->statusChanged(status);
}

//  void QAbstractOAuth::authorizationUrlChanged(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth23authorizationUrlChangedERK4QUrl(
    QAbstractOAuth *self,
    const QUrl *url) {
  self->authorizationUrlChanged(*url);
}

//  void QAbstractOAuth::extraTokensChanged(const QVariantMap &tokens)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth18extraTokensChangedERK4QMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QMap<QString, QVariant> *tokens) {
  self->extraTokensChanged(*tokens);
}

//  void QAbstractOAuth::contentTypeChanged(ContentType contentType)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth18contentTypeChangedENS_11ContentTypeE(
    QAbstractOAuth *self,
    QAbstractOAuth::ContentType contentType) {
  self->contentTypeChanged(contentType);
}

//  void QAbstractOAuth::requestFailed(const Error error)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth13requestFailedENS_5ErrorE(
    QAbstractOAuth *self,
    const QAbstractOAuth::Error *error) {
  self->requestFailed(*error);
}

//  void QAbstractOAuth::authorizeWithBrowser(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth20authorizeWithBrowserERK4QUrl(
    QAbstractOAuth *self,
    const QUrl *url) {
  self->authorizeWithBrowser(*url);
}

//  void QAbstractOAuth::granted()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth7grantedEv(QAbstractOAuth *self) {
  self->granted();
}

//  void QAbstractOAuth::finished(QNetworkReply *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth8finishedEP13QNetworkReply(
    QAbstractOAuth *self,
    QNetworkReply *reply) {
  self->finished(reply);
}

//  void QAbstractOAuth::replyDataReceived(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth17replyDataReceivedERK10QByteArray(
    QAbstractOAuth *self,
    const QByteArray *data) {
  self->replyDataReceived(*data);
}

//  void QAbstractOAuth::setStatus(Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth9setStatusENS_6StatusE(
    QAbstractOAuth *self,
    QAbstractOAuth::Status status) {
  self->setStatus(status);
}

//  QString QAbstractOAuth::callback() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QAbstractOAuth8callbackEv(const QAbstractOAuth *self) {
  return new QString(self->callback());
}

//  void QAbstractOAuth::resourceOwnerAuthorization(const QUrl &url, const
//      QMultiMap<QString, QVariant> &parameters)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QUrl *url,
    const QMultiMap<QString, QVariant> *parameters) {
  self->resourceOwnerAuthorization(*url, *parameters);
}

//  QByteArray QAbstractOAuth::generateRandomString(quint8 length)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN14QAbstractOAuth20generateRandomStringEh(
    quint8 length) {
  return new QByteArray(QAbstractOAuth::generateRandomString(length));
}

//  QAbstractOAuthPrivate *QAbstractOAuth::d_func()
extern "C" Q_DECL_EXPORT
QAbstractOAuthPrivate *ritual_ZN14QAbstractOAuth6d_funcEv(
    QAbstractOAuth *self) {
  return self->d_func();
}

//  const QAbstractOAuthPrivate *QAbstractOAuth::d_func() const
extern "C" Q_DECL_EXPORT
const QAbstractOAuthPrivate *ritual_ZNK14QAbstractOAuth6d_funcEv(
    const QAbstractOAuth *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQAbstractOAuth, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractOAuth(
    QAbstractOAuth *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractOAuth *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractOAuth, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractOAuth() {
  return &QAbstractOAuth::staticMetaObject;
}

//  a QAbstractOAuth::ModifyParametersFunction a ritual of QAbstractOAuth
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractOAuth__QAbstractOAuth_ModifyParametersFunction(
    QAbstractOAuth::ModifyParametersFunction *self) {
  delete self;
}

#endif  // !defined(QT_NO_HTTP)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_HTTP)

//  void QAbstractOAuth::resourceOwnerAuthorization(const QUrl &url, const
//      QMultiMap<QString, QVariant> &parameters)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE(
    QAbstractOAuth *self,
    const QUrl *url,
    const QMultiMap<QString, QVariant> *parameters) {
  static_cast<OwnQAbstractOAuth *>(self)->OwnQAbstractOAuth::resourceOwnerAuthorization(
      *url,
      *parameters);
}

#endif  // !defined(QT_NO_HTTP)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_HTTP)

//  QAbstractOAuth::QAbstractOAuth(QAbstractOAuthPrivate &a0, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QAbstractOAuth *ritual_ZN14QAbstractOAuthC1ER21QAbstractOAuthPrivateP7QObject(
    QAbstractOAuthPrivate *a0,
    QObject *parent) {
  return new CuteQAbstractOAuth(*a0, parent);
}

#endif  // !defined(QT_NO_HTTP)

//  Written by hand on 2026-12-06, for
//  QAbstractOAuth.setModifyParametersFunction and
//  QAbstractOAuth.modifyParametersFunction: Qt's ModifyParametersFunction
//  is a std::function, which has no cute class, so Python hands over a
//  function of Python as two functions of C and a key, and these rituals
//  make the std::function of them, tell it again by its key, and call one
//  that C++ made.

#if !defined(QT_NO_HTTP)

#include <memory>

namespace {

//  The ModifyParametersFunction Python sets: a functor of C++ around two
//  functions of C that Python hands over. Qt calls it with the stage and
//  its own map of the parameters, and it calls 'call' with the key, the
//  number of the stage and the address of the map. The shared pointer
//  counts the copies, as std::function copies its functor: 'drop' is
//  called with the key when the last copy goes, which is when another
//  function is set or Qt removes the QAbstractOAuth.
struct CuteModifyParametersFunction {
  void (*call)(void *, int, QMultiMap<QString, QVariant> *);
  std::shared_ptr<void> held;

  void operator()(QAbstractOAuth::Stage stage,
                  QMultiMap<QString, QVariant> *parameters) const {
    call(held.get(), static_cast<int>(stage), parameters);
  }
};

}  // namespace

//  void QAbstractOAuth::setModifyParametersFunction(const
//      ModifyParametersFunction &modifyParametersFunction), written by hand
//  on 2026-12-06, for QAbstractOAuth.setModifyParametersFunction: Qt's
//  function with a CuteModifyParametersFunction around 'call', 'drop' and
//  'key'; with no 'call', with an empty ModifyParametersFunction, which
//  is Qt's own for no function, as C++ passes 'nullptr'. 'drop' is called
//  with 'key' should the shared pointer fail to be made.
extern "C" Q_DECL_EXPORT
void ritual_cute_set_modify_parameters(
    QAbstractOAuth *self,
    void (*call)(void *, int, QMultiMap<QString, QVariant> *),
    void (*drop)(void *),
    void *key) {
  if (!call) {
    self->setModifyParametersFunction(
        QAbstractOAuth::ModifyParametersFunction());
    return;
  }
  self->setModifyParametersFunction(
      CuteModifyParametersFunction{call, std::shared_ptr<void>(key, drop)});
}

//  Written by hand on 2026-12-06, for
//  QAbstractOAuth.modifyParametersFunction: what a ModifyParametersFunction
//  a ritual gave holds, by a number: 0 for none, the key Python handed
//  over for a CuteModifyParametersFunction, and -1 for a function C++
//  made, which Python calls by ritual_cute_modify_parameters_call. Python
//  makes its keys counting up from 1.
extern "C" Q_DECL_EXPORT
long long ritual_cute_modify_parameters_key(
    const QAbstractOAuth::ModifyParametersFunction *function) {
  if (!*function)
    return 0;
  const CuteModifyParametersFunction *ours =
      function->target<CuteModifyParametersFunction>();
  if (!ours)
    return -1;
  return static_cast<long long>(
      reinterpret_cast<quintptr>(ours->held.get()));
}

//  Written by hand on 2026-12-06, for
//  QAbstractOAuth.modifyParametersFunction: calls a ModifyParametersFunction
//  a ritual gave, with the stage by its number and the map of the
//  parameters, which the function may change, as Qt calls it. An empty
//  one is not called, where C++ would throw std::bad_function_call, which
//  cannot travel up through a function of C.
extern "C" Q_DECL_EXPORT
void ritual_cute_modify_parameters_call(
    const QAbstractOAuth::ModifyParametersFunction *function,
    int stage,
    QMultiMap<QString, QVariant> *parameters) {
  if (*function)
    (*function)(static_cast<QAbstractOAuth::Stage>(stage), parameters);
}

#endif  // !defined(QT_NO_HTTP)
