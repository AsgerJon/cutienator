//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotiledmappingmanagerengine_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeotiledmappingmanagerengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeotilespec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSharedPointer>

//  Only a class built on QGeoTiledMappingManagerEngine may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGeoTiledMappingManagerEngine : QGeoTiledMappingManagerEngine {
  using QGeoTiledMappingManagerEngine::engineTileFinished;
  using QGeoTiledMappingManagerEngine::engineTileError;
};

//  A QGeoTiledMappingManagerEngine that Python can take functions over in. Every QGeoTiledMappingManagerEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQGeoTiledMappingManagerEngineCall0)(const void *, int *);
typedef void (*CuteQGeoTiledMappingManagerEngineCall1)(const void *, QGeoTiledMap *, const QSet<QGeoTileSpec> *, const QSet<QGeoTileSpec> *, int *);
typedef void (*CuteQGeoTiledMappingManagerEngineCall2)(const void *, const QGeoTileSpec *, const QByteArray *, const QString *, int *);
typedef void (*CuteQGeoTiledMappingManagerEngineCall3)(const void *, const QGeoTileSpec *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoTiledMappingManagerEngineCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGeoTiledMappingManagerEngineCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMappingManagerEngineCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMappingManagerEngineCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMappingManagerEngineCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMappingManagerEngineCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGeoTiledMappingManagerEngineCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGeoTiledMappingManagerEngine : public QGeoTiledMappingManagerEngine {
public:
  using QGeoTiledMappingManagerEngine::QGeoTiledMappingManagerEngine;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QGeoMappingManagerEngine9createMapEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QGeoTiledMappingManagerEngine18updateTileRequestsEP12QGeoTiledMapRK4QSetI12QGeoTileSpecES6_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QGeoTiledMappingManagerEngine18engineTileFinishedERK12QGeoTileSpecRK10QByteArrayRK7QString")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QGeoTiledMappingManagerEngine15engineTileErrorERK12QGeoTileSpecRK7QString")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QGeoMap *QGeoTiledMappingManagerEngine::createMap()
  QGeoMap *createMap() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall0 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QGeoMap *>(given);
    }
    return QGeoTiledMappingManagerEngine::createMap();
  }

  //  void QGeoTiledMappingManagerEngine::updateTileRequests(QGeoTiledMap
  //      *map, const QSet<QGeoTileSpec> &tilesAdded, const
  //      QSet<QGeoTileSpec> &tilesRemoved)
  void updateTileRequests(
      QGeoTiledMap *map,
      const QSet<QGeoTileSpec> &tilesAdded,
      const QSet<QGeoTileSpec> &tilesRemoved) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall1 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall1>(taken[1]);
      call(this, map, &tilesAdded, &tilesRemoved, &handled);
      if (handled) return;
    }
    QGeoTiledMappingManagerEngine::updateTileRequests(map, tilesAdded, tilesRemoved);
  }

  //  void QGeoTiledMappingManagerEngine::engineTileFinished(const
  //      QGeoTileSpec &spec, const QByteArray &bytes, const QString
  //      &format)
  void engineTileFinished(
      const QGeoTileSpec &spec,
      const QByteArray &bytes,
      const QString &format) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall2 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall2>(taken[2]);
      call(this, &spec, &bytes, &format, &handled);
      if (handled) return;
    }
    QGeoTiledMappingManagerEngine::engineTileFinished(spec, bytes, format);
  }

  //  void QGeoTiledMappingManagerEngine::engineTileError(const
  //      QGeoTileSpec &spec, const QString &errorString)
  void engineTileError(
      const QGeoTileSpec &spec,
      const QString &errorString) override {
    if (taken[3]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall3 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall3>(taken[3]);
      call(this, &spec, &errorString, &handled);
      if (handled) return;
    }
    QGeoTiledMappingManagerEngine::engineTileError(spec, errorString);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall4 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall5 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall6 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall7 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall8 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall9 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQGeoTiledMappingManagerEngineCall10 call = reinterpret_cast<CuteQGeoTiledMappingManagerEngineCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QGeoTiledMappingManagerEngine::metaObject();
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
    return QGeoTiledMappingManagerEngine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGeoTiledMappingManagerEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QGeoTiledMappingManagerEngine10metaObjectEv(
    const QGeoTiledMappingManagerEngine *self) {
  return self->metaObject();
}

//  void *QGeoTiledMappingManagerEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QGeoTiledMappingManagerEngine11qt_metacastEPKc(
    QGeoTiledMappingManagerEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGeoTiledMappingManagerEngine::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QGeoTiledMappingManagerEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QGeoTiledMappingManagerEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGeoTiledMappingManagerEngine::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QGeoTiledMappingManagerEngine2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGeoTiledMappingManagerEngine::tr(s, c, n));
}

//  QGeoTiledMappingManagerEngine::QGeoTiledMappingManagerEngine(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QGeoTiledMappingManagerEngine *ritual_ZN29QGeoTiledMappingManagerEngineC1EP7QObject(
    QObject *parent) {
  return new CuteQGeoTiledMappingManagerEngine(parent);
}

//  QGeoTiledMappingManagerEngine::~QGeoTiledMappingManagerEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngineD1Ev(
    QGeoTiledMappingManagerEngine *self) {
  delete self;
}

//  QGeoTileFetcher *QGeoTiledMappingManagerEngine::tileFetcher()
extern "C" Q_DECL_EXPORT
QGeoTileFetcher *ritual_ZN29QGeoTiledMappingManagerEngine11tileFetcherEv(
    QGeoTiledMappingManagerEngine *self) {
  return self->tileFetcher();
}

//  QGeoMap *QGeoTiledMappingManagerEngine::createMap()
extern "C" Q_DECL_EXPORT
QGeoMap *ritual_ZN29QGeoTiledMappingManagerEngine9createMapEv(
    QGeoTiledMappingManagerEngine *self) {
  return self->createMap();
}

//  void QGeoTiledMappingManagerEngine::releaseMap(QGeoTiledMap *map)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine10releaseMapEP12QGeoTiledMap(
    QGeoTiledMappingManagerEngine *self,
    QGeoTiledMap *map) {
  self->releaseMap(map);
}

//  QSize QGeoTiledMappingManagerEngine::tileSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK29QGeoTiledMappingManagerEngine8tileSizeEv(
    const QGeoTiledMappingManagerEngine *self) {
  return new QSize(self->tileSize());
}

//  int QGeoTiledMappingManagerEngine::tileVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QGeoTiledMappingManagerEngine11tileVersionEv(
    const QGeoTiledMappingManagerEngine *self) {
  return self->tileVersion();
}

//  void QGeoTiledMappingManagerEngine::updateTileRequests(QGeoTiledMap *map,
//      const QSet<QGeoTileSpec> &tilesAdded, const QSet<QGeoTileSpec>
//      &tilesRemoved)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine18updateTileRequestsEP12QGeoTiledMapRK4QSetI12QGeoTileSpecES6_(
    QGeoTiledMappingManagerEngine *self,
    QGeoTiledMap *map,
    const QSet<QGeoTileSpec> *tilesAdded,
    const QSet<QGeoTileSpec> *tilesRemoved) {
  self->updateTileRequests(map, *tilesAdded, *tilesRemoved);
}

//  QAbstractGeoTileCache *QGeoTiledMappingManagerEngine::tileCache()
extern "C" Q_DECL_EXPORT
QAbstractGeoTileCache *ritual_ZN29QGeoTiledMappingManagerEngine9tileCacheEv(
    QGeoTiledMappingManagerEngine *self) {
  return self->tileCache();
}

//  QSharedPointer<QGeoTileTexture>
//      QGeoTiledMappingManagerEngine::getTileTexture(const QGeoTileSpec
//      &spec)
extern "C" Q_DECL_EXPORT
QSharedPointer<QGeoTileTexture> *ritual_ZN29QGeoTiledMappingManagerEngine14getTileTextureERK12QGeoTileSpec(
    QGeoTiledMappingManagerEngine *self,
    const QGeoTileSpec *spec) {
  return new QSharedPointer<QGeoTileTexture>(self->getTileTexture(*spec));
}

//  QAbstractGeoTileCache::CacheAreas
//      QGeoTiledMappingManagerEngine::cacheHint() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QGeoTiledMappingManagerEngine9cacheHintEv(
    const QGeoTiledMappingManagerEngine *self) {
  return static_cast<int>(self->cacheHint().toInt());
}

//  void QGeoTiledMappingManagerEngine::engineTileFinished(const QGeoTileSpec
//      &spec, const QByteArray &bytes, const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine18engineTileFinishedERK12QGeoTileSpecRK10QByteArrayRK7QString(
    QGeoTiledMappingManagerEngine *self,
    const QGeoTileSpec *spec,
    const QByteArray *bytes,
    const QString *format) {
  self->engineTileFinished(*spec, *bytes, *format);
}

//  void QGeoTiledMappingManagerEngine::engineTileError(const QGeoTileSpec
//      &spec, const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine15engineTileErrorERK12QGeoTileSpecRK7QString(
    QGeoTiledMappingManagerEngine *self,
    const QGeoTileSpec *spec,
    const QString *errorString) {
  self->engineTileError(*spec, *errorString);
}

//  void QGeoTiledMappingManagerEngine::tileError(const QGeoTileSpec &spec,
//      const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine9tileErrorERK12QGeoTileSpecRK7QString(
    QGeoTiledMappingManagerEngine *self,
    const QGeoTileSpec *spec,
    const QString *errorString) {
  self->tileError(*spec, *errorString);
}

//  void QGeoTiledMappingManagerEngine::tileVersionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine18tileVersionChangedEv(
    QGeoTiledMappingManagerEngine *self) {
  self->tileVersionChanged();
}

//  void QGeoTiledMappingManagerEngine::setTileFetcher(QGeoTileFetcher
//      *fetcher)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine14setTileFetcherEP15QGeoTileFetcher(
    QGeoTiledMappingManagerEngine *self,
    QGeoTileFetcher *fetcher) {
  self->setTileFetcher(fetcher);
}

//  void QGeoTiledMappingManagerEngine::setTileSize(const QSize &tileSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine11setTileSizeERK5QSize(
    QGeoTiledMappingManagerEngine *self,
    const QSize *tileSize) {
  self->setTileSize(*tileSize);
}

//  void QGeoTiledMappingManagerEngine::setTileVersion(int version)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine14setTileVersionEi(
    QGeoTiledMappingManagerEngine *self,
    int version) {
  self->setTileVersion(version);
}

//  void QGeoTiledMappingManagerEngine::setCacheHint(QAbstractGeoTileCache::C
//      acheAreas cacheHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine12setCacheHintE6QFlagsIN21QAbstractGeoTileCache9CacheAreaEE(
    QGeoTiledMappingManagerEngine *self,
    int cacheHint) {
  self->setCacheHint(
      QFlags<QAbstractGeoTileCache::CacheArea>::fromInt(cacheHint));
}

//  void QGeoTiledMappingManagerEngine::setTileCache(QAbstractGeoTileCache
//      *cache)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoTiledMappingManagerEngine12setTileCacheEP21QAbstractGeoTileCache(
    QGeoTiledMappingManagerEngine *self,
    QAbstractGeoTileCache *cache) {
  self->setTileCache(cache);
}

//  QGeoTiledMappingManagerEnginePrivate
//      *QGeoTiledMappingManagerEngine::d_func()
extern "C" Q_DECL_EXPORT
QGeoTiledMappingManagerEnginePrivate *ritual_ZN29QGeoTiledMappingManagerEngine6d_funcEv(
    QGeoTiledMappingManagerEngine *self) {
  return self->d_func();
}

//  const QGeoTiledMappingManagerEnginePrivate
//      *QGeoTiledMappingManagerEngine::d_func() const
extern "C" Q_DECL_EXPORT
const QGeoTiledMappingManagerEnginePrivate *ritual_ZNK29QGeoTiledMappingManagerEngine6d_funcEv(
    const QGeoTiledMappingManagerEngine *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGeoTiledMappingManagerEngine, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoTiledMappingManagerEngine(
    QGeoTiledMappingManagerEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoTiledMappingManagerEngine *>(self)->take(key, call);
}

//  the method list moc wrote for QGeoTiledMappingManagerEngine, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoTiledMappingManagerEngine() {
  return &QGeoTiledMappingManagerEngine::staticMetaObject;
}

//  QGeoMap *QGeoTiledMappingManagerEngine::createMap()
extern "C" Q_DECL_EXPORT
QGeoMap *ritual_own_ZN29QGeoTiledMappingManagerEngine9createMapEv(
    QGeoTiledMappingManagerEngine *self) {
  return self->QGeoTiledMappingManagerEngine::createMap();
}

//  void QGeoTiledMappingManagerEngine::engineTileFinished(const QGeoTileSpec
//      &spec, const QByteArray &bytes, const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QGeoTiledMappingManagerEngine18engineTileFinishedERK12QGeoTileSpecRK10QByteArrayRK7QString(
    QGeoTiledMappingManagerEngine *self,
    const QGeoTileSpec *spec,
    const QByteArray *bytes,
    const QString *format) {
  static_cast<OwnQGeoTiledMappingManagerEngine *>(self)->OwnQGeoTiledMappingManagerEngine::engineTileFinished(
      *spec,
      *bytes,
      *format);
}

//  void QGeoTiledMappingManagerEngine::engineTileError(const QGeoTileSpec
//      &spec, const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QGeoTiledMappingManagerEngine15engineTileErrorERK12QGeoTileSpecRK7QString(
    QGeoTiledMappingManagerEngine *self,
    const QGeoTileSpec *spec,
    const QString *errorString) {
  static_cast<OwnQGeoTiledMappingManagerEngine *>(self)->OwnQGeoTiledMappingManagerEngine::engineTileError(
      *spec,
      *errorString);
}

//  a QSharedPointer<QGeoTileTexture> a ritual of
//      QGeoTiledMappingManagerEngine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoTiledMappingManagerEngine__QSharedPointer_QGeoTileTexture(
    QSharedPointer<QGeoTileTexture> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGeoTiledMap::PrefetchStyle
//      QGeoTiledMappingManagerEngine::m_prefetchStyle
extern "C" Q_DECL_EXPORT
QGeoTiledMap::PrefetchStyle ritual_get_29QGeoTiledMappingManagerEngine15m_prefetchStyle(
    QGeoTiledMappingManagerEngine *self) {
  return self->m_prefetchStyle;
}

//  writes the data member QGeoTiledMap::PrefetchStyle
//      QGeoTiledMappingManagerEngine::m_prefetchStyle
extern "C" Q_DECL_EXPORT
void ritual_set_29QGeoTiledMappingManagerEngine15m_prefetchStyle(
    QGeoTiledMappingManagerEngine *self,
    QGeoTiledMap::PrefetchStyle value) {
  self->m_prefetchStyle = value;
}

//  reads the data member QGeoTiledMappingManagerEnginePrivate *
//      QGeoTiledMappingManagerEngine::d_ptr
extern "C" Q_DECL_EXPORT
QGeoTiledMappingManagerEnginePrivate *ritual_get_29QGeoTiledMappingManagerEngine5d_ptr(
    QGeoTiledMappingManagerEngine *self) {
  return self->d_ptr;
}

//  writes the data member QGeoTiledMappingManagerEnginePrivate *
//      QGeoTiledMappingManagerEngine::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_29QGeoTiledMappingManagerEngine5d_ptr(
    QGeoTiledMappingManagerEngine *self,
    QGeoTiledMappingManagerEnginePrivate *value) {
  self->d_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QGeoTiledMappingManagerEngine::updateTileRequests(QGeoTiledMap *map,
//      const QSet<QGeoTileSpec> &tilesAdded, const QSet<QGeoTileSpec>
//      &tilesRemoved)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QGeoTiledMappingManagerEngine18updateTileRequestsEP12QGeoTiledMapRK4QSetI12QGeoTileSpecES6_(
    QGeoTiledMappingManagerEngine *self,
    QGeoTiledMap *map,
    const QSet<QGeoTileSpec> *tilesAdded,
    const QSet<QGeoTileSpec> *tilesRemoved) {
  self->QGeoTiledMappingManagerEngine::updateTileRequests(
      map,
      *tilesAdded,
      *tilesRemoved);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/6.12.0/QtLocation/private/qabstractgeotilecache_p.h>

//  a QSharedPointer<QGeoTileTexture> Python holds (get)
extern "C" Q_DECL_EXPORT
QGeoTileTexture *ritual_get_QGeoTiledMappingManagerEngine__qsp_QGeoTileTexture(
    QSharedPointer<QGeoTileTexture> *self) {
  return self->get();
}

//  a QSharedPointer<QGeoTileTexture> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QGeoTileTexture> *ritual_share_QGeoTiledMappingManagerEngine__qsp_QGeoTileTexture(
    QGeoTileTexture *self) {
  return new QSharedPointer<QGeoTileTexture>(self);
}

//  a QSharedPointer<QGeoTileTexture> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoTiledMappingManagerEngine__qsp_QGeoTileTexture(
    QSharedPointer<QGeoTileTexture> *self) {
  delete self;
}
