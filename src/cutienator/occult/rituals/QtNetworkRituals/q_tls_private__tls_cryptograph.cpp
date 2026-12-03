//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qtlsbackend_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qtlsbackend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qsslerror.h>
#include <QtNetwork/qsslcipher.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/qocspresponse.h>
#endif
#include <QtNetwork/qsslcertificate.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <memory>

//  A QTlsPrivate::TlsCryptograph that Python can take functions over in. Every QTlsPrivate::TlsCryptograph
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall0)(const void *, QSslSocket *, QSslSocketPrivate *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef const QList<QSslError> * (*CuteQTlsPrivate_TlsCryptographCall1)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall2)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall3)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall4)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall5)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall6)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall7)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall8)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef const QSslCipher * (*CuteQTlsPrivate_TlsCryptographCall9)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef int (*CuteQTlsPrivate_TlsCryptographCall10)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef void (*CuteQTlsPrivate_TlsCryptographCall11)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef bool (*CuteQTlsPrivate_TlsCryptographCall12)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
typedef const QList<QOcspResponse> * (*CuteQTlsPrivate_TlsCryptographCall13)(const void *, int *);
#endif  // QT_CONFIG(ssl)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTlsPrivate_TlsCryptographCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTlsPrivate_TlsCryptographCall15)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTlsPrivate_TlsCryptographCall16)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTlsPrivate_TlsCryptographCall17)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTlsPrivate_TlsCryptographCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTlsPrivate_TlsCryptographCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTlsPrivate_TlsCryptographCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTlsPrivate_TlsCryptograph : public QTlsPrivate::TlsCryptograph {
public:
  using QTlsPrivate::TlsCryptograph::TlsCryptograph;
  void *taken[21] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph4initEP10QSslSocketP17QSslSocketPrivate")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK11QTlsPrivate14TlsCryptograph9tlsErrorsEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph21startClientEncryptionEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph21startServerEncryptionEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph17continueHandshakeEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph27enableHandshakeContinuationEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph18disconnectFromHostEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph12disconnectedEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph13cancelCAFetchEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK11QTlsPrivate14TlsCryptograph13sessionCipherEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK11QTlsPrivate14TlsCryptograph15sessionProtocolEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZN11QTlsPrivate14TlsCryptograph8transmitEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK11QTlsPrivate14TlsCryptograph18hasUndecryptedDataEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
    if (!std::strcmp(key, "_ZNK11QTlsPrivate14TlsCryptograph5ocspsEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(ssl)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::init(QSslSocket *q,
  //      QSslSocketPrivate *d)
  void init(QSslSocket *q, QSslSocketPrivate *d) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall0 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall0>(taken[0]);
      cuteCall(this, q, d, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  QList<QSslError> QTlsPrivate::TlsCryptograph::tlsErrors() const
  QList<QSslError> tlsErrors() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall1 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall1>(taken[1]);
      const QList<QSslError> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QSslError>();
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::startClientEncryption()
  void startClientEncryption() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall2 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::startServerEncryption()
  void startServerEncryption() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall3 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::continueHandshake()
  void continueHandshake() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall4 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::enableHandshakeContinuation()
  void enableHandshakeContinuation() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall5 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTlsPrivate::TlsCryptograph::enableHandshakeContinuation();
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::disconnectFromHost()
  void disconnectFromHost() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall6 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::disconnected()
  void disconnected() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall7 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::cancelCAFetch()
  void cancelCAFetch() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall8 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTlsPrivate::TlsCryptograph::cancelCAFetch();
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  QSslCipher QTlsPrivate::TlsCryptograph::sessionCipher() const
  QSslCipher sessionCipher() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall9 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall9>(taken[9]);
      const QSslCipher * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSslCipher();
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  QSsl::SslProtocol QTlsPrivate::TlsCryptograph::sessionProtocol()
  //      const
  QSsl::SslProtocol sessionProtocol() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall10 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall10>(taken[10]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSsl::SslProtocol>(cuteGiven);
    }
    return QSsl::SslProtocol();
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  void QTlsPrivate::TlsCryptograph::transmit()
  void transmit() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall11 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  bool QTlsPrivate::TlsCryptograph::hasUndecryptedData() const
  bool hasUndecryptedData() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall12 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTlsPrivate::TlsCryptograph::hasUndecryptedData();
  }
#endif  // QT_CONFIG(ssl)

#if QT_CONFIG(ssl)
  //  QList<QOcspResponse> QTlsPrivate::TlsCryptograph::ocsps() const
  QList<QOcspResponse> ocsps() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall13 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall13>(taken[13]);
      const QList<QOcspResponse> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTlsPrivate::TlsCryptograph::ocsps();
  }
#endif  // QT_CONFIG(ssl)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall14 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall15 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall16 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall17 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall18 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall19 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall19>(taken[19]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTlsPrivate_TlsCryptographCall20 cuteCall = reinterpret_cast<CuteQTlsPrivate_TlsCryptographCall20>(taken[20]);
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
    return cuteClassMeta ? cuteClassMeta : QTlsPrivate::TlsCryptograph::metaObject();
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
    return QTlsPrivate::TlsCryptograph::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QTlsPrivate::TlsCryptograph::~TlsCryptograph()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptographD1Ev(
    QTlsPrivate::TlsCryptograph *self) {
  delete self;
}

//  void QTlsPrivate::TlsCryptograph::init(QSslSocket *q, QSslSocketPrivate
//      *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph4initEP10QSslSocketP17QSslSocketPrivate(
    QTlsPrivate::TlsCryptograph *self,
    QSslSocket *q,
    QSslSocketPrivate *d) {
  self->init(q, d);
}

//  void QTlsPrivate::TlsCryptograph::checkSettingSslContext(std::shared_ptr<
//      QSslContext> tlsContext)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph22checkSettingSslContextESt10shared_ptrI11QSslContextE(
    QTlsPrivate::TlsCryptograph *self,
    const std::shared_ptr<QSslContext> *tlsContext) {
  self->checkSettingSslContext(*tlsContext);
}

//  std::shared_ptr<QSslContext> QTlsPrivate::TlsCryptograph::sslContext()
//      const
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSslContext> *ritual_ZNK11QTlsPrivate14TlsCryptograph10sslContextEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return new std::shared_ptr<QSslContext>(self->sslContext());
}

//  QList<QSslError> QTlsPrivate::TlsCryptograph::tlsErrors() const
extern "C" Q_DECL_EXPORT
QList<QSslError> *ritual_ZNK11QTlsPrivate14TlsCryptograph9tlsErrorsEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return new QList<QSslError>(self->tlsErrors());
}

//  void QTlsPrivate::TlsCryptograph::startClientEncryption()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph21startClientEncryptionEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->startClientEncryption();
}

//  void QTlsPrivate::TlsCryptograph::startServerEncryption()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph21startServerEncryptionEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->startServerEncryption();
}

//  void QTlsPrivate::TlsCryptograph::continueHandshake()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph17continueHandshakeEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->continueHandshake();
}

//  void QTlsPrivate::TlsCryptograph::enableHandshakeContinuation()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph27enableHandshakeContinuationEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->enableHandshakeContinuation();
}

//  void QTlsPrivate::TlsCryptograph::disconnectFromHost()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph18disconnectFromHostEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->disconnectFromHost();
}

//  void QTlsPrivate::TlsCryptograph::disconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph12disconnectedEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->disconnected();
}

//  void QTlsPrivate::TlsCryptograph::cancelCAFetch()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph13cancelCAFetchEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->cancelCAFetch();
}

//  QSslCipher QTlsPrivate::TlsCryptograph::sessionCipher() const
extern "C" Q_DECL_EXPORT
QSslCipher *ritual_ZNK11QTlsPrivate14TlsCryptograph13sessionCipherEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return new QSslCipher(self->sessionCipher());
}

//  QSsl::SslProtocol QTlsPrivate::TlsCryptograph::sessionProtocol() const
extern "C" Q_DECL_EXPORT
QSsl::SslProtocol ritual_ZNK11QTlsPrivate14TlsCryptograph15sessionProtocolEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return self->sessionProtocol();
}

//  void QTlsPrivate::TlsCryptograph::transmit()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTlsPrivate14TlsCryptograph8transmitEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->transmit();
}

//  bool QTlsPrivate::TlsCryptograph::hasUndecryptedData() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QTlsPrivate14TlsCryptograph18hasUndecryptedDataEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return self->hasUndecryptedData();
}

//  QList<QOcspResponse> QTlsPrivate::TlsCryptograph::ocsps() const
extern "C" Q_DECL_EXPORT
QList<QOcspResponse> *ritual_ZNK11QTlsPrivate14TlsCryptograph5ocspsEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return new QList<QOcspResponse>(self->ocsps());
}

//  bool QTlsPrivate::TlsCryptograph::isMatchingHostname(const
//      QSslCertificate &cert, const QString &peerName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTlsPrivate14TlsCryptograph18isMatchingHostnameERK15QSslCertificateRK7QString(
    const QSslCertificate *cert,
    const QString *peerName) {
  return QTlsPrivate::TlsCryptograph::isMatchingHostname(*cert, *peerName);
}

//  void QTlsPrivate::TlsCryptograph::setErrorAndEmit(QSslSocketPrivate *d,
//      QAbstractSocket::SocketError errorCode, const QString
//      &errorDescription) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QTlsPrivate14TlsCryptograph15setErrorAndEmitEP17QSslSocketPrivateN15QAbstractSocket11SocketErrorERK7QString(
    const QTlsPrivate::TlsCryptograph *self,
    QSslSocketPrivate *d,
    QAbstractSocket::SocketError errorCode,
    const QString *errorDescription) {
  self->setErrorAndEmit(d, errorCode, *errorDescription);
}

//  a Python function taken by a CuteQTlsPrivate_TlsCryptograph, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTlsPrivate_TlsCryptograph(
    QTlsPrivate::TlsCryptograph *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTlsPrivate_TlsCryptograph *>(self)->take(key, call);
}

//  the method list moc wrote for QTlsPrivate::TlsCryptograph, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTlsPrivate_TlsCryptograph() {
  return &QTlsPrivate::TlsCryptograph::staticMetaObject;
}

//  void QTlsPrivate::TlsCryptograph::enableHandshakeContinuation()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QTlsPrivate14TlsCryptograph27enableHandshakeContinuationEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->QTlsPrivate::TlsCryptograph::enableHandshakeContinuation();
}

//  void QTlsPrivate::TlsCryptograph::cancelCAFetch()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QTlsPrivate14TlsCryptograph13cancelCAFetchEv(
    QTlsPrivate::TlsCryptograph *self) {
  self->QTlsPrivate::TlsCryptograph::cancelCAFetch();
}

//  bool QTlsPrivate::TlsCryptograph::hasUndecryptedData() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QTlsPrivate14TlsCryptograph18hasUndecryptedDataEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return self->QTlsPrivate::TlsCryptograph::hasUndecryptedData();
}

//  a std::shared_ptr<QSslContext> a ritual of QTlsPrivate::TlsCryptograph
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTlsPrivate_TlsCryptograph__std_shared_ptr_QSslContext(
    std::shared_ptr<QSslContext> *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(ssl)

//  QTlsPrivate::TlsCryptograph::TlsCryptograph()
extern "C" Q_DECL_EXPORT
QTlsPrivate::TlsCryptograph *ritual_ZN11QTlsPrivate14TlsCryptographC1Ev() {
  return new CuteQTlsPrivate_TlsCryptograph();
}

//  QList<QOcspResponse> QTlsPrivate::TlsCryptograph::ocsps() const
extern "C" Q_DECL_EXPORT
QList<QOcspResponse> *ritual_own_ZNK11QTlsPrivate14TlsCryptograph5ocspsEv(
    const QTlsPrivate::TlsCryptograph *self) {
  return new QList<QOcspResponse>(
      self->QTlsPrivate::TlsCryptograph::ocsps());
}

#endif  // QT_CONFIG(ssl)
