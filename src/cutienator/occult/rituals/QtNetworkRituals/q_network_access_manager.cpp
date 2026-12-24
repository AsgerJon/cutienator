//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qnetworkaccessmanager.h, Qt 6.12.0. Changes made here are lost,
//  save 'setCookieJar', written by hand on 2026-12-24, and
//  'CuteQNetworkAccessManager', 'CutePlacedQNetworkAccessManager',
//  'ritual_cute_placed_size_QNetworkAccessManager',
//  'ritual_cute_place_QNetworkAccessManager', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtNetwork/qnetworkaccessmanager.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qnetworkproxy.h>
#include <QtNetwork/qhstspolicy.h>
#include <QtNetwork/qnetworkrequest.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qsslconfiguration.h>
#include <QtNetwork/qsslerror.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QNetworkAccessManager may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQNetworkAccessManager : QNetworkAccessManager {
  using QNetworkAccessManager::createRequest;
};

//  A QNetworkAccessManager that Python can take functions over in. Every QNetworkAccessManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QString> * (*CuteQNetworkAccessManagerCall0)(const void *, int *);
typedef void * (*CuteQNetworkAccessManagerCall1)(const void *, int, const QNetworkRequest *, QIODevice *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessManagerCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkAccessManagerCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessManagerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessManagerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessManagerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessManagerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkAccessManagerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNetworkAccessManager : public QNetworkAccessManager {
public:
  using QNetworkAccessManager::QNetworkAccessManager;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QNetworkAccessManager16supportedSchemesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QNetworkAccessManager13createRequestENS_9OperationERK15QNetworkRequestP9QIODevice")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QStringList QNetworkAccessManager::supportedSchemes() const
  QStringList supportedSchemes() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall0 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall0>(taken[0]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNetworkAccessManager::supportedSchemes();
  }

  //  QNetworkReply *QNetworkAccessManager::createRequest(Operation op,
  //      const QNetworkRequest &request, QIODevice *outgoingData)
  QNetworkReply *createRequest(
      QNetworkAccessManager::Operation op,
      const QNetworkRequest &request,
      QIODevice *outgoingData) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall1 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, static_cast<int>(op), &request, outgoingData, &cuteHandled);
      if (cuteHandled) return static_cast<QNetworkReply *>(cuteGiven);
    }
    return QNetworkAccessManager::createRequest(op, request, outgoingData);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall2 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall3 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall4 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall5 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall6 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall7 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNetworkAccessManagerCall8 cuteCall = reinterpret_cast<CuteQNetworkAccessManagerCall8>(taken[8]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QNetworkAccessManager::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QNetworkAccessManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNetworkAccessManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QNetworkAccessManager10metaObjectEv(
    const QNetworkAccessManager *self) {
  return self->metaObject();
}

//  void *QNetworkAccessManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QNetworkAccessManager11qt_metacastEPKc(
    QNetworkAccessManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNetworkAccessManager::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QNetworkAccessManager11qt_metacallEN11QMetaObject4CallEiPPv(
    QNetworkAccessManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNetworkAccessManager::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QNetworkAccessManager2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNetworkAccessManager::tr(s, c, n));
}

//  QNetworkAccessManager::QNetworkAccessManager(QObject *parent)
extern "C" Q_DECL_EXPORT
QNetworkAccessManager *ritual_ZN21QNetworkAccessManagerC1EP7QObject(
    QObject *parent) {
  return new CuteQNetworkAccessManager(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQNetworkAccessManager final : public CuteQNetworkAccessManager {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQNetworkAccessManager(CuteEnd end)
      : CuteQNetworkAccessManager(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQNetworkAccessManager() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QNetworkAccessManager(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQNetworkAccessManager));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QNetworkAccessManager *ritual_cute_place_QNetworkAccessManager(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQNetworkAccessManager(
      reinterpret_cast<CutePlacedQNetworkAccessManager::CuteEnd>(end));
}

//  QNetworkAccessManager::~QNetworkAccessManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManagerD1Ev(QNetworkAccessManager *self) {
  delete self;
}

//  QStringList QNetworkAccessManager::supportedSchemes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK21QNetworkAccessManager16supportedSchemesEv(
    const QNetworkAccessManager *self) {
  return new QList<QString>(self->supportedSchemes());
}

//  void QNetworkAccessManager::clearAccessCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager16clearAccessCacheEv(
    QNetworkAccessManager *self) {
  self->clearAccessCache();
}

//  void QNetworkAccessManager::clearConnectionCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager20clearConnectionCacheEv(
    QNetworkAccessManager *self) {
  self->clearConnectionCache();
}

#if !defined(QT_NO_NETWORKPROXY)
//  QNetworkProxy QNetworkAccessManager::proxy() const
extern "C" Q_DECL_EXPORT
QNetworkProxy *ritual_ZNK21QNetworkAccessManager5proxyEv(
    const QNetworkAccessManager *self) {
  return new QNetworkProxy(self->proxy());
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  void QNetworkAccessManager::setProxy(const QNetworkProxy &proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager8setProxyERK13QNetworkProxy(
    QNetworkAccessManager *self,
    const QNetworkProxy *proxy) {
  self->setProxy(*proxy);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  QNetworkProxyFactory *QNetworkAccessManager::proxyFactory() const
extern "C" Q_DECL_EXPORT
QNetworkProxyFactory *ritual_ZNK21QNetworkAccessManager12proxyFactoryEv(
    const QNetworkAccessManager *self) {
  return self->proxyFactory();
}
#endif  // !defined(QT_NO_NETWORKPROXY)

#if !defined(QT_NO_NETWORKPROXY)
//  void QNetworkAccessManager::setProxyFactory(QNetworkProxyFactory
//      *factory)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager15setProxyFactoryEP20QNetworkProxyFactory(
    QNetworkAccessManager *self,
    QNetworkProxyFactory *factory) {
  self->setProxyFactory(factory);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  QAbstractNetworkCache *QNetworkAccessManager::cache() const
extern "C" Q_DECL_EXPORT
QAbstractNetworkCache *ritual_ZNK21QNetworkAccessManager5cacheEv(
    const QNetworkAccessManager *self) {
  return self->cache();
}

//  void QNetworkAccessManager::setCache(QAbstractNetworkCache *cache)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager8setCacheEP21QAbstractNetworkCache(
    QNetworkAccessManager *self,
    QAbstractNetworkCache *cache) {
  self->setCache(cache);
}

//  QNetworkCookieJar *QNetworkAccessManager::cookieJar() const
extern "C" Q_DECL_EXPORT
QNetworkCookieJar *ritual_ZNK21QNetworkAccessManager9cookieJarEv(
    const QNetworkAccessManager *self) {
  return self->cookieJar();
}

//  void QNetworkAccessManager::setCookieJar(QNetworkCookieJar *cookieJar)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager12setCookieJarEP17QNetworkCookieJar(
    QNetworkAccessManager *self,
    QNetworkCookieJar *cookieJar) {
  //  By hand on 2026-12-24 (the ledger's P272): Qt keeps the bare address of
  //  a jar, which managers may share. Where it goes each gets an empty one.
  QNetworkCookieJar *before = self->cookieJar();
  if (before == cookieJar)
    return;
  if (before)
    QObject::disconnect(before, &QObject::destroyed, self, nullptr);
  self->setCookieJar(cookieJar);
  if (cookieJar)
    QObject::connect(cookieJar, &QObject::destroyed, self, [self, cookieJar] {
      if (self->cookieJar() != cookieJar)
        return;
      cookieJar->setParent(nullptr);  // or Qt removes it once more
      self->setCookieJar(new QNetworkCookieJar(self));
    });
}

//  void QNetworkAccessManager::setStrictTransportSecurityEnabled(bool
//      enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager33setStrictTransportSecurityEnabledEb(
    QNetworkAccessManager *self,
    bool enabled) {
  self->setStrictTransportSecurityEnabled(enabled);
}

//  bool QNetworkAccessManager::isStrictTransportSecurityEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkAccessManager32isStrictTransportSecurityEnabledEv(
    const QNetworkAccessManager *self) {
  return self->isStrictTransportSecurityEnabled();
}

//  void QNetworkAccessManager::enableStrictTransportSecurityStore(bool
//      enabled, const QString &storeDir)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager34enableStrictTransportSecurityStoreEbRK7QString(
    QNetworkAccessManager *self,
    bool enabled,
    const QString *storeDir) {
  self->enableStrictTransportSecurityStore(enabled, *storeDir);
}

//  bool QNetworkAccessManager::isStrictTransportSecurityStoreEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkAccessManager37isStrictTransportSecurityStoreEnabledEv(
    const QNetworkAccessManager *self) {
  return self->isStrictTransportSecurityStoreEnabled();
}

//  void QNetworkAccessManager::addStrictTransportSecurityHosts(const
//      QList<QHstsPolicy> &knownHosts)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager31addStrictTransportSecurityHostsERK5QListI11QHstsPolicyE(
    QNetworkAccessManager *self,
    const QList<QHstsPolicy> *knownHosts) {
  self->addStrictTransportSecurityHosts(*knownHosts);
}

//  QList<QHstsPolicy> QNetworkAccessManager::strictTransportSecurityHosts()
//      const
extern "C" Q_DECL_EXPORT
QList<QHstsPolicy> *ritual_ZNK21QNetworkAccessManager28strictTransportSecurityHostsEv(
    const QNetworkAccessManager *self) {
  return new QList<QHstsPolicy>(self->strictTransportSecurityHosts());
}

//  QNetworkReply *QNetworkAccessManager::head(const QNetworkRequest
//      &request)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager4headERK15QNetworkRequest(
    QNetworkAccessManager *self,
    const QNetworkRequest *request) {
  return self->head(*request);
}

//  QNetworkReply *QNetworkAccessManager::get(const QNetworkRequest &request)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager3getERK15QNetworkRequest(
    QNetworkAccessManager *self,
    const QNetworkRequest *request) {
  return self->get(*request);
}

//  QNetworkReply *QNetworkAccessManager::get(const QNetworkRequest &request,
//      QIODevice *data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager3getERK15QNetworkRequestP9QIODevice(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    QIODevice *data) {
  return self->get(*request, data);
}

//  QNetworkReply *QNetworkAccessManager::get(const QNetworkRequest &request,
//      const QByteArray &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager3getERK15QNetworkRequestRK10QByteArray(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    const QByteArray *data) {
  return self->get(*request, *data);
}

//  QNetworkReply *QNetworkAccessManager::post(const QNetworkRequest
//      &request, QIODevice *data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager4postERK15QNetworkRequestP9QIODevice(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    QIODevice *data) {
  return self->post(*request, data);
}

//  QNetworkReply *QNetworkAccessManager::post(const QNetworkRequest
//      &request, const QByteArray &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager4postERK15QNetworkRequestRK10QByteArray(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    const QByteArray *data) {
  return self->post(*request, *data);
}

//  QNetworkReply *QNetworkAccessManager::post(const QNetworkRequest
//      &request, std::nullptr_t a1)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager4postERK15QNetworkRequestDn(
    QNetworkAccessManager *self,
    const QNetworkRequest *request) {
  return self->post(*request, nullptr);
}

//  QNetworkReply *QNetworkAccessManager::put(const QNetworkRequest &request,
//      QIODevice *data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager3putERK15QNetworkRequestP9QIODevice(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    QIODevice *data) {
  return self->put(*request, data);
}

//  QNetworkReply *QNetworkAccessManager::put(const QNetworkRequest &request,
//      const QByteArray &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager3putERK15QNetworkRequestRK10QByteArray(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    const QByteArray *data) {
  return self->put(*request, *data);
}

//  QNetworkReply *QNetworkAccessManager::put(const QNetworkRequest &request,
//      std::nullptr_t a1)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager3putERK15QNetworkRequestDn(
    QNetworkAccessManager *self,
    const QNetworkRequest *request) {
  return self->put(*request, nullptr);
}

//  QNetworkReply *QNetworkAccessManager::deleteResource(const
//      QNetworkRequest &request)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager14deleteResourceERK15QNetworkRequest(
    QNetworkAccessManager *self,
    const QNetworkRequest *request) {
  return self->deleteResource(*request);
}

//  QNetworkReply *QNetworkAccessManager::sendCustomRequest(const
//      QNetworkRequest &request, const QByteArray &verb, QIODevice *data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager17sendCustomRequestERK15QNetworkRequestRK10QByteArrayP9QIODevice(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    const QByteArray *verb,
    QIODevice *data) {
  return self->sendCustomRequest(*request, *verb, data);
}

//  QNetworkReply *QNetworkAccessManager::sendCustomRequest(const
//      QNetworkRequest &request, const QByteArray &verb, const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager17sendCustomRequestERK15QNetworkRequestRK10QByteArrayS5_(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    const QByteArray *verb,
    const QByteArray *data) {
  return self->sendCustomRequest(*request, *verb, *data);
}

#if QT_CONFIG(http) || defined(Q_OS_WASM)
//  QNetworkReply *QNetworkAccessManager::post(const QNetworkRequest
//      &request, QHttpMultiPart *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager4postERK15QNetworkRequestP14QHttpMultiPart(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    QHttpMultiPart *multiPart) {
  return self->post(*request, multiPart);
}
#endif  // QT_CONFIG(http) || defined(Q_OS_WASM)

#if QT_CONFIG(http) || defined(Q_OS_WASM)
//  QNetworkReply *QNetworkAccessManager::put(const QNetworkRequest &request,
//      QHttpMultiPart *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager3putERK15QNetworkRequestP14QHttpMultiPart(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    QHttpMultiPart *multiPart) {
  return self->put(*request, multiPart);
}
#endif  // QT_CONFIG(http) || defined(Q_OS_WASM)

#if QT_CONFIG(http) || defined(Q_OS_WASM)
//  QNetworkReply *QNetworkAccessManager::sendCustomRequest(const
//      QNetworkRequest &request, const QByteArray &verb, QHttpMultiPart
//      *multiPart)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager17sendCustomRequestERK15QNetworkRequestRK10QByteArrayP14QHttpMultiPart(
    QNetworkAccessManager *self,
    const QNetworkRequest *request,
    const QByteArray *verb,
    QHttpMultiPart *multiPart) {
  return self->sendCustomRequest(*request, *verb, multiPart);
}
#endif  // QT_CONFIG(http) || defined(Q_OS_WASM)

#if !defined(QT_NO_SSL)
//  void QNetworkAccessManager::connectToHostEncrypted(const QString
//      &hostName, quint16 port, const QSslConfiguration &sslConfiguration)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager22connectToHostEncryptedERK7QStringtRK17QSslConfiguration(
    QNetworkAccessManager *self,
    const QString *hostName,
    quint16 port,
    const QSslConfiguration *sslConfiguration) {
  self->connectToHostEncrypted(*hostName, port, *sslConfiguration);
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QNetworkAccessManager::connectToHostEncrypted(const QString
//      &hostName, quint16 port, const QSslConfiguration &sslConfiguration,
//      const QString &peerName)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager22connectToHostEncryptedERK7QStringtRK17QSslConfigurationS2_(
    QNetworkAccessManager *self,
    const QString *hostName,
    quint16 port,
    const QSslConfiguration *sslConfiguration,
    const QString *peerName) {
  self->connectToHostEncrypted(
      *hostName,
      port,
      *sslConfiguration,
      *peerName);
}
#endif  // !defined(QT_NO_SSL)

//  void QNetworkAccessManager::connectToHost(const QString &hostName,
//      quint16 port)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager13connectToHostERK7QStringt(
    QNetworkAccessManager *self,
    const QString *hostName,
    quint16 port) {
  self->connectToHost(*hostName, port);
}

//  void
//      QNetworkAccessManager::setRedirectPolicy(QNetworkRequest::RedirectPol
//      icy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager17setRedirectPolicyEN15QNetworkRequest14RedirectPolicyE(
    QNetworkAccessManager *self,
    QNetworkRequest::RedirectPolicy policy) {
  self->setRedirectPolicy(policy);
}

//  QNetworkRequest::RedirectPolicy QNetworkAccessManager::redirectPolicy()
//      const
extern "C" Q_DECL_EXPORT
QNetworkRequest::RedirectPolicy ritual_ZNK21QNetworkAccessManager14redirectPolicyEv(
    const QNetworkAccessManager *self) {
  return self->redirectPolicy();
}

//  bool QNetworkAccessManager::autoDeleteReplies() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNetworkAccessManager17autoDeleteRepliesEv(
    const QNetworkAccessManager *self) {
  return self->autoDeleteReplies();
}

//  void QNetworkAccessManager::setAutoDeleteReplies(bool autoDelete)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager20setAutoDeleteRepliesEb(
    QNetworkAccessManager *self,
    bool autoDelete) {
  self->setAutoDeleteReplies(autoDelete);
}

//  int QNetworkAccessManager::transferTimeout() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QNetworkAccessManager15transferTimeoutEv(
    const QNetworkAccessManager *self) {
  return self->transferTimeout();
}

//  void QNetworkAccessManager::setTransferTimeout(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager18setTransferTimeoutEi(
    QNetworkAccessManager *self,
    int timeout) {
  self->setTransferTimeout(timeout);
}

//  std::chrono::milliseconds
//      QNetworkAccessManager::transferTimeoutAsDuration() const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK21QNetworkAccessManager25transferTimeoutAsDurationEv(
    const QNetworkAccessManager *self) {
  return static_cast<long long>(self->transferTimeoutAsDuration().count());
}

//  void QNetworkAccessManager::setTransferTimeout(std::chrono::milliseconds
//      duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager18setTransferTimeoutENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE(
    QNetworkAccessManager *self,
    long long duration) {
  self->setTransferTimeout(std::chrono::milliseconds(duration));
}

#if !defined(QT_NO_NETWORKPROXY)
//  void QNetworkAccessManager::proxyAuthenticationRequired(const
//      QNetworkProxy &proxy, QAuthenticator *authenticator)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager27proxyAuthenticationRequiredERK13QNetworkProxyP14QAuthenticator(
    QNetworkAccessManager *self,
    const QNetworkProxy *proxy,
    QAuthenticator *authenticator) {
  self->proxyAuthenticationRequired(*proxy, authenticator);
}
#endif  // !defined(QT_NO_NETWORKPROXY)

//  void QNetworkAccessManager::authenticationRequired(QNetworkReply *reply,
//      QAuthenticator *authenticator)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager22authenticationRequiredEP13QNetworkReplyP14QAuthenticator(
    QNetworkAccessManager *self,
    QNetworkReply *reply,
    QAuthenticator *authenticator) {
  self->authenticationRequired(reply, authenticator);
}

//  void QNetworkAccessManager::finished(QNetworkReply *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager8finishedEP13QNetworkReply(
    QNetworkAccessManager *self,
    QNetworkReply *reply) {
  self->finished(reply);
}

#if !defined(QT_NO_SSL)
//  void QNetworkAccessManager::encrypted(QNetworkReply *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager9encryptedEP13QNetworkReply(
    QNetworkAccessManager *self,
    QNetworkReply *reply) {
  self->encrypted(reply);
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void QNetworkAccessManager::sslErrors(QNetworkReply *reply, const
//      QList<QSslError> &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager9sslErrorsEP13QNetworkReplyRK5QListI9QSslErrorE(
    QNetworkAccessManager *self,
    QNetworkReply *reply,
    const QList<QSslError> *errors) {
  self->sslErrors(reply, *errors);
}
#endif  // !defined(QT_NO_SSL)

#if !defined(QT_NO_SSL)
//  void
//      QNetworkAccessManager::preSharedKeyAuthenticationRequired(QNetworkRep
//      ly *reply, QSslPreSharedKeyAuthenticator *authenticator)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkAccessManager34preSharedKeyAuthenticationRequiredEP13QNetworkReplyP29QSslPreSharedKeyAuthenticator(
    QNetworkAccessManager *self,
    QNetworkReply *reply,
    QSslPreSharedKeyAuthenticator *authenticator) {
  self->preSharedKeyAuthenticationRequired(reply, authenticator);
}
#endif  // !defined(QT_NO_SSL)

//  QNetworkReply *QNetworkAccessManager::createRequest(Operation op, const
//      QNetworkRequest &request, QIODevice *outgoingData)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZN21QNetworkAccessManager13createRequestENS_9OperationERK15QNetworkRequestP9QIODevice(
    QNetworkAccessManager *self,
    QNetworkAccessManager::Operation op,
    const QNetworkRequest *request,
    QIODevice *outgoingData) {
  return self->createRequest(op, *request, outgoingData);
}

//  QStringList QNetworkAccessManager::supportedSchemesImplementation() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK21QNetworkAccessManager30supportedSchemesImplementationEv(
    const QNetworkAccessManager *self) {
  return new QList<QString>(self->supportedSchemesImplementation());
}

//  a Python function taken by a CuteQNetworkAccessManager, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkAccessManager(
    QNetworkAccessManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkAccessManager *>(self)->take(key, call);
}

//  the method list moc wrote for QNetworkAccessManager, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkAccessManager() {
  return &QNetworkAccessManager::staticMetaObject;
}

//  QStringList QNetworkAccessManager::supportedSchemes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK21QNetworkAccessManager16supportedSchemesEv(
    const QNetworkAccessManager *self) {
  return new QList<QString>(self->QNetworkAccessManager::supportedSchemes());
}

//  QNetworkReply *QNetworkAccessManager::createRequest(Operation op, const
//      QNetworkRequest &request, QIODevice *outgoingData)
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_own_ZN21QNetworkAccessManager13createRequestENS_9OperationERK15QNetworkRequestP9QIODevice(
    QNetworkAccessManager *self,
    QNetworkAccessManager::Operation op,
    const QNetworkRequest *request,
    QIODevice *outgoingData) {
  return static_cast<OwnQNetworkAccessManager *>(self)->OwnQNetworkAccessManager::createRequest(
      op,
      *request,
      outgoingData);
}
