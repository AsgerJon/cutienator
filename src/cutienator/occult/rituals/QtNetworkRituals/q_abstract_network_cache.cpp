//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qabstractnetworkcache.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qabstractnetworkcache.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QAbstractNetworkCache that Python can take functions over in. Every QAbstractNetworkCache
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QNetworkCacheMetaData * (*CuteQAbstractNetworkCacheCall0)(const void *, const QUrl *, int *);
typedef void (*CuteQAbstractNetworkCacheCall1)(const void *, const QNetworkCacheMetaData *, int *);
typedef void * (*CuteQAbstractNetworkCacheCall2)(const void *, const QUrl *, int *);
typedef bool (*CuteQAbstractNetworkCacheCall3)(const void *, const QUrl *, int *);
typedef qint64 (*CuteQAbstractNetworkCacheCall4)(const void *, int *);
typedef void * (*CuteQAbstractNetworkCacheCall5)(const void *, const QNetworkCacheMetaData *, int *);
typedef void (*CuteQAbstractNetworkCacheCall6)(const void *, QIODevice *, int *);
typedef void (*CuteQAbstractNetworkCacheCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractNetworkCacheCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractNetworkCacheCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractNetworkCacheCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractNetworkCacheCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractNetworkCacheCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractNetworkCacheCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractNetworkCacheCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractNetworkCache : public QAbstractNetworkCache {
public:
  using QAbstractNetworkCache::QAbstractNetworkCache;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QAbstractNetworkCache8metaDataERK4QUrl")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QAbstractNetworkCache14updateMetaDataERK21QNetworkCacheMetaData")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QAbstractNetworkCache4dataERK4QUrl")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QAbstractNetworkCache6removeERK4QUrl")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QAbstractNetworkCache9cacheSizeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QAbstractNetworkCache7prepareERK21QNetworkCacheMetaData")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QAbstractNetworkCache6insertEP9QIODevice")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QAbstractNetworkCache5clearEv")) {
      taken[7] = call;
      return true;
    }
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

  //  QNetworkCacheMetaData QAbstractNetworkCache::metaData(const QUrl
  //      &url)
  QNetworkCacheMetaData metaData(const QUrl &url) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall0 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall0>(taken[0]);
      const QNetworkCacheMetaData * cuteGiven = cuteCall(this, &url, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNetworkCacheMetaData();
  }

  //  void QAbstractNetworkCache::updateMetaData(const
  //      QNetworkCacheMetaData &metaData)
  void updateMetaData(const QNetworkCacheMetaData &metaData) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall1 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall1>(taken[1]);
      cuteCall(this, &metaData, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QIODevice *QAbstractNetworkCache::data(const QUrl &url)
  QIODevice *data(const QUrl &url) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall2 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &url, &cuteHandled);
      if (cuteHandled) return static_cast<QIODevice *>(cuteGiven);
    }
    return nullptr;
  }

  //  bool QAbstractNetworkCache::remove(const QUrl &url)
  bool remove(const QUrl &url) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall3 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &url, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  qint64 QAbstractNetworkCache::cacheSize() const
  qint64 cacheSize() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall4 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qint64();
  }

  //  QIODevice *QAbstractNetworkCache::prepare(const QNetworkCacheMetaData
  //      &metaData)
  QIODevice *prepare(const QNetworkCacheMetaData &metaData) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall5 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &metaData, &cuteHandled);
      if (cuteHandled) return static_cast<QIODevice *>(cuteGiven);
    }
    return nullptr;
  }

  //  void QAbstractNetworkCache::insert(QIODevice *device)
  void insert(QIODevice *device) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall6 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall6>(taken[6]);
      cuteCall(this, device, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QAbstractNetworkCache::clear()
  void clear() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall7 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractNetworkCacheCall8 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall8>(taken[8]);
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
      CuteQAbstractNetworkCacheCall9 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall9>(taken[9]);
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
      CuteQAbstractNetworkCacheCall10 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall10>(taken[10]);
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
      CuteQAbstractNetworkCacheCall11 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall11>(taken[11]);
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
      CuteQAbstractNetworkCacheCall12 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall12>(taken[12]);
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
      CuteQAbstractNetworkCacheCall13 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall13>(taken[13]);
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
      CuteQAbstractNetworkCacheCall14 cuteCall = reinterpret_cast<CuteQAbstractNetworkCacheCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractNetworkCache::metaObject();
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
    return QAbstractNetworkCache::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractNetworkCache::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QAbstractNetworkCache10metaObjectEv(
    const QAbstractNetworkCache *self) {
  return self->metaObject();
}

//  void *QAbstractNetworkCache::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QAbstractNetworkCache11qt_metacastEPKc(
    QAbstractNetworkCache *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractNetworkCache::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QAbstractNetworkCache11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractNetworkCache *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractNetworkCache::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QAbstractNetworkCache2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractNetworkCache::tr(s, c, n));
}

//  QAbstractNetworkCache::~QAbstractNetworkCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractNetworkCacheD1Ev(QAbstractNetworkCache *self) {
  delete self;
}

//  QNetworkCacheMetaData QAbstractNetworkCache::metaData(const QUrl &url)
extern "C" Q_DECL_EXPORT
QNetworkCacheMetaData *ritual_ZN21QAbstractNetworkCache8metaDataERK4QUrl(
    QAbstractNetworkCache *self,
    const QUrl *url) {
  return new QNetworkCacheMetaData(self->metaData(*url));
}

//  void QAbstractNetworkCache::updateMetaData(const QNetworkCacheMetaData
//      &metaData)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractNetworkCache14updateMetaDataERK21QNetworkCacheMetaData(
    QAbstractNetworkCache *self,
    const QNetworkCacheMetaData *metaData) {
  self->updateMetaData(*metaData);
}

//  QIODevice *QAbstractNetworkCache::data(const QUrl &url)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN21QAbstractNetworkCache4dataERK4QUrl(
    QAbstractNetworkCache *self,
    const QUrl *url) {
  return self->data(*url);
}

//  bool QAbstractNetworkCache::remove(const QUrl &url)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QAbstractNetworkCache6removeERK4QUrl(
    QAbstractNetworkCache *self,
    const QUrl *url) {
  return self->remove(*url);
}

//  qint64 QAbstractNetworkCache::cacheSize() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK21QAbstractNetworkCache9cacheSizeEv(
    const QAbstractNetworkCache *self) {
  return self->cacheSize();
}

//  QIODevice *QAbstractNetworkCache::prepare(const QNetworkCacheMetaData
//      &metaData)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZN21QAbstractNetworkCache7prepareERK21QNetworkCacheMetaData(
    QAbstractNetworkCache *self,
    const QNetworkCacheMetaData *metaData) {
  return self->prepare(*metaData);
}

//  void QAbstractNetworkCache::insert(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractNetworkCache6insertEP9QIODevice(
    QAbstractNetworkCache *self,
    QIODevice *device) {
  self->insert(device);
}

//  void QAbstractNetworkCache::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractNetworkCache5clearEv(QAbstractNetworkCache *self) {
  self->clear();
}

//  QAbstractNetworkCache::QAbstractNetworkCache(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractNetworkCache *ritual_ZN21QAbstractNetworkCacheC1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractNetworkCache(parent);
}

//  a Python function taken by a CuteQAbstractNetworkCache, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractNetworkCache(
    QAbstractNetworkCache *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractNetworkCache *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractNetworkCache, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractNetworkCache() {
  return &QAbstractNetworkCache::staticMetaObject;
}
