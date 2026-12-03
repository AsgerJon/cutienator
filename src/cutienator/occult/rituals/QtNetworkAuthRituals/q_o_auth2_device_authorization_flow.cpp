//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/qoauth2deviceauthorizationflow.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetworkAuth/qoauthglobal.h>
#if !defined(QT_NO_HTTP)
#include <QtNetworkAuth/qoauth2deviceauthorizationflow.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QOAuth2DeviceAuthorizationFlow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQOAuth2DeviceAuthorizationFlow : QOAuth2DeviceAuthorizationFlow {
  using QOAuth2DeviceAuthorizationFlow::event;
};

//  A QOAuth2DeviceAuthorizationFlow that Python can take functions over in. Every QOAuth2DeviceAuthorizationFlow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall0)(const void *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_HTTP)
typedef bool (*CuteQOAuth2DeviceAuthorizationFlowCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_HTTP)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_HTTP)
typedef const QUrl * (*CuteQOAuth2DeviceAuthorizationFlowCall2)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall3)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall4)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall5)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall6)(const void *, const QUrl *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall7)(const void *, const QUrl *, QHttpMultiPart *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall8)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall9)(const void *, const QUrl *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall10)(const void *, const QUrl *, QHttpMultiPart *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void * (*CuteQOAuth2DeviceAuthorizationFlowCall11)(const void *, const QUrl *, const QMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall12)(const void *, QNetworkRequest *, const QByteArray *, const QByteArray *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall13)(const void *, const QUrl *, const QMultiMap<QString, QVariant> *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOAuth2DeviceAuthorizationFlowCall14)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall15)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall16)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOAuth2DeviceAuthorizationFlowCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOAuth2DeviceAuthorizationFlow : public QOAuth2DeviceAuthorizationFlow {
public:
  using QOAuth2DeviceAuthorizationFlow::QOAuth2DeviceAuthorizationFlow;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth5grantEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#endif  // !defined(QT_NO_QOBJECT)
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
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QMultiMapI7QString8QVariantE")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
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
  //  void QOAuth2DeviceAuthorizationFlow::grant()
  void grant() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOAuth2DeviceAuthorizationFlowCall0 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QOAuth2DeviceAuthorizationFlow::grant();
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_HTTP)
  //  bool QOAuth2DeviceAuthorizationFlow::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQOAuth2DeviceAuthorizationFlowCall1 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QOAuth2DeviceAuthorizationFlow::event(event);
  }
#endif  // !defined(QT_NO_HTTP)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_HTTP)
  //  QUrl QAbstractOAuth2::createAuthenticatedUrl(const QUrl &url, const
  //      QVariantMap &parameters)
  QUrl createAuthenticatedUrl(
      const QUrl &url,
      const QVariantMap &parameters) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQOAuth2DeviceAuthorizationFlowCall2 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall2>(taken[2]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall3 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall3>(taken[3]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall4 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall4>(taken[4]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall5 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall5>(taken[5]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall6 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall6>(taken[6]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall7 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall7>(taken[7]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall8 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall8>(taken[8]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall9 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall9>(taken[9]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall10 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall10>(taken[10]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall11 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall11>(taken[11]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall12 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall12>(taken[12]);
      cuteCall(this, request, &verb, &body, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractOAuth2::prepareRequest(request, verb, body);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QAbstractOAuth::resourceOwnerAuthorization(const QUrl &url,
  //      const QMultiMap<QString, QVariant> &parameters)
  void resourceOwnerAuthorization(
      const QUrl &url,
      const QMultiMap<QString, QVariant> &parameters) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQOAuth2DeviceAuthorizationFlowCall13 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall13>(taken[13]);
      cuteCall(this, &url, &parameters, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractOAuth::resourceOwnerAuthorization(url, parameters);
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQOAuth2DeviceAuthorizationFlowCall14 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall14>(taken[14]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall15 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall15>(taken[15]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall16 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall16>(taken[16]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall17 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall17>(taken[17]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall18 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall18>(taken[18]);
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
      CuteQOAuth2DeviceAuthorizationFlowCall19 cuteCall = reinterpret_cast<CuteQOAuth2DeviceAuthorizationFlowCall19>(taken[19]);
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
    return cuteClassMeta ? cuteClassMeta : QOAuth2DeviceAuthorizationFlow::metaObject();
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
    return QOAuth2DeviceAuthorizationFlow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOAuth2DeviceAuthorizationFlow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK30QOAuth2DeviceAuthorizationFlow10metaObjectEv(
    const QOAuth2DeviceAuthorizationFlow *self) {
  return self->metaObject();
}

//  void *QOAuth2DeviceAuthorizationFlow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN30QOAuth2DeviceAuthorizationFlow11qt_metacastEPKc(
    QOAuth2DeviceAuthorizationFlow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOAuth2DeviceAuthorizationFlow::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN30QOAuth2DeviceAuthorizationFlow11qt_metacallEN11QMetaObject4CallEiPPv(
    QOAuth2DeviceAuthorizationFlow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOAuth2DeviceAuthorizationFlow::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN30QOAuth2DeviceAuthorizationFlow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOAuth2DeviceAuthorizationFlow::tr(s, c, n));
}

//  QOAuth2DeviceAuthorizationFlow::QOAuth2DeviceAuthorizationFlow()
extern "C" Q_DECL_EXPORT
QOAuth2DeviceAuthorizationFlow *ritual_ZN30QOAuth2DeviceAuthorizationFlowC1Ev() {
  return new CuteQOAuth2DeviceAuthorizationFlow();
}

//  QOAuth2DeviceAuthorizationFlow::QOAuth2DeviceAuthorizationFlow(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QOAuth2DeviceAuthorizationFlow *ritual_ZN30QOAuth2DeviceAuthorizationFlowC1EP7QObject(
    QObject *parent) {
  return new CuteQOAuth2DeviceAuthorizationFlow(parent);
}

//  QOAuth2DeviceAuthorizationFlow::QOAuth2DeviceAuthorizationFlow(QNetworkAc
//      cessManager *manager, QObject *parent)
extern "C" Q_DECL_EXPORT
QOAuth2DeviceAuthorizationFlow *ritual_ZN30QOAuth2DeviceAuthorizationFlowC1EP21QNetworkAccessManagerP7QObject(
    QNetworkAccessManager *manager,
    QObject *parent) {
  return new CuteQOAuth2DeviceAuthorizationFlow(manager, parent);
}

//  QOAuth2DeviceAuthorizationFlow::~QOAuth2DeviceAuthorizationFlow()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlowD1Ev(
    QOAuth2DeviceAuthorizationFlow *self) {
  delete self;
}

//  QString QOAuth2DeviceAuthorizationFlow::userCode() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QOAuth2DeviceAuthorizationFlow8userCodeEv(
    const QOAuth2DeviceAuthorizationFlow *self) {
  return new QString(self->userCode());
}

//  QUrl QOAuth2DeviceAuthorizationFlow::verificationUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK30QOAuth2DeviceAuthorizationFlow15verificationUrlEv(
    const QOAuth2DeviceAuthorizationFlow *self) {
  return new QUrl(self->verificationUrl());
}

//  QUrl QOAuth2DeviceAuthorizationFlow::completeVerificationUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK30QOAuth2DeviceAuthorizationFlow23completeVerificationUrlEv(
    const QOAuth2DeviceAuthorizationFlow *self) {
  return new QUrl(self->completeVerificationUrl());
}

//  bool QOAuth2DeviceAuthorizationFlow::isPolling() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QOAuth2DeviceAuthorizationFlow9isPollingEv(
    const QOAuth2DeviceAuthorizationFlow *self) {
  return self->isPolling();
}

//  QDateTime QOAuth2DeviceAuthorizationFlow::userCodeExpirationAt() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK30QOAuth2DeviceAuthorizationFlow20userCodeExpirationAtEv(
    const QOAuth2DeviceAuthorizationFlow *self) {
  return new QDateTime(self->userCodeExpirationAt());
}

//  void QOAuth2DeviceAuthorizationFlow::grant()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow5grantEv(
    QOAuth2DeviceAuthorizationFlow *self) {
  self->grant();
}

//  bool QOAuth2DeviceAuthorizationFlow::startTokenPolling()
extern "C" Q_DECL_EXPORT
bool ritual_ZN30QOAuth2DeviceAuthorizationFlow17startTokenPollingEv(
    QOAuth2DeviceAuthorizationFlow *self) {
  return self->startTokenPolling();
}

//  void QOAuth2DeviceAuthorizationFlow::stopTokenPolling()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow16stopTokenPollingEv(
    QOAuth2DeviceAuthorizationFlow *self) {
  self->stopTokenPolling();
}

//  void QOAuth2DeviceAuthorizationFlow::authorizeWithUserCode(const QUrl
//      &verificationUrl, const QString &userCode, const QUrl
//      &completeVerificationUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow21authorizeWithUserCodeERK4QUrlRK7QStringS2_(
    QOAuth2DeviceAuthorizationFlow *self,
    const QUrl *verificationUrl,
    const QString *userCode,
    const QUrl *completeVerificationUrl) {
  self->authorizeWithUserCode(
      *verificationUrl,
      *userCode,
      *completeVerificationUrl);
}

//  void QOAuth2DeviceAuthorizationFlow::userCodeChanged(const QString
//      &userCode)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow15userCodeChangedERK7QString(
    QOAuth2DeviceAuthorizationFlow *self,
    const QString *userCode) {
  self->userCodeChanged(*userCode);
}

//  void QOAuth2DeviceAuthorizationFlow::verificationUrlChanged(const QUrl
//      &verificationUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow22verificationUrlChangedERK4QUrl(
    QOAuth2DeviceAuthorizationFlow *self,
    const QUrl *verificationUrl) {
  self->verificationUrlChanged(*verificationUrl);
}

//  void QOAuth2DeviceAuthorizationFlow::completeVerificationUrlChanged(const
//      QUrl &completeVerificationUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow30completeVerificationUrlChangedERK4QUrl(
    QOAuth2DeviceAuthorizationFlow *self,
    const QUrl *completeVerificationUrl) {
  self->completeVerificationUrlChanged(*completeVerificationUrl);
}

//  void QOAuth2DeviceAuthorizationFlow::pollingChanged(bool polling)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow14pollingChangedEb(
    QOAuth2DeviceAuthorizationFlow *self,
    bool polling) {
  self->pollingChanged(polling);
}

//  void QOAuth2DeviceAuthorizationFlow::userCodeExpirationAtChanged(const
//      QDateTime &expiration)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow27userCodeExpirationAtChangedERK9QDateTime(
    QOAuth2DeviceAuthorizationFlow *self,
    const QDateTime *expiration) {
  self->userCodeExpirationAtChanged(*expiration);
}

//  bool QOAuth2DeviceAuthorizationFlow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN30QOAuth2DeviceAuthorizationFlow5eventEP6QEvent(
    QOAuth2DeviceAuthorizationFlow *self,
    QEvent *event) {
  return self->event(event);
}

//  void QOAuth2DeviceAuthorizationFlow::refreshTokensImplementation()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QOAuth2DeviceAuthorizationFlow27refreshTokensImplementationEv(
    QOAuth2DeviceAuthorizationFlow *self) {
  self->refreshTokensImplementation();
}

//  QOAuth2DeviceAuthorizationFlowPrivate
//      *QOAuth2DeviceAuthorizationFlow::d_func()
extern "C" Q_DECL_EXPORT
QOAuth2DeviceAuthorizationFlowPrivate *ritual_ZN30QOAuth2DeviceAuthorizationFlow6d_funcEv(
    QOAuth2DeviceAuthorizationFlow *self) {
  return self->d_func();
}

//  const QOAuth2DeviceAuthorizationFlowPrivate
//      *QOAuth2DeviceAuthorizationFlow::d_func() const
extern "C" Q_DECL_EXPORT
const QOAuth2DeviceAuthorizationFlowPrivate *ritual_ZNK30QOAuth2DeviceAuthorizationFlow6d_funcEv(
    const QOAuth2DeviceAuthorizationFlow *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQOAuth2DeviceAuthorizationFlow, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOAuth2DeviceAuthorizationFlow(
    QOAuth2DeviceAuthorizationFlow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOAuth2DeviceAuthorizationFlow *>(self)->take(key, call);
}

//  the method list moc wrote for QOAuth2DeviceAuthorizationFlow, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOAuth2DeviceAuthorizationFlow() {
  return &QOAuth2DeviceAuthorizationFlow::staticMetaObject;
}

//  void QOAuth2DeviceAuthorizationFlow::grant()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN30QOAuth2DeviceAuthorizationFlow5grantEv(
    QOAuth2DeviceAuthorizationFlow *self) {
  self->QOAuth2DeviceAuthorizationFlow::grant();
}

//  bool QOAuth2DeviceAuthorizationFlow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN30QOAuth2DeviceAuthorizationFlow5eventEP6QEvent(
    QOAuth2DeviceAuthorizationFlow *self,
    QEvent *event) {
  return static_cast<OwnQOAuth2DeviceAuthorizationFlow *>(self)->OwnQOAuth2DeviceAuthorizationFlow::event(
      event);
}

#endif  // !defined(QT_NO_HTTP)
