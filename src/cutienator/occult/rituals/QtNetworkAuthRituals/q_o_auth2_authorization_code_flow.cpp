//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/qoauth2authorizationcodeflow.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetworkAuth/qoauthglobal.h>
#if !defined(QT_NO_HTTP)
#include <QtNetworkAuth/qoauth2authorizationcodeflow.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QOAuth2AuthorizationCodeFlow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQOAuth2AuthorizationCodeFlow : QOAuth2AuthorizationCodeFlow {
  using QOAuth2AuthorizationCodeFlow::resourceOwnerAuthorization;
};

//  A QOAuth2AuthorizationCodeFlow that Python can take functions over in. Every QOAuth2AuthorizationCodeFlow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall0)(const void *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall1)(const void *, const QUrl *, const QMultiMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef const QUrl * (*CuteQOAuth2AuthorizationCodeFlowCall2)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall3)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall4)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall5)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall6)(const void *, const QUrl *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall7)(const void *, const QUrl *, QHttpMultiPart *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall8)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall9)(const void *, const QUrl *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall10)(const void *, const QUrl *, QHttpMultiPart *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2AuthorizationCodeFlowCall11)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall12)(const void *, QNetworkRequest *, const QByteArray *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOAuth2AuthorizationCodeFlowCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOAuth2AuthorizationCodeFlowCall14)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall15)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall16)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2AuthorizationCodeFlowCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOAuth2AuthorizationCodeFlow : public QOAuth2AuthorizationCodeFlow {
public:
  using QOAuth2AuthorizationCodeFlow::QOAuth2AuthorizationCodeFlow;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth5grantEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth222createAuthenticatedUrlERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth4headERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth3getERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth4postERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth24postERK4QUrlRK10QByteArray")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth24postERK4QUrlP14QHttpMultiPart")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth3putERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth23putERK4QUrlRK10QByteArray")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN15QAbstractOAuth23putERK4QUrlP14QHttpMultiPart")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14deleteResourceERK4QUrlRK4QMapI7QString8QVariantE")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth14prepareRequestEP15QNetworkRequestRK10QByteArrayS4_")) {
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
  //  void QOAuth2AuthorizationCodeFlow::grant()
  void grant() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall0 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QOAuth2AuthorizationCodeFlow::grant();
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QOAuth2AuthorizationCodeFlow::resourceOwnerAuthorization(const
  //      QUrl &url, const QMultiMap<QString, QVariant> &parameters)
  void resourceOwnerAuthorization(
      const QUrl &url,
      const QMultiMap<QString, QVariant> &parameters) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall1 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall1>(taken[1]);
      cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return;
    }
    QOAuth2AuthorizationCodeFlow::resourceOwnerAuthorization(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  QUrl QAbstractOAuth2::createAuthenticatedUrl(const QUrl &url, const
  //      QVariantMap &parameters)
  QUrl createAuthenticatedUrl(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall2 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall2>(taken[2]);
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
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall3 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall3>(taken[3]);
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
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall4 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall4>(taken[4]);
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
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall5 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall5>(taken[5]);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall6 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall7 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall8 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall9 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall10 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall11 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall12 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall12>(taken[12]);
      cuteCall(this, request, &verb, &body, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractOAuth2::prepareRequest(request, verb, body);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQOAuth2AuthorizationCodeFlowCall13 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall13>(taken[13]);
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
      CuteQOAuth2AuthorizationCodeFlowCall14 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall14>(taken[14]);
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
      CuteQOAuth2AuthorizationCodeFlowCall15 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall15>(taken[15]);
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
      CuteQOAuth2AuthorizationCodeFlowCall16 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall16>(taken[16]);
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
      CuteQOAuth2AuthorizationCodeFlowCall17 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall17>(taken[17]);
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
      CuteQOAuth2AuthorizationCodeFlowCall18 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall18>(taken[18]);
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
      CuteQOAuth2AuthorizationCodeFlowCall19 cuteCall = reinterpret_cast<CuteQOAuth2AuthorizationCodeFlowCall19>(taken[19]);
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
    return cuteClassMeta ? cuteClassMeta : QOAuth2AuthorizationCodeFlow::metaObject();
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
    return QOAuth2AuthorizationCodeFlow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOAuth2AuthorizationCodeFlow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QOAuth2AuthorizationCodeFlow10metaObjectEv(
    const QOAuth2AuthorizationCodeFlow *self) {
  return self->metaObject();
}

//  void *QOAuth2AuthorizationCodeFlow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QOAuth2AuthorizationCodeFlow11qt_metacastEPKc(
    QOAuth2AuthorizationCodeFlow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOAuth2AuthorizationCodeFlow::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QOAuth2AuthorizationCodeFlow11qt_metacallEN11QMetaObject4CallEiPPv(
    QOAuth2AuthorizationCodeFlow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOAuth2AuthorizationCodeFlow::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QOAuth2AuthorizationCodeFlow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOAuth2AuthorizationCodeFlow::tr(s, c, n));
}

//  QOAuth2AuthorizationCodeFlow::QOAuth2AuthorizationCodeFlow(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QOAuth2AuthorizationCodeFlow *ritual_ZN28QOAuth2AuthorizationCodeFlowC1EP7QObject(
    QObject *parent) {
  return new CuteQOAuth2AuthorizationCodeFlow(parent);
}

//  QOAuth2AuthorizationCodeFlow::QOAuth2AuthorizationCodeFlow(QNetworkAccess
//      Manager *manager, QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth2AuthorizationCodeFlow *ritual_ZN28QOAuth2AuthorizationCodeFlowC1EP21QNetworkAccessManagerP7QObject(
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQOAuth2AuthorizationCodeFlow(manager, parent);
}

//  QOAuth2AuthorizationCodeFlow::QOAuth2AuthorizationCodeFlow(const QString
//      &clientIdentifier, QNetworkAccessManager *manager, QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth2AuthorizationCodeFlow *ritual_ZN28QOAuth2AuthorizationCodeFlowC1ERK7QStringP21QNetworkAccessManagerP7QObject(
    const QString *clientIdentifier,
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQOAuth2AuthorizationCodeFlow(
      *clientIdentifier,
      manager,
      parent);
}

//  QOAuth2AuthorizationCodeFlow::QOAuth2AuthorizationCodeFlow(const QUrl
//      &authorizationUrl, const QUrl &accessTokenUrl, QNetworkAccessManager
//      *manager, QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth2AuthorizationCodeFlow *ritual_ZN28QOAuth2AuthorizationCodeFlowC1ERK4QUrlS2_P21QNetworkAccessManagerP7QObject(
    const QUrl *authorizationUrl,
    const QUrl *accessTokenUrl,
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQOAuth2AuthorizationCodeFlow(
      *authorizationUrl,
      *accessTokenUrl,
      manager,
      parent);
}

//  QOAuth2AuthorizationCodeFlow::QOAuth2AuthorizationCodeFlow(const QString
//      &clientIdentifier, const QUrl &authorizationUrl, const QUrl
//      &accessTokenUrl, QNetworkAccessManager *manager, QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth2AuthorizationCodeFlow *ritual_ZN28QOAuth2AuthorizationCodeFlowC1ERK7QStringRK4QUrlS5_P21QNetworkAccessManagerP7QObject(
    const QString *clientIdentifier,
    const QUrl *authorizationUrl,
    const QUrl *accessTokenUrl,
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQOAuth2AuthorizationCodeFlow(
      *clientIdentifier,
      *authorizationUrl,
      *accessTokenUrl,
      manager,
      parent);
}

//  QOAuth2AuthorizationCodeFlow::~QOAuth2AuthorizationCodeFlow()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlowD1Ev(
    QOAuth2AuthorizationCodeFlow *self) {
  delete self;
}

#if QT_DEPRECATED_SINCE(6, 13)
//  QUrl QOAuth2AuthorizationCodeFlow::accessTokenUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK28QOAuth2AuthorizationCodeFlow14accessTokenUrlEv(
    const QOAuth2AuthorizationCodeFlow *self) {
  return new QUrl(self->accessTokenUrl());
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QOAuth2AuthorizationCodeFlow::setAccessTokenUrl(const QUrl
//      &accessTokenUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow17setAccessTokenUrlERK4QUrl(
    QOAuth2AuthorizationCodeFlow *self,
    const QUrl *accessTokenUrl) {
  self->setAccessTokenUrl(*accessTokenUrl);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  void QOAuth2AuthorizationCodeFlow::setPkceMethod(PkceMethod method,
//      qsizetype length)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow13setPkceMethodENS_10PkceMethodEx(
    QOAuth2AuthorizationCodeFlow *self,
    QOAuth2AuthorizationCodeFlow::PkceMethod method,
    qsizetype length) {
  self->setPkceMethod(method, length);
}

//  PkceMethod QOAuth2AuthorizationCodeFlow::pkceMethod() const
extern "C" Q_DECL_EXPORT
QOAuth2AuthorizationCodeFlow::PkceMethod ritual_ZNK28QOAuth2AuthorizationCodeFlow10pkceMethodEv(
    const QOAuth2AuthorizationCodeFlow *self) {
  return self->pkceMethod();
}

//  void QOAuth2AuthorizationCodeFlow::grant()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow5grantEv(
    QOAuth2AuthorizationCodeFlow *self) {
  self->grant();
}

#if QT_DEPRECATED_SINCE(6, 13)
//  void QOAuth2AuthorizationCodeFlow::refreshAccessToken()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow18refreshAccessTokenEv(
    QOAuth2AuthorizationCodeFlow *self) {
  self->refreshAccessToken();
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  void QOAuth2AuthorizationCodeFlow::refreshTokensImplementation()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow27refreshTokensImplementationEv(
    QOAuth2AuthorizationCodeFlow *self) {
  self->refreshTokensImplementation();
}

//  QUrl QOAuth2AuthorizationCodeFlow::buildAuthenticateUrl(const
//      QMultiMap<QString, QVariant> &parameters)
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZN28QOAuth2AuthorizationCodeFlow20buildAuthenticateUrlERK9QMultiMapI7QString8QVariantE(
    QOAuth2AuthorizationCodeFlow *self,
    const QMultiMap<QString, QVariant> *parameters) {
  return new QUrl(self->buildAuthenticateUrl(*parameters));
}

//  void QOAuth2AuthorizationCodeFlow::requestAccessToken(const QString
//      &code)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow18requestAccessTokenERK7QString(
    QOAuth2AuthorizationCodeFlow *self,
    const QString *code) {
  self->requestAccessToken(*code);
}

//  void QOAuth2AuthorizationCodeFlow::resourceOwnerAuthorization(const QUrl
//      &url, const QMultiMap<QString, QVariant> &parameters)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE(
    QOAuth2AuthorizationCodeFlow *self,
    const QUrl *url,
    const QMultiMap<QString, QVariant> *parameters) {
  self->resourceOwnerAuthorization(*url, *parameters);
}

#if QT_DEPRECATED_SINCE(6, 13)
//  void QOAuth2AuthorizationCodeFlow::accessTokenUrlChanged(const QUrl
//      &accessTokenUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOAuth2AuthorizationCodeFlow21accessTokenUrlChangedERK4QUrl(
    QOAuth2AuthorizationCodeFlow *self,
    const QUrl *accessTokenUrl) {
  self->accessTokenUrlChanged(*accessTokenUrl);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  QOAuth2AuthorizationCodeFlowPrivate
//      *QOAuth2AuthorizationCodeFlow::d_func()
extern "C" Q_DECL_EXPORT
QOAuth2AuthorizationCodeFlowPrivate *ritual_ZN28QOAuth2AuthorizationCodeFlow6d_funcEv(
    QOAuth2AuthorizationCodeFlow *self) {
  return self->d_func();
}

//  const QOAuth2AuthorizationCodeFlowPrivate
//      *QOAuth2AuthorizationCodeFlow::d_func() const
extern "C" Q_DECL_EXPORT
const QOAuth2AuthorizationCodeFlowPrivate *ritual_ZNK28QOAuth2AuthorizationCodeFlow6d_funcEv(
    const QOAuth2AuthorizationCodeFlow *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQOAuth2AuthorizationCodeFlow, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOAuth2AuthorizationCodeFlow(
    QOAuth2AuthorizationCodeFlow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOAuth2AuthorizationCodeFlow *>(self)->take(key, call);
}

//  the method list moc wrote for QOAuth2AuthorizationCodeFlow, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOAuth2AuthorizationCodeFlow() {
  return &QOAuth2AuthorizationCodeFlow::staticMetaObject;
}

//  void QOAuth2AuthorizationCodeFlow::grant()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QOAuth2AuthorizationCodeFlow5grantEv(
    QOAuth2AuthorizationCodeFlow *self) {
  self->QOAuth2AuthorizationCodeFlow::grant();
}

#endif  // !defined(QT_NO_HTTP)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_HTTP)

//  void QOAuth2AuthorizationCodeFlow::resourceOwnerAuthorization(const QUrl
//      &url, const QMultiMap<QString, QVariant> &parameters)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QOAuth2AuthorizationCodeFlow26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE(
    QOAuth2AuthorizationCodeFlow *self,
    const QUrl *url,
    const QMultiMap<QString, QVariant> *parameters) {
  static_cast<OwnQOAuth2AuthorizationCodeFlow *>(self)->OwnQOAuth2AuthorizationCodeFlow::resourceOwnerAuthorization(
      *url,
      *parameters);
}

#endif  // !defined(QT_NO_HTTP)
