//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QQmlValueType that Python can take functions over in. Every QQmlValueType
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void * (*CuteQQmlValueTypeCall0)(const void *, QObject *, int *);
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void (*CuteQQmlValueTypeCall1)(const void *, QObject *, int *);
class CuteQQmlValueType : public QQmlValueType {
public:
  using QQmlValueType::QQmlValueType;
  CuteQQmlValueType(const QQmlValueType & other) : QQmlValueType(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject")) {
      taken[0] = call;
      return true;
    }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
  //  QMetaObject *QQmlValueType::toDynamicMetaObject(QObject *a0)
  QMetaObject *toDynamicMetaObject(QObject *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlValueTypeCall0 call = reinterpret_cast<CuteQQmlValueTypeCall0>(taken[0]);
      void * given = call(this, a0, &handled);
      if (handled) return static_cast<QMetaObject *>(given);
    }
    return QQmlValueType::toDynamicMetaObject(a0);
  }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

  //  void QQmlValueType::objectDestroyed(QObject *a0)
  void objectDestroyed(QObject *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlValueTypeCall1 call = reinterpret_cast<CuteQQmlValueTypeCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQmlValueType::objectDestroyed(a0);
  }
};

//  QQmlValueType::QQmlValueType()
extern "C" Q_DECL_EXPORT
QQmlValueType *ritual_ZN13QQmlValueTypeC1Ev() {
  return new CuteQQmlValueType();
}

//  QQmlValueType::QQmlValueType(QMetaType type, const QMetaObject
//      *staticMetaObject)
extern "C" Q_DECL_EXPORT
QQmlValueType *ritual_ZN13QQmlValueTypeC1E9QMetaTypePK11QMetaObject(
    const QMetaType *type,
    const QMetaObject *staticMetaObject) {
  return new CuteQQmlValueType(*type, staticMetaObject);
}

//  QQmlValueType::~QQmlValueType()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlValueTypeD1Ev(QQmlValueType *self) {
  delete self;
}

//  void *QQmlValueType::create() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK13QQmlValueType6createEv(const QQmlValueType *self) {
  return self->create();
}

//  void QQmlValueType::destroy(void *gadgetPtr) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QQmlValueType7destroyEPv(
    const QQmlValueType *self,
    void *gadgetPtr) {
  self->destroy(gadgetPtr);
}

//  void QQmlValueType::construct(void *gadgetPtr, const void *copy) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QQmlValueType9constructEPvPKv(
    const QQmlValueType *self,
    void *gadgetPtr,
    const void *copy) {
  self->construct(gadgetPtr, copy);
}

//  void QQmlValueType::destruct(void *gadgetPtr) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QQmlValueType8destructEPv(
    const QQmlValueType *self,
    void *gadgetPtr) {
  self->destruct(gadgetPtr);
}

//  QMetaType QQmlValueType::metaType() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK13QQmlValueType8metaTypeEv(const QQmlValueType *self) {
  return new QMetaType(self->metaType());
}

//  const QMetaObject *QQmlValueType::staticMetaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QQmlValueType16staticMetaObjectEv(
    const QQmlValueType *self) {
  return self->staticMetaObject();
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QQmlValueType::toDynamicMetaObject(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN13QQmlValueType19toDynamicMetaObjectEP7QObject(
    QQmlValueType *self,
    QObject *a0) {
  return self->toDynamicMetaObject(a0);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  void QQmlValueType::objectDestroyed(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlValueType15objectDestroyedEP7QObject(
    QQmlValueType *self,
    QObject *a0) {
  self->objectDestroyed(a0);
}

//  int QQmlValueType::metaCall(QObject *obj, QMetaObject::Call type, int
//      _id, void **argv)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QQmlValueType8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlValueType *self,
    QObject *obj,
    QMetaObject::Call type,
    int _id,
    void **argv) {
  return self->metaCall(obj, type, _id, argv);
}

//  a Python function taken by a CuteQQmlValueType, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlValueType(
    QQmlValueType *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlValueType *>(self)->take(key, call);
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QQmlValueType::toDynamicMetaObject(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_own_ZN13QQmlValueType19toDynamicMetaObjectEP7QObject(
    QQmlValueType *self,
    QObject *a0) {
  return self->QQmlValueType::toDynamicMetaObject(a0);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  void QQmlValueType::objectDestroyed(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QQmlValueType15objectDestroyedEP7QObject(
    QQmlValueType *self,
    QObject *a0) {
  self->QQmlValueType::objectDestroyed(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlValueType::QQmlValueType(const QQmlValueType &other)
extern "C" Q_DECL_EXPORT
QQmlValueType *ritual_ZN13QQmlValueTypeC1ERKS_(const QQmlValueType *other) {
  return new CuteQQmlValueType(*other);
}

//  reads the data member QMetaType QQmlValueType::m_metaType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_13QQmlValueType10m_metaType(QQmlValueType *self) {
  return &self->m_metaType;
}

//  writes the data member QMetaType QQmlValueType::m_metaType
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlValueType10m_metaType(
    QQmlValueType *self,
    const QMetaType *value) {
  self->m_metaType = *value;
}

//  reads the data member const QMetaObject *
//      QQmlValueType::m_staticMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_13QQmlValueType18m_staticMetaObject(
    QQmlValueType *self) {
  return self->m_staticMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlValueType::m_staticMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlValueType18m_staticMetaObject(
    QQmlValueType *self,
    const QMetaObject *value) {
  self->m_staticMetaObject = value;
}

//  reads the data member QMetaObject * QQmlValueType::m_dynamicMetaObject
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_get_13QQmlValueType19m_dynamicMetaObject(
    QQmlValueType *self) {
  return self->m_dynamicMetaObject;
}

//  writes the data member QMetaObject * QQmlValueType::m_dynamicMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlValueType19m_dynamicMetaObject(
    QQmlValueType *self,
    QMetaObject *value) {
  self->m_dynamicMetaObject = value;
}

//  Added by hand on 2026-11-30: the rituals of QHash<int, QQmlValueType *>,
//  which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QQmlValueType *>: QHash<int, QQmlValueType *>()
extern "C" Q_DECL_EXPORT
QHash<int, QQmlValueType *> *ritual_map_make_QHash_int_QQmlValueType_ptr() {
  return new QHash<int, QQmlValueType *>();
}

//  QHash<int, QQmlValueType *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QQmlValueType_ptr(
    QHash<int, QQmlValueType *> *self,
    int key,
    QQmlValueType *value) {
  self->insert(key, value);
}

//  QHash<int, QQmlValueType *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QQmlValueType_ptr(
    const QHash<int, QQmlValueType *> *self) {
  return self->size();
}

//  QHash<int, QQmlValueType *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QQmlValueType_ptr(
    const QHash<int, QQmlValueType *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QQmlValueType *>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlValueType *ritual_map_value_QHash_int_QQmlValueType_ptr(
    const QHash<int, QQmlValueType *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, QQmlValueType *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QQmlValueType_ptr(
    const QHash<int, QQmlValueType *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QQmlValueType *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlValueType *ritual_map_get_QHash_int_QQmlValueType_ptr(
    const QHash<int, QQmlValueType *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, QQmlValueType *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QQmlValueType_ptr(QHash<int, QQmlValueType *> *self) {
  delete self;
}
