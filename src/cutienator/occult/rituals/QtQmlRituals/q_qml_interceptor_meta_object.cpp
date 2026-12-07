//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvmemetaobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qqmlpropertycache_p.h>
#include <QtQml/private/qqmlpropertyindex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  Only a class built on QQmlInterceptorMetaObject may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlInterceptorMetaObject : QQmlInterceptorMetaObject {
  using QQmlInterceptorMetaObject::metaCall;
};

//  A QQmlInterceptorMetaObject that Python can take functions over in. Every QQmlInterceptorMetaObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void * (*CuteQQmlInterceptorMetaObjectCall0)(const void *, QObject *, int *);
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef int (*CuteQQmlInterceptorMetaObjectCall1)(const void *, QObject *, int, int, void **, int *);
typedef void (*CuteQQmlInterceptorMetaObjectCall2)(const void *, QObject *, int *);
class CuteQQmlInterceptorMetaObject : public QQmlInterceptorMetaObject {
public:
  using QQmlInterceptorMetaObject::QQmlInterceptorMetaObject;
  CuteQQmlInterceptorMetaObject(const QQmlInterceptorMetaObject & other) : QQmlInterceptorMetaObject(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject")) {
      taken[0] = call;
      return true;
    }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData8metaCallEP7QObjectN11QMetaObject4CallEiPPv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
  //  QMetaObject *QQmlInterceptorMetaObject::toDynamicMetaObject(QObject
  //      *o)
  QMetaObject *toDynamicMetaObject(QObject *o) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlInterceptorMetaObjectCall0 cuteCall = reinterpret_cast<CuteQQmlInterceptorMetaObjectCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, o, &cuteHandled);
      if (cuteHandled) return static_cast<QMetaObject *>(cuteGiven);
    }
    return QQmlInterceptorMetaObject::toDynamicMetaObject(o);
  }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

  //  int QQmlInterceptorMetaObject::metaCall(QObject *o, QMetaObject::Call
  //      c, int id, void **a)
  int metaCall(QObject *o, QMetaObject::Call c, int id, void **a) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlInterceptorMetaObjectCall1 cuteCall = reinterpret_cast<CuteQQmlInterceptorMetaObjectCall1>(taken[1]);
      int cuteGiven = cuteCall(this, o, static_cast<int>(c), id, a, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlInterceptorMetaObject::metaCall(o, c, id, a);
  }

  //  void QDynamicMetaObjectData::objectDestroyed(QObject *a0)
  void objectDestroyed(QObject *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlInterceptorMetaObjectCall2 cuteCall = reinterpret_cast<CuteQQmlInterceptorMetaObjectCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDynamicMetaObjectData::objectDestroyed(a0);
  }
};

//  QQmlInterceptorMetaObject::QQmlInterceptorMetaObject(QObject *obj, const
//      QQmlPropertyCache::ConstPtr &cache)
extern "C" Q_DECL_EXPORT
QQmlInterceptorMetaObject *ritual_ZN25QQmlInterceptorMetaObjectC1EP7QObjectRKN17QQmlPropertyCache8ConstPtrE(
    QObject *obj,
    const QQmlPropertyCache::ConstPtr *cache) {
  return new CuteQQmlInterceptorMetaObject(obj, *cache);
}

//  QQmlInterceptorMetaObject::~QQmlInterceptorMetaObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlInterceptorMetaObjectD1Ev(
    QQmlInterceptorMetaObject *self) {
  delete self;
}

//  void QQmlInterceptorMetaObject::registerInterceptor(QQmlPropertyIndex
//      index, QQmlPropertyValueInterceptor *interceptor)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlInterceptorMetaObject19registerInterceptorE17QQmlPropertyIndexP28QQmlPropertyValueInterceptor(
    QQmlInterceptorMetaObject *self,
    const QQmlPropertyIndex *index,
    QQmlPropertyValueInterceptor *interceptor) {
  self->registerInterceptor(*index, interceptor);
}

//  QQmlInterceptorMetaObject *QQmlInterceptorMetaObject::get(QObject *obj)
extern "C" Q_DECL_EXPORT
QQmlInterceptorMetaObject *ritual_ZN25QQmlInterceptorMetaObject3getEP7QObject(
    QObject *obj) {
  return QQmlInterceptorMetaObject::get(obj);
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QQmlInterceptorMetaObject::toDynamicMetaObject(QObject *o)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN25QQmlInterceptorMetaObject19toDynamicMetaObjectEP7QObject(
    QQmlInterceptorMetaObject *self,
    QObject *o) {
  return self->toDynamicMetaObject(o);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  QQmlPropertyCache::ConstPtr QQmlInterceptorMetaObject::propertyCache()
//      const
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZNK25QQmlInterceptorMetaObject13propertyCacheEv(
    const QQmlInterceptorMetaObject *self) {
  return new QQmlPropertyCache::ConstPtr(self->propertyCache());
}

//  void QQmlInterceptorMetaObject::setPropertyCache(const
//      QQmlPropertyCache::ConstPtr &newCache)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlInterceptorMetaObject16setPropertyCacheERKN17QQmlPropertyCache8ConstPtrE(
    QQmlInterceptorMetaObject *self,
    const QQmlPropertyCache::ConstPtr *newCache) {
  self->setPropertyCache(*newCache);
}

//  bool QQmlInterceptorMetaObject::intercepts(QQmlPropertyIndex
//      propertyIndex) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQmlInterceptorMetaObject10interceptsE17QQmlPropertyIndex(
    const QQmlInterceptorMetaObject *self,
    const QQmlPropertyIndex *propertyIndex) {
  return self->intercepts(*propertyIndex);
}

//  void QQmlInterceptorMetaObject::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlInterceptorMetaObject10invalidateEv(
    QQmlInterceptorMetaObject *self) {
  self->invalidate();
}

//  void QQmlInterceptorMetaObject::setInterceptionMode(QObject *object,
//      InterceptionBehavior behavior)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlInterceptorMetaObject19setInterceptionModeEP7QObjectNS_20InterceptionBehaviorE(
    QObject *object,
    QQmlInterceptorMetaObject::InterceptionBehavior behavior) {
  QQmlInterceptorMetaObject::setInterceptionMode(object, behavior);
}

//  int QQmlInterceptorMetaObject::metaCall(QObject *o, QMetaObject::Call c,
//      int id, void **a)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQmlInterceptorMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlInterceptorMetaObject *self,
    QObject *o,
    QMetaObject::Call c,
    int id,
    void **a) {
  return self->metaCall(o, c, id, a);
}

//  bool QQmlInterceptorMetaObject::intercept(QMetaObject::Call c, int id,
//      void **a)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QQmlInterceptorMetaObject9interceptEN11QMetaObject4CallEiPPv(
    QQmlInterceptorMetaObject *self,
    QMetaObject::Call c,
    int id,
    void **a) {
  return self->intercept(c, id, a);
}

//  bool QQmlInterceptorMetaObject::doIntercept(QMetaObject::Call c, int id,
//      void **a)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QQmlInterceptorMetaObject11doInterceptEN11QMetaObject4CallEiPPv(
    QQmlInterceptorMetaObject *self,
    QMetaObject::Call c,
    int id,
    void **a) {
  return self->doIntercept(c, id, a);
}

//  a Python function taken by a CuteQQmlInterceptorMetaObject, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlInterceptorMetaObject(
    QQmlInterceptorMetaObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlInterceptorMetaObject *>(self)->take(key, call);
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QQmlInterceptorMetaObject::toDynamicMetaObject(QObject *o)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_own_ZN25QQmlInterceptorMetaObject19toDynamicMetaObjectEP7QObject(
    QQmlInterceptorMetaObject *self,
    QObject *o) {
  return self->QQmlInterceptorMetaObject::toDynamicMetaObject(o);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlInterceptorMetaObject::QQmlInterceptorMetaObject(const
//      QQmlInterceptorMetaObject &other)
extern "C" Q_DECL_EXPORT
QQmlInterceptorMetaObject *ritual_ZN25QQmlInterceptorMetaObjectC1ERKS_(
    const QQmlInterceptorMetaObject *other) {
  return new CuteQQmlInterceptorMetaObject(*other);
}

//  reads the data member QQmlPropertyCache::ConstPtr
//      QQmlInterceptorMetaObject::cache
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_get_25QQmlInterceptorMetaObject5cache(
    QQmlInterceptorMetaObject *self) {
  return &self->cache;
}

//  writes the data member QQmlPropertyCache::ConstPtr
//      QQmlInterceptorMetaObject::cache
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlInterceptorMetaObject5cache(
    QQmlInterceptorMetaObject *self,
    const QQmlPropertyCache::ConstPtr *value) {
  self->cache = *value;
}

//  reads the data member QQmlPropertyValueInterceptor *
//      QQmlInterceptorMetaObject::interceptors
extern "C" Q_DECL_EXPORT
QQmlPropertyValueInterceptor *ritual_get_25QQmlInterceptorMetaObject12interceptors(
    QQmlInterceptorMetaObject *self) {
  return self->interceptors;
}

//  writes the data member QQmlPropertyValueInterceptor *
//      QQmlInterceptorMetaObject::interceptors
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlInterceptorMetaObject12interceptors(
    QQmlInterceptorMetaObject *self,
    QQmlPropertyValueInterceptor *value) {
  self->interceptors = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  int QQmlInterceptorMetaObject::metaCall(QObject *o, QMetaObject::Call c,
//      int id, void **a)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN25QQmlInterceptorMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlInterceptorMetaObject *self,
    QObject *o,
    QMetaObject::Call c,
    int id,
    void **a) {
  return static_cast<OwnQQmlInterceptorMetaObject *>(self)->OwnQQmlInterceptorMetaObject::metaCall(
      o,
      c,
      id,
      a);
}

//  the QMetaType of QQmlInterceptorMetaObject, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlInterceptorMetaObject() {
  return new QMetaType(QMetaType::fromType<QQmlInterceptorMetaObject>());
}
