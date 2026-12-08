//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlproxymetaobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlproxymetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  Only a class built on QQmlProxyMetaObject may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlProxyMetaObject : QQmlProxyMetaObject {
  using QQmlProxyMetaObject::metaCall;
  using QQmlProxyMetaObject::toDynamicMetaObject;
  using QQmlProxyMetaObject::objectDestroyed;
};

//  A QQmlProxyMetaObject that Python can take functions over in. Every QQmlProxyMetaObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQQmlProxyMetaObjectCall0)(const void *, QObject *, int, int, void **, int *);
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void * (*CuteQQmlProxyMetaObjectCall1)(const void *, QObject *, int *);
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void (*CuteQQmlProxyMetaObjectCall2)(const void *, QObject *, int *);
class CuteQQmlProxyMetaObject : public QQmlProxyMetaObject {
public:
  using QQmlProxyMetaObject::QQmlProxyMetaObject;
  CuteQQmlProxyMetaObject(const QQmlProxyMetaObject & other) : QQmlProxyMetaObject(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData8metaCallEP7QObjectN11QMetaObject4CallEiPPv")) {
      taken[0] = call;
      return true;
    }
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject")) {
      taken[1] = call;
      return true;
    }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  int QQmlProxyMetaObject::metaCall(QObject *o, QMetaObject::Call _c,
  //      int _id, void **_a)
  int metaCall(
      QObject *o,
      QMetaObject::Call _c,
      int _id,
      void **_a) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlProxyMetaObjectCall0 cuteCall = reinterpret_cast<CuteQQmlProxyMetaObjectCall0>(taken[0]);
      int cuteGiven = cuteCall(this, o, static_cast<int>(_c), _id, _a, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlProxyMetaObject::metaCall(o, _c, _id, _a);
  }

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
  //  QMetaObject *QQmlProxyMetaObject::toDynamicMetaObject(QObject *a0)
  QMetaObject *toDynamicMetaObject(QObject *a0) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlProxyMetaObjectCall1 cuteCall = reinterpret_cast<CuteQQmlProxyMetaObjectCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QMetaObject *>(cuteGiven);
    }
    return QQmlProxyMetaObject::toDynamicMetaObject(a0);
  }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

  //  void QQmlProxyMetaObject::objectDestroyed(QObject *object)
  void objectDestroyed(QObject *object) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlProxyMetaObjectCall2 cuteCall = reinterpret_cast<CuteQQmlProxyMetaObjectCall2>(taken[2]);
      cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlProxyMetaObject::objectDestroyed(object);
  }
};

//  QQmlProxyMetaObject::QQmlProxyMetaObject(QObject *a0, const
//      QList<ProxyData> *a1)
extern "C" Q_DECL_EXPORT
QQmlProxyMetaObject *ritual_ZN19QQmlProxyMetaObjectC1EP7QObjectPK5QListINS_9ProxyDataEE(
    QObject *a0,
    const QList<QQmlProxyMetaObject::ProxyData> *a1) {
  return new CuteQQmlProxyMetaObject(a0, a1);
}

//  QQmlProxyMetaObject::~QQmlProxyMetaObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProxyMetaObjectD1Ev(QQmlProxyMetaObject *self) {
  delete self;
}

//  int QQmlProxyMetaObject::extensionObjectId(int id)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQmlProxyMetaObject17extensionObjectIdEi(int id) {
  return QQmlProxyMetaObject::extensionObjectId(id);
}

//  int QQmlProxyMetaObject::metaCall(QObject *o, QMetaObject::Call _c, int
//      _id, void **_a)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQmlProxyMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlProxyMetaObject *self,
    QObject *o,
    QMetaObject::Call _c,
    int _id,
    void **_a) {
  return self->metaCall(o, _c, _id, _a);
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QQmlProxyMetaObject::toDynamicMetaObject(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN19QQmlProxyMetaObject19toDynamicMetaObjectEP7QObject(
    QQmlProxyMetaObject *self,
    QObject *a0) {
  return self->toDynamicMetaObject(a0);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  void QQmlProxyMetaObject::objectDestroyed(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlProxyMetaObject15objectDestroyedEP7QObject(
    QQmlProxyMetaObject *self,
    QObject *object) {
  self->objectDestroyed(object);
}

//  QObject *QQmlProxyMetaObject::getProxy(int index)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN19QQmlProxyMetaObject8getProxyEi(
    QQmlProxyMetaObject *self,
    int index) {
  return self->getProxy(index);
}

//  a Python function taken by a CuteQQmlProxyMetaObject, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlProxyMetaObject(
    QQmlProxyMetaObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlProxyMetaObject *>(self)->take(key, call);
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QQmlProxyMetaObject::toDynamicMetaObject(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_own_ZN19QQmlProxyMetaObject19toDynamicMetaObjectEP7QObject(
    QQmlProxyMetaObject *self,
    QObject *a0) {
  return static_cast<OwnQQmlProxyMetaObject *>(self)->OwnQQmlProxyMetaObject::toDynamicMetaObject(
      a0);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  void QQmlProxyMetaObject::objectDestroyed(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQmlProxyMetaObject15objectDestroyedEP7QObject(
    QQmlProxyMetaObject *self,
    QObject *object) {
  static_cast<OwnQQmlProxyMetaObject *>(self)->OwnQQmlProxyMetaObject::objectDestroyed(
      object);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlProxyMetaObject::QQmlProxyMetaObject(const QQmlProxyMetaObject
//      &other)
extern "C" Q_DECL_EXPORT
QQmlProxyMetaObject *ritual_ZN19QQmlProxyMetaObjectC1ERKS_(
    const QQmlProxyMetaObject *other) {
  return new CuteQQmlProxyMetaObject(*other);
}

//  reads the data member const QList<ProxyData> *
//      QQmlProxyMetaObject::metaObjects
extern "C" Q_DECL_EXPORT
const QList<QQmlProxyMetaObject::ProxyData> *ritual_get_19QQmlProxyMetaObject11metaObjects(
    QQmlProxyMetaObject *self) {
  return self->metaObjects;
}

//  writes the data member const QList<ProxyData> *
//      QQmlProxyMetaObject::metaObjects
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject11metaObjects(
    QQmlProxyMetaObject *self,
    const QList<QQmlProxyMetaObject::ProxyData> *value) {
  self->metaObjects = value;
}

//  reads the data member QObject ** QQmlProxyMetaObject::proxies
extern "C" Q_DECL_EXPORT
QObject **ritual_get_19QQmlProxyMetaObject7proxies(
    QQmlProxyMetaObject *self) {
  return self->proxies;
}

//  writes the data member QObject ** QQmlProxyMetaObject::proxies
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject7proxies(
    QQmlProxyMetaObject *self,
    QObject **value) {
  self->proxies = value;
}

//  reads the data member QDynamicMetaObjectData *
//      QQmlProxyMetaObject::parent
extern "C" Q_DECL_EXPORT
QDynamicMetaObjectData *ritual_get_19QQmlProxyMetaObject6parent(
    QQmlProxyMetaObject *self) {
  return self->parent;
}

//  writes the data member QDynamicMetaObjectData *
//      QQmlProxyMetaObject::parent
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject6parent(
    QQmlProxyMetaObject *self,
    QDynamicMetaObjectData *value) {
  self->parent = value;
}

//  reads the data member QMetaObject * QQmlProxyMetaObject::metaObject
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_get_19QQmlProxyMetaObject10metaObject(
    QQmlProxyMetaObject *self) {
  return self->metaObject;
}

//  writes the data member QMetaObject * QQmlProxyMetaObject::metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject10metaObject(
    QQmlProxyMetaObject *self,
    QMetaObject *value) {
  self->metaObject = value;
}

//  reads the data member QObject * QQmlProxyMetaObject::object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_19QQmlProxyMetaObject6object(QQmlProxyMetaObject *self) {
  return self->object;
}

//  writes the data member QObject * QQmlProxyMetaObject::object
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlProxyMetaObject6object(
    QQmlProxyMetaObject *self,
    QObject *value) {
  self->object = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  int QQmlProxyMetaObject::metaCall(QObject *o, QMetaObject::Call _c, int
//      _id, void **_a)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN19QQmlProxyMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlProxyMetaObject *self,
    QObject *o,
    QMetaObject::Call _c,
    int _id,
    void **_a) {
  return static_cast<OwnQQmlProxyMetaObject *>(self)->OwnQQmlProxyMetaObject::metaCall(
      o,
      _c,
      _id,
      _a);
}

//  the QMetaType of QQmlProxyMetaObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlProxyMetaObject() {
  return new QMetaType(QMetaType::fromType<QQmlProxyMetaObject>());
}
