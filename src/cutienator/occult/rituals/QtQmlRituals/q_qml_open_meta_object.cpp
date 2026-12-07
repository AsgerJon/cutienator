//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlopenmetaobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlopenmetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  Only a class built on QQmlOpenMetaObject may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlOpenMetaObject : QQmlOpenMetaObject {
  using QQmlOpenMetaObject::metaCall;
  using QQmlOpenMetaObject::createProperty;
  using QQmlOpenMetaObject::propertyRead;
  using QQmlOpenMetaObject::propertyWrite;
  using QQmlOpenMetaObject::propertyWriteValue;
  using QQmlOpenMetaObject::propertyWritten;
  using QQmlOpenMetaObject::propertyCreated;
};

//  A QQmlOpenMetaObject that Python can take functions over in. Every QQmlOpenMetaObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QVariant * (*CuteQQmlOpenMetaObjectCall0)(const void *, int, int *);
typedef int (*CuteQQmlOpenMetaObjectCall1)(const void *, QObject *, int, int, void **, int *);
typedef int (*CuteQQmlOpenMetaObjectCall2)(const void *, const char *, const char *, int *);
typedef void (*CuteQQmlOpenMetaObjectCall3)(const void *, int, int *);
typedef void (*CuteQQmlOpenMetaObjectCall4)(const void *, int, int *);
typedef const QVariant * (*CuteQQmlOpenMetaObjectCall5)(const void *, int, const QVariant *, int *);
typedef void (*CuteQQmlOpenMetaObjectCall6)(const void *, int, int *);
typedef void (*CuteQQmlOpenMetaObjectCall7)(const void *, int, QMetaPropertyBuilder *, int *);
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void * (*CuteQQmlOpenMetaObjectCall8)(const void *, QObject *, int *);
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef int (*CuteQQmlOpenMetaObjectCall9)(const void *, int, int, void **, int *);
typedef void (*CuteQQmlOpenMetaObjectCall10)(const void *, QObject *, int *);
class CuteQQmlOpenMetaObject : public QQmlOpenMetaObject {
public:
  using QQmlOpenMetaObject::QQmlOpenMetaObject;
  CuteQQmlOpenMetaObject(const QQmlOpenMetaObject & other) : QQmlOpenMetaObject(other) {}
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject12initialValueEi")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData8metaCallEP7QObjectN11QMetaObject4CallEiPPv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject12propertyReadEi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject13propertyWriteEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVariant")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject15propertyWrittenEi")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject15propertyCreatedEiR20QMetaPropertyBuilder")) {
      taken[7] = call;
      return true;
    }
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject")) {
      taken[8] = call;
      return true;
    }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
    if (!std::strcmp(key, "_ZN26QAbstractDynamicMetaObject8metaCallEN11QMetaObject4CallEiPPv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject")) {
      taken[10] = call;
      return true;
    }
    return false;
  }

  //  QVariant QQmlOpenMetaObject::initialValue(int a0)
  QVariant initialValue(int a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall0 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall0>(taken[0]);
      const QVariant * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlOpenMetaObject::initialValue(a0);
  }

  //  int QQmlOpenMetaObject::metaCall(QObject *o, QMetaObject::Call _c,
  //      int _id, void **_a)
  int metaCall(
      QObject *o,
      QMetaObject::Call _c,
      int _id,
      void **_a) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall1 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall1>(taken[1]);
      int cuteGiven = cuteCall(this, o, static_cast<int>(_c), _id, _a, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlOpenMetaObject::metaCall(o, _c, _id, _a);
  }

  //  int QQmlOpenMetaObject::createProperty(const char *a0, const char
  //      *a1)
  int createProperty(const char *a0, const char *a1) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall2 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall2>(taken[2]);
      int cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlOpenMetaObject::createProperty(a0, a1);
  }

  //  void QQmlOpenMetaObject::propertyRead(int a0)
  void propertyRead(int a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall3 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyRead(a0);
  }

  //  void QQmlOpenMetaObject::propertyWrite(int a0)
  void propertyWrite(int a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall4 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyWrite(a0);
  }

  //  QVariant QQmlOpenMetaObject::propertyWriteValue(int a0, const
  //      QVariant &a1)
  QVariant propertyWriteValue(int a0, const QVariant &a1) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall5 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlOpenMetaObject::propertyWriteValue(a0, a1);
  }

  //  void QQmlOpenMetaObject::propertyWritten(int a0)
  void propertyWritten(int a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall6 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyWritten(a0);
  }

  //  void QQmlOpenMetaObject::propertyCreated(int a0, QMetaPropertyBuilder
  //      &a1)
  void propertyCreated(int a0, QMetaPropertyBuilder &a1) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall7 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall7>(taken[7]);
      cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyCreated(a0, a1);
  }

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
  //  QMetaObject *QAbstractDynamicMetaObject::toDynamicMetaObject(QObject
  //      *a0)
  QMetaObject *toDynamicMetaObject(QObject *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall8 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QMetaObject *>(cuteGiven);
    }
    return QAbstractDynamicMetaObject::toDynamicMetaObject(a0);
  }
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

  //  int QAbstractDynamicMetaObject::metaCall(QMetaObject::Call a0, int
  //      _id, void **a2)
  int metaCall(QMetaObject::Call a0, int _id, void **a2) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall9 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall9>(taken[9]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), _id, a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractDynamicMetaObject::metaCall(a0, _id, a2);
  }

  //  void QDynamicMetaObjectData::objectDestroyed(QObject *a0)
  void objectDestroyed(QObject *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlOpenMetaObjectCall10 cuteCall = reinterpret_cast<CuteQQmlOpenMetaObjectCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDynamicMetaObjectData::objectDestroyed(a0);
  }
};

//  QQmlOpenMetaObject::QQmlOpenMetaObject(QObject *a0, const QMetaObject
//      *a1)
extern "C" Q_DECL_EXPORT
QQmlOpenMetaObject *ritual_ZN18QQmlOpenMetaObjectC1EP7QObjectPK11QMetaObject(
    QObject *a0,
    const QMetaObject *a1) {
  return new CuteQQmlOpenMetaObject(a0, a1);
}

//  QQmlOpenMetaObject::QQmlOpenMetaObject(QObject *a0, const
//      QQmlRefPointer<QQmlOpenMetaObjectType> &a1)
extern "C" Q_DECL_EXPORT
QQmlOpenMetaObject *ritual_ZN18QQmlOpenMetaObjectC1EP7QObjectRK14QQmlRefPointerI22QQmlOpenMetaObjectTypeE(
    QObject *a0,
    const QQmlRefPointer<QQmlOpenMetaObjectType> *a1) {
  return new CuteQQmlOpenMetaObject(a0, *a1);
}

//  QQmlOpenMetaObject::~QQmlOpenMetaObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObjectD1Ev(QQmlOpenMetaObject *self) {
  delete self;
}

//  QVariant QQmlOpenMetaObject::value(const QByteArray &a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QQmlOpenMetaObject5valueERK10QByteArray(
    const QQmlOpenMetaObject *self,
    const QByteArray *a0) {
  return new QVariant(self->value(*a0));
}

//  bool QQmlOpenMetaObject::setValue(const QByteArray &a0, const QVariant
//      &a1, bool force)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QQmlOpenMetaObject8setValueERK10QByteArrayRK8QVariantb(
    QQmlOpenMetaObject *self,
    const QByteArray *a0,
    const QVariant *a1,
    bool force) {
  return self->setValue(*a0, *a1, force);
}

//  void QQmlOpenMetaObject::setValues(const QHash<QByteArray, QVariant> &a0,
//      bool force)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject9setValuesERK5QHashI10QByteArray8QVariantEb(
    QQmlOpenMetaObject *self,
    const QHash<QByteArray, QVariant> *a0,
    bool force) {
  self->setValues(*a0, force);
}

//  QVariant QQmlOpenMetaObject::value(int a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QQmlOpenMetaObject5valueEi(
    const QQmlOpenMetaObject *self,
    int a0) {
  return new QVariant(self->value(a0));
}

//  void QQmlOpenMetaObject::setValue(int a0, const QVariant &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject8setValueEiRK8QVariant(
    QQmlOpenMetaObject *self,
    int a0,
    const QVariant *a1) {
  self->setValue(a0, *a1);
}

//  QVariant &QQmlOpenMetaObject::valueRef(const QByteArray &a0)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN18QQmlOpenMetaObject8valueRefERK10QByteArray(
    QQmlOpenMetaObject *self,
    const QByteArray *a0) {
  return &(self->valueRef(*a0));
}

//  bool QQmlOpenMetaObject::hasValue(int a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlOpenMetaObject8hasValueEi(
    const QQmlOpenMetaObject *self,
    int a0) {
  return self->hasValue(a0);
}

//  int QQmlOpenMetaObject::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlOpenMetaObject5countEv(const QQmlOpenMetaObject *self) {
  return self->count();
}

//  QByteArray QQmlOpenMetaObject::name(int a0) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QQmlOpenMetaObject4nameEi(
    const QQmlOpenMetaObject *self,
    int a0) {
  return new QByteArray(self->name(a0));
}

//  QObject *QQmlOpenMetaObject::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK18QQmlOpenMetaObject6objectEv(
    const QQmlOpenMetaObject *self) {
  return self->object();
}

//  QVariant QQmlOpenMetaObject::initialValue(int a0)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN18QQmlOpenMetaObject12initialValueEi(
    QQmlOpenMetaObject *self,
    int a0) {
  return new QVariant(self->initialValue(a0));
}

//  void QQmlOpenMetaObject::setCached(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject9setCachedEb(
    QQmlOpenMetaObject *self,
    bool a0) {
  self->setCached(a0);
}

//  bool QQmlOpenMetaObject::autoCreatesProperties() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlOpenMetaObject21autoCreatesPropertiesEv(
    const QQmlOpenMetaObject *self) {
  return self->autoCreatesProperties();
}

//  void QQmlOpenMetaObject::setAutoCreatesProperties(bool autoCreate)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject24setAutoCreatesPropertiesEb(
    QQmlOpenMetaObject *self,
    bool autoCreate) {
  self->setAutoCreatesProperties(autoCreate);
}

//  QQmlOpenMetaObjectType *QQmlOpenMetaObject::type() const
extern "C" Q_DECL_EXPORT
QQmlOpenMetaObjectType *ritual_ZNK18QQmlOpenMetaObject4typeEv(
    const QQmlOpenMetaObject *self) {
  return self->type();
}

//  QDynamicMetaObjectData *QQmlOpenMetaObject::parent() const
extern "C" Q_DECL_EXPORT
QDynamicMetaObjectData *ritual_ZNK18QQmlOpenMetaObject6parentEv(
    const QQmlOpenMetaObject *self) {
  return self->parent();
}

//  void QQmlOpenMetaObject::emitPropertyNotification(const QByteArray
//      &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject24emitPropertyNotificationERK10QByteArray(
    QQmlOpenMetaObject *self,
    const QByteArray *propertyName) {
  self->emitPropertyNotification(*propertyName);
}

//  void QQmlOpenMetaObject::unparent()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject8unparentEv(QQmlOpenMetaObject *self) {
  self->unparent();
}

//  int QQmlOpenMetaObject::metaCall(QObject *o, QMetaObject::Call _c, int
//      _id, void **_a)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQmlOpenMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlOpenMetaObject *self,
    QObject *o,
    QMetaObject::Call _c,
    int _id,
    void **_a) {
  return self->metaCall(o, _c, _id, _a);
}

//  int QQmlOpenMetaObject::createProperty(const char *a0, const char *a1)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQmlOpenMetaObject14createPropertyEPKcS1_(
    QQmlOpenMetaObject *self,
    const char *a0,
    const char *a1) {
  return self->createProperty(a0, a1);
}

//  void QQmlOpenMetaObject::propertyRead(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject12propertyReadEi(
    QQmlOpenMetaObject *self,
    int a0) {
  self->propertyRead(a0);
}

//  void QQmlOpenMetaObject::propertyWrite(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject13propertyWriteEi(
    QQmlOpenMetaObject *self,
    int a0) {
  self->propertyWrite(a0);
}

//  QVariant QQmlOpenMetaObject::propertyWriteValue(int a0, const QVariant
//      &a1)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVariant(
    QQmlOpenMetaObject *self,
    int a0,
    const QVariant *a1) {
  return new QVariant(self->propertyWriteValue(a0, *a1));
}

//  void QQmlOpenMetaObject::propertyWritten(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject15propertyWrittenEi(
    QQmlOpenMetaObject *self,
    int a0) {
  self->propertyWritten(a0);
}

//  void QQmlOpenMetaObject::propertyCreated(int a0, QMetaPropertyBuilder
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlOpenMetaObject15propertyCreatedEiR20QMetaPropertyBuilder(
    QQmlOpenMetaObject *self,
    int a0,
    QMetaPropertyBuilder *a1) {
  self->propertyCreated(a0, *a1);
}

//  bool QQmlOpenMetaObject::checkedSetValue(int index, const QVariant
//      &value, bool force)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QQmlOpenMetaObject15checkedSetValueEiRK8QVariantb(
    QQmlOpenMetaObject *self,
    int index,
    const QVariant *value,
    bool force) {
  return self->checkedSetValue(index, *value, force);
}

//  a Python function taken by a CuteQQmlOpenMetaObject, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlOpenMetaObject(
    QQmlOpenMetaObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlOpenMetaObject *>(self)->take(key, call);
}

//  QVariant QQmlOpenMetaObject::initialValue(int a0)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN18QQmlOpenMetaObject12initialValueEi(
    QQmlOpenMetaObject *self,
    int a0) {
  return new QVariant(self->QQmlOpenMetaObject::initialValue(a0));
}

//  void QQmlOpenMetaObject::propertyRead(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQmlOpenMetaObject12propertyReadEi(
    QQmlOpenMetaObject *self,
    int a0) {
  static_cast<OwnQQmlOpenMetaObject *>(self)->OwnQQmlOpenMetaObject::propertyRead(
      a0);
}

//  void QQmlOpenMetaObject::propertyWrite(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQmlOpenMetaObject13propertyWriteEi(
    QQmlOpenMetaObject *self,
    int a0) {
  static_cast<OwnQQmlOpenMetaObject *>(self)->OwnQQmlOpenMetaObject::propertyWrite(
      a0);
}

//  QVariant QQmlOpenMetaObject::propertyWriteValue(int a0, const QVariant
//      &a1)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVariant(
    QQmlOpenMetaObject *self,
    int a0,
    const QVariant *a1) {
  return new QVariant(
      static_cast<OwnQQmlOpenMetaObject *>(self)->OwnQQmlOpenMetaObject::propertyWriteValue(
          a0,
          *a1));
}

//  void QQmlOpenMetaObject::propertyWritten(int a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQmlOpenMetaObject15propertyWrittenEi(
    QQmlOpenMetaObject *self,
    int a0) {
  static_cast<OwnQQmlOpenMetaObject *>(self)->OwnQQmlOpenMetaObject::propertyWritten(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlOpenMetaObject::QQmlOpenMetaObject(const QQmlOpenMetaObject &other)
extern "C" Q_DECL_EXPORT
QQmlOpenMetaObject *ritual_ZN18QQmlOpenMetaObjectC1ERKS_(
    const QQmlOpenMetaObject *other) {
  return new CuteQQmlOpenMetaObject(*other);
}

//  reads the data member QQmlOpenMetaObjectPrivate * QQmlOpenMetaObject::d
extern "C" Q_DECL_EXPORT
QQmlOpenMetaObjectPrivate *ritual_get_18QQmlOpenMetaObject1d(
    QQmlOpenMetaObject *self) {
  return self->d;
}

//  writes the data member QQmlOpenMetaObjectPrivate * QQmlOpenMetaObject::d
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlOpenMetaObject1d(
    QQmlOpenMetaObject *self,
    QQmlOpenMetaObjectPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQmlOpenMetaObject::propertyCreated(int a0, QMetaPropertyBuilder
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQmlOpenMetaObject15propertyCreatedEiR20QMetaPropertyBuilder(
    QQmlOpenMetaObject *self,
    int a0,
    QMetaPropertyBuilder *a1) {
  static_cast<OwnQQmlOpenMetaObject *>(self)->OwnQQmlOpenMetaObject::propertyCreated(
      a0,
      *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  int QQmlOpenMetaObject::metaCall(QObject *o, QMetaObject::Call _c, int
//      _id, void **_a)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN18QQmlOpenMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlOpenMetaObject *self,
    QObject *o,
    QMetaObject::Call _c,
    int _id,
    void **_a) {
  return static_cast<OwnQQmlOpenMetaObject *>(self)->OwnQQmlOpenMetaObject::metaCall(
      o,
      _c,
      _id,
      _a);
}

//  int QQmlOpenMetaObject::createProperty(const char *a0, const char *a1)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN18QQmlOpenMetaObject14createPropertyEPKcS1_(
    QQmlOpenMetaObject *self,
    const char *a0,
    const char *a1) {
  return static_cast<OwnQQmlOpenMetaObject *>(self)->OwnQQmlOpenMetaObject::createProperty(
      a0,
      a1);
}

//  the QMetaType of QQmlOpenMetaObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlOpenMetaObject() {
  return new QMetaType(QMetaType::fromType<QQmlOpenMetaObject>());
}
