//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/qoauth1.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_o_auth1_pair_first, ritual_cute_o_auth1_pair_second and
//  ritual_cute_o_auth1_pair_make, written by hand on 2026-12-06 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-13 (the ledger's P62): the Cute++ class
//  CuteQOAuth1, its take ritual, the constructors making an object of it
//  and the rituals running Qt's own 'head', 'get', 'post', 'put' and
//  'deleteResource', as RitualGenerator writes them now; the three rituals
//  written by hand on 2026-12-06 stay. Kept as it is when the generator
//  runs again.
#include <QtNetworkAuth/qoauthglobal.h>
#if !defined(QT_NO_HTTP)
#include <QtNetworkAuth/qoauth1.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <utility>
#include <QtCore/QString>

//  A QOAuth1 that Python can take functions over in. Every QOAuth1
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth1Call0)(const void *, QNetworkRequest *, const QByteArray *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth1Call1)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth1Call2)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth1Call3)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth1Call4)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth1Call5)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth1Call6)(const void *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth1Call7)(const void *, const QUrl *, const QMultiMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOAuth1Call8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOAuth1Call9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth1Call10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth1Call11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth1Call12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth1Call13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth1Call14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOAuth1 : public QOAuth1 {
public:
  using QOAuth1::QOAuth1;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14prepareRequestEP15QNetworkRequestRK10QByteArrayS4_")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth4headERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth3getERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth4postERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth3putERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14deleteResourceERK4QUrlRK4QMapI7QString8QVariantE")) {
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
  //  void QOAuth1::prepareRequest(QNetworkRequest *request, const
  //      QByteArray &verb, const QByteArray &body)
  void prepareRequest(
      QNetworkRequest *request,
      const QByteArray &verb,
      const QByteArray &body) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOAuth1Call0 cuteCall = reinterpret_cast<CuteQOAuth1Call0>(taken[0]);
      cuteCall(this, request, &verb, &body, &cuteHandled);
      if (cuteHandled) return;
    }
    QOAuth1::prepareRequest(request, verb, body);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QOAuth1::head(const QUrl &url, const QVariantMap
  //      &parameters)
  QNetworkReply *head(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQOAuth1Call1 cuteCall = reinterpret_cast<CuteQOAuth1Call1>(taken[1]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QOAuth1::head(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QOAuth1::get(const QUrl &url, const QVariantMap
  //      &parameters)
  QNetworkReply *get(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQOAuth1Call2 cuteCall = reinterpret_cast<CuteQOAuth1Call2>(taken[2]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QOAuth1::get(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QOAuth1::post(const QUrl &url, const QVariantMap
  //      &parameters)
  QNetworkReply *post(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQOAuth1Call3 cuteCall = reinterpret_cast<CuteQOAuth1Call3>(taken[3]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QOAuth1::post(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QOAuth1::put(const QUrl &url, const QVariantMap
  //      &parameters)
  QNetworkReply *put(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQOAuth1Call4 cuteCall = reinterpret_cast<CuteQOAuth1Call4>(taken[4]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QOAuth1::put(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QOAuth1::deleteResource(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *deleteResource(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQOAuth1Call5 cuteCall = reinterpret_cast<CuteQOAuth1Call5>(taken[5]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QOAuth1::deleteResource(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QOAuth1::grant()
  void grant() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQOAuth1Call6 cuteCall = reinterpret_cast<CuteQOAuth1Call6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QOAuth1::grant();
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
      CuteQOAuth1Call7 cuteCall = reinterpret_cast<CuteQOAuth1Call7>(taken[7]);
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
      CuteQOAuth1Call8 cuteCall = reinterpret_cast<CuteQOAuth1Call8>(taken[8]);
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
      CuteQOAuth1Call9 cuteCall = reinterpret_cast<CuteQOAuth1Call9>(taken[9]);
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
      CuteQOAuth1Call10 cuteCall = reinterpret_cast<CuteQOAuth1Call10>(taken[10]);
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
      CuteQOAuth1Call11 cuteCall = reinterpret_cast<CuteQOAuth1Call11>(taken[11]);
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
      CuteQOAuth1Call12 cuteCall = reinterpret_cast<CuteQOAuth1Call12>(taken[12]);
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
      CuteQOAuth1Call13 cuteCall = reinterpret_cast<CuteQOAuth1Call13>(taken[13]);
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
      CuteQOAuth1Call14 cuteCall = reinterpret_cast<CuteQOAuth1Call14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : QOAuth1::metaObject();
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
    return QOAuth1::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOAuth1::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QOAuth110metaObjectEv(const QOAuth1 *self) {
  return self->metaObject();
}

//  void *QOAuth1::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QOAuth111qt_metacastEPKc(QOAuth1 *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOAuth1::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QOAuth111qt_metacallEN11QMetaObject4CallEiPPv(
    QOAuth1 *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOAuth1::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QOAuth12trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QOAuth1::tr(s, c, n));
}

//  QOAuth1::QOAuth1(QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth1 *ritual_ZN7QOAuth1C1EP7QObject(QObject *parent) {
  return new CuteQOAuth1(parent);
}

//  QOAuth1::QOAuth1(QNetworkAccessManager *manager, QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth1 *ritual_ZN7QOAuth1C1EP21QNetworkAccessManagerP7QObject(
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQOAuth1(manager, parent);
}

//  QOAuth1::QOAuth1(const QString &clientIdentifier, const QString
//      &clientSharedSecret, QNetworkAccessManager *manager, QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth1 *ritual_ZN7QOAuth1C1ERK7QStringS2_P21QNetworkAccessManagerP7QObject(
    const QString *clientIdentifier,
    const QString *clientSharedSecret,
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQOAuth1(
      *clientIdentifier,
      *clientSharedSecret,
      manager,
      parent);
}

//  QString QOAuth1::clientSharedSecret() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QOAuth118clientSharedSecretEv(const QOAuth1 *self) {
  return new QString(self->clientSharedSecret());
}

//  void QOAuth1::setClientSharedSecret(const QString &clientSharedSecret)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth121setClientSharedSecretERK7QString(
    QOAuth1 *self,
    const QString *clientSharedSecret) {
  self->setClientSharedSecret(*clientSharedSecret);
}

//  std::pair<QString, QString> QOAuth1::clientCredentials() const
extern "C" Q_DECL_EXPORT
std::pair<QString, QString> *ritual_ZNK7QOAuth117clientCredentialsEv(
    const QOAuth1 *self) {
  return new std::pair<QString, QString>(self->clientCredentials());
}

//  void QOAuth1::setClientCredentials(const std::pair<QString, QString>
//      &clientCredentials)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth120setClientCredentialsERKSt4pairI7QStringS1_E(
    QOAuth1 *self,
    const std::pair<QString, QString> *clientCredentials) {
  self->setClientCredentials(*clientCredentials);
}

//  void QOAuth1::setClientCredentials(const QString &clientIdentifier, const
//      QString &clientSharedSecret)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth120setClientCredentialsERK7QStringS2_(
    QOAuth1 *self,
    const QString *clientIdentifier,
    const QString *clientSharedSecret) {
  self->setClientCredentials(*clientIdentifier, *clientSharedSecret);
}

//  QString QOAuth1::tokenSecret() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QOAuth111tokenSecretEv(const QOAuth1 *self) {
  return new QString(self->tokenSecret());
}

//  void QOAuth1::setTokenSecret(const QString &tokenSecret)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth114setTokenSecretERK7QString(
    QOAuth1 *self,
    const QString *tokenSecret) {
  self->setTokenSecret(*tokenSecret);
}

//  std::pair<QString, QString> QOAuth1::tokenCredentials() const
extern "C" Q_DECL_EXPORT
std::pair<QString, QString> *ritual_ZNK7QOAuth116tokenCredentialsEv(
    const QOAuth1 *self) {
  return new std::pair<QString, QString>(self->tokenCredentials());
}

//  void QOAuth1::setTokenCredentials(const std::pair<QString, QString>
//      &tokenCredentials)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth119setTokenCredentialsERKSt4pairI7QStringS1_E(
    QOAuth1 *self,
    const std::pair<QString, QString> *tokenCredentials) {
  self->setTokenCredentials(*tokenCredentials);
}

//  void QOAuth1::setTokenCredentials(const QString &token, const QString
//      &tokenSecret)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth119setTokenCredentialsERK7QStringS2_(
    QOAuth1 *self,
    const QString *token,
    const QString *tokenSecret) {
  self->setTokenCredentials(*token, *tokenSecret);
}

//  QUrl QOAuth1::temporaryCredentialsUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK7QOAuth123temporaryCredentialsUrlEv(const QOAuth1 *self) {
  return new QUrl(self->temporaryCredentialsUrl());
}

//  void QOAuth1::setTemporaryCredentialsUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth126setTemporaryCredentialsUrlERK4QUrl(
    QOAuth1 *self,
    const QUrl *url) {
  self->setTemporaryCredentialsUrl(*url);
}

//  QUrl QOAuth1::tokenCredentialsUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK7QOAuth119tokenCredentialsUrlEv(const QOAuth1 *self) {
  return new QUrl(self->tokenCredentialsUrl());
}

//  void QOAuth1::setTokenCredentialsUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth122setTokenCredentialsUrlERK4QUrl(
    QOAuth1 *self,
    const QUrl *url) {
  self->setTokenCredentialsUrl(*url);
}

//  SignatureMethod QOAuth1::signatureMethod() const
extern "C" Q_DECL_EXPORT
QOAuth1::SignatureMethod ritual_ZNK7QOAuth115signatureMethodEv(
    const QOAuth1 *self) {
  return self->signatureMethod();
}

//  void QOAuth1::setSignatureMethod(SignatureMethod value)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth118setSignatureMethodENS_15SignatureMethodE(
    QOAuth1 *self,
    QOAuth1::SignatureMethod value) {
  self->setSignatureMethod(value);
}

//  void QOAuth1::prepareRequest(QNetworkRequest *request, const QByteArray
//      &verb, const QByteArray &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth114prepareRequestEP15QNetworkRequestRK10QByteArrayS4_(
    QOAuth1 *self,
    QNetworkRequest *request,
    const QByteArray *verb,
    const QByteArray *body) {
  self->prepareRequest(request, *verb, *body);
}

//  QNetworkReply *QOAuth1::head(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN7QOAuth14headERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->head(*url, *parameters);
}

//  QNetworkReply *QOAuth1::get(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN7QOAuth13getERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->get(*url, *parameters);
}

//  QNetworkReply *QOAuth1::post(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN7QOAuth14postERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->post(*url, *parameters);
}

//  QNetworkReply *QOAuth1::put(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN7QOAuth13putERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->put(*url, *parameters);
}

//  QNetworkReply *QOAuth1::deleteResource(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN7QOAuth114deleteResourceERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->deleteResource(*url, *parameters);
}

//  void QOAuth1::grant()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth15grantEv(QOAuth1 *self) {
  self->grant();
}

//  void QOAuth1::continueGrantWithVerifier(const QString &verifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth125continueGrantWithVerifierERK7QString(
    QOAuth1 *self,
    const QString *verifier) {
  self->continueGrantWithVerifier(*verifier);
}

//  void QOAuth1::signatureMethodChanged(QOAuth1::SignatureMethod method)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth122signatureMethodChangedENS_15SignatureMethodE(
    QOAuth1 *self,
    QOAuth1::SignatureMethod method) {
  self->signatureMethodChanged(method);
}

//  void QOAuth1::clientSharedSecretChanged(const QString &credential)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth125clientSharedSecretChangedERK7QString(
    QOAuth1 *self,
    const QString *credential) {
  self->clientSharedSecretChanged(*credential);
}

//  void QOAuth1::tokenSecretChanged(const QString &token)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth118tokenSecretChangedERK7QString(
    QOAuth1 *self,
    const QString *token) {
  self->tokenSecretChanged(*token);
}

//  void QOAuth1::temporaryCredentialsUrlChanged(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth130temporaryCredentialsUrlChangedERK4QUrl(
    QOAuth1 *self,
    const QUrl *url) {
  self->temporaryCredentialsUrlChanged(*url);
}

//  void QOAuth1::tokenCredentialsUrlChanged(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth126tokenCredentialsUrlChangedERK4QUrl(
    QOAuth1 *self,
    const QUrl *url) {
  self->tokenCredentialsUrlChanged(*url);
}

//  QNetworkReply
//      *QOAuth1::requestTemporaryCredentials(QNetworkAccessManager::Operatio
//      n operation, const QUrl &url, const QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN7QOAuth127requestTemporaryCredentialsEN21QNetworkAccessManager9OperationERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    QNetworkAccessManager::Operation operation,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->requestTemporaryCredentials(operation, *url, *parameters);
}

//  QNetworkReply
//      *QOAuth1::requestTokenCredentials(QNetworkAccessManager::Operation
//      operation, const QUrl &url, const std::pair<QString, QString>
//      &temporaryToken, const QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN7QOAuth123requestTokenCredentialsEN21QNetworkAccessManager9OperationERK4QUrlRKSt4pairI7QStringS6_ERK4QMapIS6_8QVariantE(
    QOAuth1 *self,
    QNetworkAccessManager::Operation operation,
    const QUrl *url,
    const std::pair<QString, QString> *temporaryToken,
    const QMap<QString, QVariant> *parameters) {
  return self->requestTokenCredentials(
      operation,
      *url,
      *temporaryToken,
      *parameters);
}

//  void QOAuth1::setup(QNetworkRequest *request, const QVariantMap
//      &signingParameters, QNetworkAccessManager::Operation operation)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth15setupEP15QNetworkRequestRK4QMapI7QString8QVariantEN21QNetworkAccessManager9OperationE(
    QOAuth1 *self,
    QNetworkRequest *request,
    const QMap<QString, QVariant> *signingParameters,
    QNetworkAccessManager::Operation operation) {
  self->setup(request, *signingParameters, operation);
}

//  void QOAuth1::setup(QNetworkRequest *request, const QVariantMap
//      &signingParameters, const QByteArray &operationVerb)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QOAuth15setupEP15QNetworkRequestRK4QMapI7QString8QVariantERK10QByteArray(
    QOAuth1 *self,
    QNetworkRequest *request,
    const QMap<QString, QVariant> *signingParameters,
    const QByteArray *operationVerb) {
  self->setup(request, *signingParameters, *operationVerb);
}

//  QByteArray QOAuth1::nonce()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN7QOAuth15nonceEv() {
  return new QByteArray(QOAuth1::nonce());
}

//  QByteArray QOAuth1::generateAuthorizationHeader(const QVariantMap
//      &oauthParams)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN7QOAuth127generateAuthorizationHeaderERK4QMapI7QString8QVariantE(
    const QMap<QString, QVariant> *oauthParams) {
  return new QByteArray(QOAuth1::generateAuthorizationHeader(*oauthParams));
}

//  a Python function taken by a CuteQOAuth1, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOAuth1(QOAuth1 *self, const char *key, void *call) {
  return static_cast<CuteQOAuth1 *>(self)->take(key, call);
}

//  the method list moc wrote for QOAuth1, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOAuth1() {
  return &QOAuth1::staticMetaObject;
}

//  void QOAuth1::prepareRequest(QNetworkRequest *request, const QByteArray
//      &verb, const QByteArray &body)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QOAuth114prepareRequestEP15QNetworkRequestRK10QByteArrayS4_(
    QOAuth1 *self,
    QNetworkRequest *request,
    const QByteArray *verb,
    const QByteArray *body) {
  self->QOAuth1::prepareRequest(request, *verb, *body);
}

//  QNetworkReply *QOAuth1::head(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN7QOAuth14headERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QOAuth1::head(*url, *parameters);
}

//  QNetworkReply *QOAuth1::get(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN7QOAuth13getERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QOAuth1::get(*url, *parameters);
}

//  QNetworkReply *QOAuth1::post(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN7QOAuth14postERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QOAuth1::post(*url, *parameters);
}

//  QNetworkReply *QOAuth1::put(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN7QOAuth13putERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QOAuth1::put(*url, *parameters);
}

//  QNetworkReply *QOAuth1::deleteResource(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN7QOAuth114deleteResourceERK4QUrlRK4QMapI7QString8QVariantE(
    QOAuth1 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QOAuth1::deleteResource(*url, *parameters);
}

//  void QOAuth1::grant()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QOAuth15grantEv(QOAuth1 *self) {
  self->QOAuth1::grant();
}

//  a std::pair<QString, QString> a ritual of QOAuth1 gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOAuth1__std_pair_QString_QString(
    std::pair<QString, QString> *self) {
  delete self;
}

//  Written by hand on 2026-12-06, for QOAuth1.clientCredentials and
//  QOAuth1.tokenCredentials: the first text of a std::pair<QString,
//  QString> a ritual of QOAuth1 gave, as a std::pair has no cute class.
//  Python reads both texts and removes the pair by
//  ritual_drop_QOAuth1__std_pair_QString_QString.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_o_auth1_pair_first(
    const std::pair<QString, QString> *pair) {
  return new QString(pair->first);
}

//  Written by hand on 2026-12-06, for QOAuth1.clientCredentials and
//  QOAuth1.tokenCredentials: the second text of such a pair.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_o_auth1_pair_second(
    const std::pair<QString, QString> *pair) {
  return new QString(pair->second);
}

//  Written by hand on 2026-12-06, for QOAuth1.requestTokenCredentials: a
//  new std::pair<QString, QString> of the two texts of the tuple Python
//  was given, for the ritual of Qt's function, which takes the pair by
//  its address. Python removes it after the call, by
//  ritual_drop_QOAuth1__std_pair_QString_QString.
extern "C" Q_DECL_EXPORT
std::pair<QString, QString> *ritual_cute_o_auth1_pair_make(
    const QString *first,
    const QString *second) {
  return new std::pair<QString, QString>(*first, *second);
}

#endif  // !defined(QT_NO_HTTP)
