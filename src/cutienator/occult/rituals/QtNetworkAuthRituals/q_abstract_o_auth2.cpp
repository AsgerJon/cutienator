//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/qabstractoauth2.h, Qt 6.12.0. Changes made here are lost,
//  save ritual_cute_o_auth2_set_network_request_modifier, written by hand on
//  2026-12-08 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtNetworkAuth/qoauthglobal.h>
#if !defined(QT_NO_HTTP)
#include <QtNetworkAuth/qabstractoauth2.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatetime.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QSet>
#include <QtCore/QByteArray>

//  A QAbstractOAuth2 that Python can take functions over in. Every QAbstractOAuth2
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_HTTP)
typedef const QUrl * (*CuteQAbstractOAuth2Call0)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call1)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call2)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call3)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call4)(const void *, const QUrl *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call5)(const void *, const QUrl *, QHttpMultiPart *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call6)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call7)(const void *, const QUrl *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call8)(const void *, const QUrl *, QHttpMultiPart *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQAbstractOAuth2Call9)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQAbstractOAuth2Call10)(const void *, QNetworkRequest *, const QByteArray *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQAbstractOAuth2Call11)(const void *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQAbstractOAuth2Call12)(const void *, const QUrl *, const QMultiMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractOAuth2Call13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractOAuth2Call14)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuth2Call15)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuth2Call16)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuth2Call17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuth2Call18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuth2Call19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractOAuth2 : public QAbstractOAuth2 {
public:
  using QAbstractOAuth2::QAbstractOAuth2;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth222createAuthenticatedUrlERK4QUrlRK4QMapI7QString8QVariantE")) {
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
    if (!std::strcmp(key, "_ZN15QAbstractOAuth24postERK4QUrlRK10QByteArray")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth24postERK4QUrlP14QHttpMultiPart")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth3putERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth23putERK4QUrlRK10QByteArray")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth23putERK4QUrlP14QHttpMultiPart")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14deleteResourceERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14prepareRequestEP15QNetworkRequestRK10QByteArrayS4_")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth5grantEv")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_HTTP)
  //  QUrl QAbstractOAuth2::createAuthenticatedUrl(const QUrl &url, const
  //      QVariantMap &parameters)
  QUrl createAuthenticatedUrl(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call0 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call0>(taken[0]);
      const QUrl * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractOAuth2::createAuthenticatedUrl(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::head(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *head(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call1 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call1>(taken[1]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::head(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::get(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *get(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call2 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call2>(taken[2]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::get(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *post(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call3 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call3>(taken[3]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::post(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const
  //      QByteArray &data)
  QNetworkReply *post(const QUrl &url, const QByteArray &data) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call4 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call4>(taken[4]);
      void * cuteGiven = cuteCall(this, &url, &data, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::post(url, data);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, QHttpMultiPart
  //      *multiPart)
  QNetworkReply *post(const QUrl &url, QHttpMultiPart *multiPart) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call5 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call5>(taken[5]);
      void * cuteGiven = cuteCall(this, &url, multiPart, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::post(url, multiPart);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *put(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call6 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call6>(taken[6]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::put(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const QByteArray
  //      &data)
  QNetworkReply *put(const QUrl &url, const QByteArray &data) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call7 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call7>(taken[7]);
      void * cuteGiven = cuteCall(this, &url, &data, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::put(url, data);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, QHttpMultiPart
  //      *multiPart)
  QNetworkReply *put(const QUrl &url, QHttpMultiPart *multiPart) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call8 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call8>(taken[8]);
      void * cuteGiven = cuteCall(this, &url, multiPart, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::put(url, multiPart);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QNetworkReply *QAbstractOAuth2::deleteResource(const QUrl &url, const
  //      QVariantMap &parameters)
  QNetworkReply *deleteResource(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call9 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call9>(taken[9]);
      void * cuteGiven = cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QAbstractOAuth2::deleteResource(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QAbstractOAuth2::prepareRequest(QNetworkRequest *request, const
  //      QByteArray &verb, const QByteArray &body)
  void prepareRequest(
      QNetworkRequest *request,
      const QByteArray &verb,
      const QByteArray &body) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call10 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call10>(taken[10]);
      cuteCall(this, request, &verb, &body, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractOAuth2::prepareRequest(request, verb, body);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QAbstractOAuth::grant()
  void grant() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call11 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call12 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call12>(taken[12]);
      cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractOAuth::resourceOwnerAuthorization(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call13 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call13>(taken[13]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call14 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call14>(taken[14]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call15 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call16 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call17 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call18 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call18>(taken[18]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAbstractOAuth2Call19 cuteCall = reinterpret_cast<CuteQAbstractOAuth2Call19>(taken[19]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractOAuth2::metaObject();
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
    return QAbstractOAuth2::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractOAuth2::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QAbstractOAuth210metaObjectEv(
    const QAbstractOAuth2 *self) {
  return self->metaObject();
}

//  void *QAbstractOAuth2::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QAbstractOAuth211qt_metacastEPKc(
    QAbstractOAuth2 *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractOAuth2::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QAbstractOAuth211qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractOAuth2 *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractOAuth2::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QAbstractOAuth22trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractOAuth2::tr(s, c, n));
}

//  QAbstractOAuth2::QAbstractOAuth2(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractOAuth2 *ritual_ZN15QAbstractOAuth2C1EP7QObject(QObject *parent) {
  return new CuteQAbstractOAuth2(parent);
}

//  QAbstractOAuth2::QAbstractOAuth2(QNetworkAccessManager *manager, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QAbstractOAuth2 *ritual_ZN15QAbstractOAuth2C1EP21QNetworkAccessManagerP7QObject(
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQAbstractOAuth2(manager, parent);
}

//  QAbstractOAuth2::~QAbstractOAuth2()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth2D1Ev(QAbstractOAuth2 *self) {
  delete self;
}

//  QUrl QAbstractOAuth2::createAuthenticatedUrl(const QUrl &url, const
//      QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZN15QAbstractOAuth222createAuthenticatedUrlERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return new QUrl(self->createAuthenticatedUrl(*url, *parameters));
}

//  QNetworkReply *QAbstractOAuth2::head(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth24headERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->head(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::get(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth23getERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->get(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth24postERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->post(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth24postERK4QUrlRK10QByteArray(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QByteArray *data) {
  return self->post(*url, *data);
}

//  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, QHttpMultiPart
//      *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth24postERK4QUrlP14QHttpMultiPart(
    QAbstractOAuth2 *self,
    const QUrl *url,
    QHttpMultiPart *multiPart) {
  return self->post(*url, multiPart);
}

//  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth23putERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->put(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth23putERK4QUrlRK10QByteArray(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QByteArray *data) {
  return self->put(*url, *data);
}

//  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, QHttpMultiPart
//      *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth23putERK4QUrlP14QHttpMultiPart(
    QAbstractOAuth2 *self,
    const QUrl *url,
    QHttpMultiPart *multiPart) {
  return self->put(*url, multiPart);
}

//  QNetworkReply *QAbstractOAuth2::deleteResource(const QUrl &url, const
//      QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN15QAbstractOAuth214deleteResourceERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->deleteResource(*url, *parameters);
}

#if !defined(QOAUTH2_NO_LEGACY_SCOPE)
//  QString QAbstractOAuth2::scope() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth25scopeEv(const QAbstractOAuth2 *self) {
  return new QString(self->scope());
}
#endif  // !defined(QOAUTH2_NO_LEGACY_SCOPE)

#if !defined(QOAUTH2_NO_LEGACY_SCOPE)
//  void QAbstractOAuth2::setScope(const QString &scope)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth28setScopeERK7QString(
    QAbstractOAuth2 *self,
    const QString *scope) {
  self->setScope(*scope);
}
#endif  // !defined(QOAUTH2_NO_LEGACY_SCOPE)

//  QSet<QByteArray> QAbstractOAuth2::grantedScopeTokens() const
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_ZNK15QAbstractOAuth218grantedScopeTokensEv(
    const QAbstractOAuth2 *self) {
  return new QSet<QByteArray>(self->grantedScopeTokens());
}

//  QSet<QByteArray> QAbstractOAuth2::requestedScopeTokens() const
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_ZNK15QAbstractOAuth220requestedScopeTokensEv(
    const QAbstractOAuth2 *self) {
  return new QSet<QByteArray>(self->requestedScopeTokens());
}

//  void QAbstractOAuth2::setRequestedScopeTokens(const QSet<QByteArray>
//      &tokens)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth223setRequestedScopeTokensERK4QSetI10QByteArrayE(
    QAbstractOAuth2 *self,
    const QSet<QByteArray> *tokens) {
  self->setRequestedScopeTokens(*tokens);
}

//  QString QAbstractOAuth2::userAgent() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth29userAgentEv(
    const QAbstractOAuth2 *self) {
  return new QString(self->userAgent());
}

//  void QAbstractOAuth2::setUserAgent(const QString &userAgent)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth212setUserAgentERK7QString(
    QAbstractOAuth2 *self,
    const QString *userAgent) {
  self->setUserAgent(*userAgent);
}

//  QString QAbstractOAuth2::responseType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth212responseTypeEv(
    const QAbstractOAuth2 *self) {
  return new QString(self->responseType());
}

//  QString QAbstractOAuth2::clientIdentifierSharedKey() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth225clientIdentifierSharedKeyEv(
    const QAbstractOAuth2 *self) {
  return new QString(self->clientIdentifierSharedKey());
}

//  void QAbstractOAuth2::setClientIdentifierSharedKey(const QString
//      &clientIdentifierSharedKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth228setClientIdentifierSharedKeyERK7QString(
    QAbstractOAuth2 *self,
    const QString *clientIdentifierSharedKey) {
  self->setClientIdentifierSharedKey(*clientIdentifierSharedKey);
}

//  QString QAbstractOAuth2::state() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth25stateEv(const QAbstractOAuth2 *self) {
  return new QString(self->state());
}

//  void QAbstractOAuth2::setState(const QString &state)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth28setStateERK7QString(
    QAbstractOAuth2 *self,
    const QString *state) {
  self->setState(*state);
}

//  QDateTime QAbstractOAuth2::expirationAt() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK15QAbstractOAuth212expirationAtEv(
    const QAbstractOAuth2 *self) {
  return new QDateTime(self->expirationAt());
}

//  QString QAbstractOAuth2::refreshToken() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth212refreshTokenEv(
    const QAbstractOAuth2 *self) {
  return new QString(self->refreshToken());
}

//  void QAbstractOAuth2::setRefreshToken(const QString &refreshToken)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth215setRefreshTokenERK7QString(
    QAbstractOAuth2 *self,
    const QString *refreshToken) {
  self->setRefreshToken(*refreshToken);
}

//  std::chrono::seconds QAbstractOAuth2::refreshLeadTime() const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK15QAbstractOAuth215refreshLeadTimeEv(
    const QAbstractOAuth2 *self) {
  return static_cast<long long>(self->refreshLeadTime().count());
}

//  void QAbstractOAuth2::setRefreshLeadTime(std::chrono::seconds leadTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth218setRefreshLeadTimeENSt6chrono8durationIlSt5ratioILl1ELl1EEEE(
    QAbstractOAuth2 *self,
    long long leadTime) {
  self->setRefreshLeadTime(std::chrono::seconds(leadTime));
}

//  bool QAbstractOAuth2::autoRefresh() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractOAuth211autoRefreshEv(
    const QAbstractOAuth2 *self) {
  return self->autoRefresh();
}

//  void QAbstractOAuth2::setAutoRefresh(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth214setAutoRefreshEb(
    QAbstractOAuth2 *self,
    bool enable) {
  self->setAutoRefresh(enable);
}

//  NonceMode QAbstractOAuth2::nonceMode() const
extern "C" Q_DECL_EXPORT
QAbstractOAuth2::NonceMode ritual_ZNK15QAbstractOAuth29nonceModeEv(
    const QAbstractOAuth2 *self) {
  return self->nonceMode();
}

//  void QAbstractOAuth2::setNonceMode(NonceMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth212setNonceModeENS_9NonceModeE(
    QAbstractOAuth2 *self,
    QAbstractOAuth2::NonceMode mode) {
  self->setNonceMode(mode);
}

//  QString QAbstractOAuth2::nonce() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth25nonceEv(const QAbstractOAuth2 *self) {
  return new QString(self->nonce());
}

//  void QAbstractOAuth2::setNonce(const QString &nonce)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth28setNonceERK7QString(
    QAbstractOAuth2 *self,
    const QString *nonce) {
  self->setNonce(*nonce);
}

//  QString QAbstractOAuth2::idToken() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractOAuth27idTokenEv(const QAbstractOAuth2 *self) {
  return new QString(self->idToken());
}

//  QUrl QAbstractOAuth2::tokenUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK15QAbstractOAuth28tokenUrlEv(const QAbstractOAuth2 *self) {
  return new QUrl(self->tokenUrl());
}

//  void QAbstractOAuth2::setTokenUrl(const QUrl &tokenUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth211setTokenUrlERK4QUrl(
    QAbstractOAuth2 *self,
    const QUrl *tokenUrl) {
  self->setTokenUrl(*tokenUrl);
}

#if !defined(QT_NO_SSL)
//  QSslConfiguration QAbstractOAuth2::sslConfiguration() const
extern "C" Q_DECL_EXPORT
QSslConfiguration *ritual_ZNK15QAbstractOAuth216sslConfigurationEv(
    const QAbstractOAuth2 *self) {
  return new QSslConfiguration(self->sslConfiguration());
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QAbstractOAuth2::setSslConfiguration(const QSslConfiguration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth219setSslConfigurationERK17QSslConfiguration(
    QAbstractOAuth2 *self,
    const QSslConfiguration *configuration) {
  self->setSslConfiguration(*configuration);
}
#endif  // !defined(QT_NO_SSL)

//  void QAbstractOAuth2::prepareRequest(QNetworkRequest *request, const
//      QByteArray &verb, const QByteArray &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth214prepareRequestEP15QNetworkRequestRK10QByteArrayS4_(
    QAbstractOAuth2 *self,
    QNetworkRequest *request,
    const QByteArray *verb,
    const QByteArray *body) {
  self->prepareRequest(request, *verb, *body);
}

//  void QAbstractOAuth2::clearNetworkRequestModifier()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth227clearNetworkRequestModifierEv(
    QAbstractOAuth2 *self) {
  self->clearNetworkRequestModifier();
}

//  void QAbstractOAuth2::refreshTokensImplementation()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth227refreshTokensImplementationEv(
    QAbstractOAuth2 *self) {
  self->refreshTokensImplementation();
}

//  void QAbstractOAuth2::refreshTokens()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth213refreshTokensEv(QAbstractOAuth2 *self) {
  self->refreshTokens();
}

#if !defined(QOAUTH2_NO_LEGACY_SCOPE)
//  void QAbstractOAuth2::scopeChanged(const QString &scope)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth212scopeChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *scope) {
  self->scopeChanged(*scope);
}
#endif  // !defined(QOAUTH2_NO_LEGACY_SCOPE)

//  void QAbstractOAuth2::grantedScopeTokensChanged(const QSet<QByteArray>
//      &tokens)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth225grantedScopeTokensChangedERK4QSetI10QByteArrayE(
    QAbstractOAuth2 *self,
    const QSet<QByteArray> *tokens) {
  self->grantedScopeTokensChanged(*tokens);
}

//  void QAbstractOAuth2::requestedScopeTokensChanged(const QSet<QByteArray>
//      &tokens)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth227requestedScopeTokensChangedERK4QSetI10QByteArrayE(
    QAbstractOAuth2 *self,
    const QSet<QByteArray> *tokens) {
  self->requestedScopeTokensChanged(*tokens);
}

//  void QAbstractOAuth2::userAgentChanged(const QString &userAgent)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth216userAgentChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *userAgent) {
  self->userAgentChanged(*userAgent);
}

//  void QAbstractOAuth2::responseTypeChanged(const QString &responseType)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth219responseTypeChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *responseType) {
  self->responseTypeChanged(*responseType);
}

//  void QAbstractOAuth2::clientIdentifierSharedKeyChanged(const QString
//      &clientIdentifierSharedKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth232clientIdentifierSharedKeyChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *clientIdentifierSharedKey) {
  self->clientIdentifierSharedKeyChanged(*clientIdentifierSharedKey);
}

//  void QAbstractOAuth2::stateChanged(const QString &state)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth212stateChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *state) {
  self->stateChanged(*state);
}

//  void QAbstractOAuth2::expirationAtChanged(const QDateTime &expiration)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth219expirationAtChangedERK9QDateTime(
    QAbstractOAuth2 *self,
    const QDateTime *expiration) {
  self->expirationAtChanged(*expiration);
}

//  void QAbstractOAuth2::refreshTokenChanged(const QString &refreshToken)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth219refreshTokenChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *refreshToken) {
  self->refreshTokenChanged(*refreshToken);
}

//  void QAbstractOAuth2::accessTokenAboutToExpire()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth224accessTokenAboutToExpireEv(
    QAbstractOAuth2 *self) {
  self->accessTokenAboutToExpire();
}

//  void QAbstractOAuth2::refreshLeadTimeChanged(std::chrono::seconds
//      leadTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth222refreshLeadTimeChangedENSt6chrono8durationIlSt5ratioILl1ELl1EEEE(
    QAbstractOAuth2 *self,
    long long leadTime) {
  self->refreshLeadTimeChanged(std::chrono::seconds(leadTime));
}

//  void QAbstractOAuth2::autoRefreshChanged(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth218autoRefreshChangedEb(
    QAbstractOAuth2 *self,
    bool enable) {
  self->autoRefreshChanged(enable);
}

//  void QAbstractOAuth2::nonceModeChanged(NonceMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth216nonceModeChangedENS_9NonceModeE(
    QAbstractOAuth2 *self,
    QAbstractOAuth2::NonceMode mode) {
  self->nonceModeChanged(mode);
}

//  void QAbstractOAuth2::nonceChanged(const QString &nonce)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth212nonceChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *nonce) {
  self->nonceChanged(*nonce);
}

//  void QAbstractOAuth2::idTokenChanged(const QString &idToken)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth214idTokenChangedERK7QString(
    QAbstractOAuth2 *self,
    const QString *idToken) {
  self->idTokenChanged(*idToken);
}

//  void QAbstractOAuth2::tokenUrlChanged(const QUrl &tokenUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth215tokenUrlChangedERK4QUrl(
    QAbstractOAuth2 *self,
    const QUrl *tokenUrl) {
  self->tokenUrlChanged(*tokenUrl);
}

#if !defined(QT_NO_SSL)
//  void QAbstractOAuth2::sslConfigurationChanged(const QSslConfiguration
//      &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth223sslConfigurationChangedERK17QSslConfiguration(
    QAbstractOAuth2 *self,
    const QSslConfiguration *configuration) {
  self->sslConfigurationChanged(*configuration);
}
#endif  // !defined(QT_NO_SSL)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QAbstractOAuth2::error(const QString &error, const QString
//      &errorDescription, const QUrl &uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth25errorERK7QStringS2_RK4QUrl(
    QAbstractOAuth2 *self,
    const QString *error,
    const QString *errorDescription,
    const QUrl *uri) {
  self->error(*error, *errorDescription, *uri);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  void QAbstractOAuth2::serverReportedErrorOccurred(const QString &error,
//      const QString &errorDescription, const QUrl &uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth227serverReportedErrorOccurredERK7QStringS2_RK4QUrl(
    QAbstractOAuth2 *self,
    const QString *error,
    const QString *errorDescription,
    const QUrl *uri) {
  self->serverReportedErrorOccurred(*error, *errorDescription, *uri);
}

//  void QAbstractOAuth2::authorizationCallbackReceived(const QVariantMap
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth229authorizationCallbackReceivedERK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QMap<QString, QVariant> *data) {
  self->authorizationCallbackReceived(*data);
}


//  void QAbstractOAuth2::setResponseType(const QString &responseType)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractOAuth215setResponseTypeERK7QString(
    QAbstractOAuth2 *self,
    const QString *responseType) {
  self->setResponseType(*responseType);
}




//  a Python function taken by a CuteQAbstractOAuth2, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractOAuth2(
    QAbstractOAuth2 *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractOAuth2 *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractOAuth2, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractOAuth2() {
  return &QAbstractOAuth2::staticMetaObject;
}

//  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth24postERK4QUrlRK10QByteArray(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QByteArray *data) {
  return self->QAbstractOAuth2::post(*url, *data);
}

//  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, QHttpMultiPart
//      *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth24postERK4QUrlP14QHttpMultiPart(
    QAbstractOAuth2 *self,
    const QUrl *url,
    QHttpMultiPart *multiPart) {
  return self->QAbstractOAuth2::post(*url, multiPart);
}

//  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth23putERK4QUrlRK10QByteArray(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QByteArray *data) {
  return self->QAbstractOAuth2::put(*url, *data);
}

//  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, QHttpMultiPart
//      *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth23putERK4QUrlP14QHttpMultiPart(
    QAbstractOAuth2 *self,
    const QUrl *url,
    QHttpMultiPart *multiPart) {
  return self->QAbstractOAuth2::put(*url, multiPart);
}

//  void QAbstractOAuth2::prepareRequest(QNetworkRequest *request, const
//      QByteArray &verb, const QByteArray &body)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractOAuth214prepareRequestEP15QNetworkRequestRK10QByteArrayS4_(
    QAbstractOAuth2 *self,
    QNetworkRequest *request,
    const QByteArray *verb,
    const QByteArray *body) {
  self->QAbstractOAuth2::prepareRequest(request, *verb, *body);
}

//  a QSet<QByteArray> a ritual of QAbstractOAuth2 gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractOAuth2__QSet_QByteArray(QSet<QByteArray> *self) {
  delete self;
}

#endif  // !defined(QT_NO_HTTP)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_HTTP)

//  QUrl QAbstractOAuth2::createAuthenticatedUrl(const QUrl &url, const
//      QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QUrl *ritual_own_ZN15QAbstractOAuth222createAuthenticatedUrlERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return new QUrl(
      self->QAbstractOAuth2::createAuthenticatedUrl(
          *url,
          *parameters));
}

//  QNetworkReply *QAbstractOAuth2::head(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth24headERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QAbstractOAuth2::head(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::get(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth23getERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QAbstractOAuth2::get(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth24postERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QAbstractOAuth2::post(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const QVariantMap
//      &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth23putERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QAbstractOAuth2::put(*url, *parameters);
}

//  QNetworkReply *QAbstractOAuth2::deleteResource(const QUrl &url, const
//      QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN15QAbstractOAuth214deleteResourceERK4QUrlRK4QMapI7QString8QVariantE(
    QAbstractOAuth2 *self,
    const QUrl *url,
    const QMap<QString, QVariant> *parameters) {
  return self->QAbstractOAuth2::deleteResource(*url, *parameters);
}

//  Written by hand on 2026-12-08, for
//  QAbstractOAuth2.setNetworkRequestModifier with a function of Python:
//  Qt's public template with a functor of C++ that calls 'call' with 'key'
//  and what Qt hands it, laid out as Qt lays out the arguments of a slot:
//  'args[0]' no place of a return value, then the request and the stage.
//  Qt makes its own slot object of the functor and calls it while
//  'context' lives; where it takes none (no context, or one of another
//  thread), the functor goes at once. 'drop' is called with 'key' when the
//  last copy of the functor goes, as the shared pointer counts the copies.
#include <QtNetwork/qnetworkrequest.h>
#include <memory>

extern "C" Q_DECL_EXPORT
void ritual_cute_o_auth2_set_network_request_modifier(
    QAbstractOAuth2 *self,
    const QObject *context,
    void (*call)(void *, void **),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  self->setNetworkRequestModifier(
      context,
      [call, held](QNetworkRequest &request, QAbstractOAuth::Stage stage) {
        void *args[] = {nullptr, &request, &stage};
        call(held.get(), args);
      });
}

#endif  // !defined(QT_NO_HTTP)
