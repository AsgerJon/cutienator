//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QAbstractDynamicMetaObject that Python can take functions over in. Every QAbstractDynamicMetaObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void * (*CuteQAbstractDynamicMetaObjectCall0)(const void *, QObject *, int *);
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef int (*CuteQAbstractDynamicMetaObjectCall1)(const void *, const char *, const char *, int *);
typedef int (*CuteQAbstractDynamicMetaObjectCall2)(const void *, QObject *, int, int, void **, int *);
typedef int (*CuteQAbstractDynamicMetaObjectCall3)(const void *, int, int, void **, int *);
typedef void (*CuteQAbstractDynamicMetaObjectCall4)(const void *, QObject *, int *);
class CuteQAbstractDynamicMetaObject : public QAbstractDynamicMetaObject {
public:
  using QAbstractDynamicMetaObject::QAbstractDynamicMetaObject;
  CuteQAbstractDynamicMetaObject(const QAbstractDynamicMetaObject & other) : QAbstractDynamicMetaObject(other) {}
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject")) {
      taken[0] = call;
      return true;
    }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData8metaCallEP7QObjectN11QMetaObject4CallEiPPv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QAbstractDynamicMetaObject8metaCallEN11QMetaObject4CallEiPPv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
  //  QMetaObject *QAbstractDynamicMetaObject::toDynamicMetaObject(QObject
  //      *a0)
  QMetaObject *toDynamicMetaObject(QObject *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractDynamicMetaObjectCall0 cuteCall = reinterpret_cast<CuteQAbstractDynamicMetaObjectCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QMetaObject *>(cuteGiven);
    }
    return QAbstractDynamicMetaObject::toDynamicMetaObject(a0);
  }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

  //  int QAbstractDynamicMetaObject::createProperty(const char *a0, const
  //      char *a1)
  int createProperty(const char *a0, const char *a1) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractDynamicMetaObjectCall1 cuteCall = reinterpret_cast<CuteQAbstractDynamicMetaObjectCall1>(taken[1]);
      int cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractDynamicMetaObject::createProperty(a0, a1);
  }

  //  int QAbstractDynamicMetaObject::metaCall(QObject *a0,
  //      QMetaObject::Call c, int _id, void **a)
  int metaCall(
      QObject *a0,
      QMetaObject::Call c,
      int _id,
      void **a) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractDynamicMetaObjectCall2 cuteCall = reinterpret_cast<CuteQAbstractDynamicMetaObjectCall2>(taken[2]);
      int cuteGiven = cuteCall(this, a0, static_cast<int>(c), _id, a, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractDynamicMetaObject::metaCall(a0, c, _id, a);
  }

  //  int QAbstractDynamicMetaObject::metaCall(QMetaObject::Call a0, int
  //      _id, void **a2)
  int metaCall(QMetaObject::Call a0, int _id, void **a2) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractDynamicMetaObjectCall3 cuteCall = reinterpret_cast<CuteQAbstractDynamicMetaObjectCall3>(taken[3]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), _id, a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractDynamicMetaObject::metaCall(a0, _id, a2);
  }

  //  void QDynamicMetaObjectData::objectDestroyed(QObject *a0)
  void objectDestroyed(QObject *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractDynamicMetaObjectCall4 cuteCall = reinterpret_cast<CuteQAbstractDynamicMetaObjectCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDynamicMetaObjectData::objectDestroyed(a0);
  }
};

//  QAbstractDynamicMetaObject::~QAbstractDynamicMetaObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractDynamicMetaObjectD1Ev(
    QAbstractDynamicMetaObject *self) {
  delete self;
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QAbstractDynamicMetaObject::toDynamicMetaObject(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN26QAbstractDynamicMetaObject19toDynamicMetaObjectEP7QObject(
    QAbstractDynamicMetaObject *self,
    QObject *a0) {
  return self->toDynamicMetaObject(a0);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  int QAbstractDynamicMetaObject::createProperty(const char *a0, const char
//      *a1)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_(
    QAbstractDynamicMetaObject *self,
    const char *a0,
    const char *a1) {
  return self->createProperty(a0, a1);
}

//  int QAbstractDynamicMetaObject::metaCall(QObject *a0, QMetaObject::Call
//      c, int _id, void **a)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QAbstractDynamicMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QAbstractDynamicMetaObject *self,
    QObject *a0,
    QMetaObject::Call c,
    int _id,
    void **a) {
  return self->metaCall(a0, c, _id, a);
}

//  int QAbstractDynamicMetaObject::metaCall(QMetaObject::Call a0, int _id,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QAbstractDynamicMetaObject8metaCallEN11QMetaObject4CallEiPPv(
    QAbstractDynamicMetaObject *self,
    QMetaObject::Call a0,
    int _id,
    void **a2) {
  return self->metaCall(a0, _id, a2);
}

//  QAbstractDynamicMetaObject as the QMetaObject it is built on
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_cast_QAbstractDynamicMetaObject_QMetaObject(
    QAbstractDynamicMetaObject *self) {
  return static_cast<QMetaObject *>(self);
}

//  a Python function taken by a CuteQAbstractDynamicMetaObject, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractDynamicMetaObject(
    QAbstractDynamicMetaObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractDynamicMetaObject *>(self)->take(key, call);
}

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *QAbstractDynamicMetaObject::toDynamicMetaObject(QObject *a0)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_own_ZN26QAbstractDynamicMetaObject19toDynamicMetaObjectEP7QObject(
    QAbstractDynamicMetaObject *self,
    QObject *a0) {
  return self->QAbstractDynamicMetaObject::toDynamicMetaObject(a0);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractDynamicMetaObject::QAbstractDynamicMetaObject()
extern "C" Q_DECL_EXPORT
QAbstractDynamicMetaObject *ritual_ZN26QAbstractDynamicMetaObjectC1Ev() {
  return new CuteQAbstractDynamicMetaObject();
}

//  QAbstractDynamicMetaObject::QAbstractDynamicMetaObject(const
//      QAbstractDynamicMetaObject &other)
extern "C" Q_DECL_EXPORT
QAbstractDynamicMetaObject *ritual_ZN26QAbstractDynamicMetaObjectC1ERKS_(
    const QAbstractDynamicMetaObject *other) {
  return new CuteQAbstractDynamicMetaObject(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  int QAbstractDynamicMetaObject::createProperty(const char *a0, const char
//      *a1)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_(
    QAbstractDynamicMetaObject *self,
    const char *a0,
    const char *a1) {
  return self->QAbstractDynamicMetaObject::createProperty(a0, a1);
}

//  int QAbstractDynamicMetaObject::metaCall(QObject *a0, QMetaObject::Call
//      c, int _id, void **a)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN26QAbstractDynamicMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QAbstractDynamicMetaObject *self,
    QObject *a0,
    QMetaObject::Call c,
    int _id,
    void **a) {
  return self->QAbstractDynamicMetaObject::metaCall(a0, c, _id, a);
}

//  int QAbstractDynamicMetaObject::metaCall(QMetaObject::Call a0, int _id,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN26QAbstractDynamicMetaObject8metaCallEN11QMetaObject4CallEiPPv(
    QAbstractDynamicMetaObject *self,
    QMetaObject::Call a0,
    int _id,
    void **a2) {
  return self->QAbstractDynamicMetaObject::metaCall(a0, _id, a2);
}

//  the QMetaType of QAbstractDynamicMetaObject, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractDynamicMetaObject() {
  return new QMetaType(QMetaType::fromType<QAbstractDynamicMetaObject>());
}
