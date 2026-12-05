//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QFontCache that Python can take functions over in. Every QFontCache
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontCacheCall0)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFontCacheCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFontCacheCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontCacheCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontCacheCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontCacheCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontCacheCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFontCache : public QFontCache {
public:
  using QFontCache::QFontCache;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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
  //  void QFontCache::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQFontCacheCall0 call = reinterpret_cast<CuteQFontCacheCall0>(taken[0]);
      call(this, event, &handled);
      if (handled) return;
    }
    QFontCache::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQFontCacheCall1 call = reinterpret_cast<CuteQFontCacheCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQFontCacheCall2 call = reinterpret_cast<CuteQFontCacheCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQFontCacheCall3 call = reinterpret_cast<CuteQFontCacheCall3>(taken[3]);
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
      CuteQFontCacheCall4 call = reinterpret_cast<CuteQFontCacheCall4>(taken[4]);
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
      CuteQFontCacheCall5 call = reinterpret_cast<CuteQFontCacheCall5>(taken[5]);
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
      CuteQFontCacheCall6 call = reinterpret_cast<CuteQFontCacheCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QFontCache::metaObject();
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
    return QFontCache::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QFontCache *QFontCache::instance()
extern "C" Q_DECL_EXPORT
QFontCache *ritual_ZN10QFontCache8instanceEv() {
  return QFontCache::instance();
}

//  void QFontCache::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache7cleanupEv() {
  QFontCache::cleanup();
}

//  QFontCache::QFontCache()
extern "C" Q_DECL_EXPORT
QFontCache *ritual_ZN10QFontCacheC1Ev() {
  return new CuteQFontCache();
}

//  QFontCache::~QFontCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCacheD1Ev(QFontCache *self) {
  delete self;
}

//  int QFontCache::id() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QFontCache2idEv(const QFontCache *self) {
  return self->id();
}

//  void QFontCache::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache5clearEv(QFontCache *self) {
  self->clear();
}

//  QFontEngineData *QFontCache::findEngineData(const QFontDef &def) const
extern "C" Q_DECL_EXPORT
QFontEngineData *ritual_ZNK10QFontCache14findEngineDataERK8QFontDef(
    const QFontCache *self,
    const QFontDef *def) {
  return self->findEngineData(*def);
}

//  void QFontCache::insertEngineData(const QFontDef &def, QFontEngineData
//      *engineData)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache16insertEngineDataERK8QFontDefP15QFontEngineData(
    QFontCache *self,
    const QFontDef *def,
    QFontEngineData *engineData) {
  self->insertEngineData(*def, engineData);
}

//  QFontEngine *QFontCache::findEngine(const Key &key)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZN10QFontCache10findEngineERKNS_3KeyE(
    QFontCache *self,
    const QFontCache::Key *key) {
  return self->findEngine(*key);
}

//  void QFontCache::updateHitCountAndTimeStamp(Engine &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache26updateHitCountAndTimeStampERNS_6EngineE(
    QFontCache *self,
    QFontCache::Engine *value) {
  self->updateHitCountAndTimeStamp(*value);
}

//  void QFontCache::insertEngine(const Key &key, QFontEngine *engine, bool
//      insertMulti)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache12insertEngineERKNS_3KeyEP11QFontEngineb(
    QFontCache *self,
    const QFontCache::Key *key,
    QFontEngine *engine,
    bool insertMulti) {
  self->insertEngine(*key, engine, insertMulti);
}

//  void QFontCache::increaseCost(uint cost)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache12increaseCostEj(QFontCache *self, uint cost) {
  self->increaseCost(cost);
}

//  void QFontCache::decreaseCost(uint cost)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache12decreaseCostEj(QFontCache *self, uint cost) {
  self->decreaseCost(cost);
}

//  void QFontCache::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache10timerEventEP11QTimerEvent(
    QFontCache *self,
    QTimerEvent *event) {
  self->timerEvent(event);
}

//  void QFontCache::decreaseCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache13decreaseCacheEv(QFontCache *self) {
  self->decreaseCache();
}

//  a Python function taken by a CuteQFontCache, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFontCache(QFontCache *self, const char *key, void *call) {
  return static_cast<CuteQFontCache *>(self)->take(key, call);
}

//  the method list moc wrote for QFontCache, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFontCache() {
  return &QFontCache::staticMetaObject;
}

//  void QFontCache::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QFontCache10timerEventEP11QTimerEvent(
    QFontCache *self,
    QTimerEvent *event) {
  self->QFontCache::timerEvent(event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint QFontCache::total_cost
extern "C" Q_DECL_EXPORT
uint ritual_get_10QFontCache10total_cost(QFontCache *self) {
  return self->total_cost;
}

//  writes the data member uint QFontCache::total_cost
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache10total_cost(QFontCache *self, uint value) {
  self->total_cost = value;
}

//  reads the data member uint QFontCache::max_cost
extern "C" Q_DECL_EXPORT
uint ritual_get_10QFontCache8max_cost(QFontCache *self) {
  return self->max_cost;
}

//  writes the data member uint QFontCache::max_cost
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache8max_cost(QFontCache *self, uint value) {
  self->max_cost = value;
}

//  reads the data member uint QFontCache::current_timestamp
extern "C" Q_DECL_EXPORT
uint ritual_get_10QFontCache17current_timestamp(QFontCache *self) {
  return self->current_timestamp;
}

//  writes the data member uint QFontCache::current_timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache17current_timestamp(
    QFontCache *self,
    uint value) {
  self->current_timestamp = value;
}

//  reads the data member bool QFontCache::fast
extern "C" Q_DECL_EXPORT
bool ritual_get_10QFontCache4fast(QFontCache *self) {
  return self->fast;
}

//  writes the data member bool QFontCache::fast
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache4fast(QFontCache *self, bool value) {
  self->fast = value;
}

//  reads the data member const bool QFontCache::autoClean
extern "C" Q_DECL_EXPORT
bool ritual_get_10QFontCache9autoClean(QFontCache *self) {
  return self->autoClean;
}

//  reads the data member const int QFontCache::m_id
extern "C" Q_DECL_EXPORT
int ritual_get_10QFontCache4m_id(QFontCache *self) {
  return self->m_id;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/6.12.0/QtGui/private/qfontengine_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member EngineDataCache QFontCache::engineDataCache
extern "C" Q_DECL_EXPORT
QMap<QFontDef, QFontEngineData *> *ritual_get_10QFontCache15engineDataCache(
    QFontCache *self) {
  return &self->engineDataCache;
}

//  writes the data member EngineDataCache QFontCache::engineDataCache
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache15engineDataCache(
    QFontCache *self,
    const QMap<QFontDef, QFontEngineData *> *value) {
  self->engineDataCache = *value;
}

//  reads the data member QHash<QFontEngine *, int>
//      QFontCache::engineCacheCount
extern "C" Q_DECL_EXPORT
QHash<QFontEngine *, int> *ritual_get_10QFontCache16engineCacheCount(
    QFontCache *self) {
  return &self->engineCacheCount;
}

//  writes the data member QHash<QFontEngine *, int>
//      QFontCache::engineCacheCount
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache16engineCacheCount(
    QFontCache *self,
    const QHash<QFontEngine *, int> *value) {
  self->engineCacheCount = *value;
}
