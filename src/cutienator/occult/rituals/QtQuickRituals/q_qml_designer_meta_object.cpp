//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qqmldesignermetaobject_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_designer)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qqmldesignermetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qqmldesignermetaobject_p.h>
#include <QtCore/QSharedPointer>
#include <QtCore/QMetaProperty>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/QDebug>
#include <QtQml/private/qqmlengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 19, as local:qqmldesignermetaobject.cpp:MetaPropertyData
struct MetaPropertyData {
    inline std::pair<QVariant, bool> &getDataRef(int idx) {
        while (m_data.size() <= idx)
            m_data << std::pair<QVariant, bool>(QVariant(), false);
        return m_data[idx];
    }

    inline QVariant &getData(int idx) {
        std::pair<QVariant, bool> &prop = getDataRef(idx);
        if (!prop.second) {
            prop.first = QVariant();
            prop.second = true;
        }
        return prop.first;
    }

    inline bool hasData(int idx) const {
        if (idx >= m_data.size())
            return false;
        return m_data[idx].second;
    }

    inline int count() { return m_data.size(); }

    QList<std::pair<QVariant, bool> > m_data;
};

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 115, as _ZN22QQmlDesignerMetaObject8setValueEiRK8QVariant
inline void QQmlDesignerMetaObject::setValue(int id, const QVariant &value)
{
    std::pair<QVariant, bool> &prop = m_data->getDataRef(id);
    prop.first = propertyWriteValue(id, value);
    prop.second = true;
    QMetaObject::activate(myObject(), id + type()->signalOffset(), nullptr);
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 123, as _ZN22QQmlDesignerMetaObject18propertyWriteValueEiRK8QVariant
inline QVariant QQmlDesignerMetaObject::propertyWriteValue(int, const QVariant &value)
{
    return value;
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 92, as _ZN22QQmlDesignerMetaObject24createNewDynamicPropertyERK7QString
inline void QQmlDesignerMetaObject::createNewDynamicProperty(const QString &name)
{
    int id = type()->createProperty(name.toUtf8());
    setValue(id, QVariant());
    Q_ASSERT(id >= 0);

    //Updating cache
    cache()->invalidate(this);

    QQmlProperty property(myObject(), name, m_context);
    Q_ASSERT(property.isValid());
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 128, as _ZNK22QQmlDesignerMetaObject23dynamicMetaObjectParentEv
inline QDynamicMetaObjectData *QQmlDesignerMetaObject::dynamicMetaObjectParent() const
{
    return parent();
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 133, as _ZNK22QQmlDesignerMetaObject14propertyOffsetEv
inline int QQmlDesignerMetaObject::propertyOffset() const
{
    return cache()->propertyOffset();
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 231, as _ZNK22QQmlDesignerMetaObject5countEv
inline int QQmlDesignerMetaObject::count() const
{
    return type()->propertyCount();
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 236, as _ZNK22QQmlDesignerMetaObject4nameEi
inline QByteArray QQmlDesignerMetaObject::name(int idx) const
{
    return type()->propertyName(idx);
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 73, as _ZNK22QQmlDesignerMetaObject5cacheEv
inline QQmlPropertyCache::Ptr QQmlDesignerMetaObject::cache() const
{
    return type()->cache();
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 138, as _ZN22QQmlDesignerMetaObject12openMetaCallEP7QObjectN11QMetaObject4CallEiPPv
inline int QQmlDesignerMetaObject::openMetaCall(QObject *o, QMetaObject::Call call, int id, void **a)
{
    if ((call == QMetaObject::ReadProperty || call == QMetaObject::WriteProperty)
            && id >= type()->propertyOffset()) {
        int propId = id - type()->propertyOffset();
        if (call == QMetaObject::ReadProperty) {
            //propertyRead(propId);
            *reinterpret_cast<QVariant *>(a[0]) = m_data->getData(propId);
        } else if (call == QMetaObject::WriteProperty) {
            if (propId <= m_data->count() || m_data->m_data[propId].first != *reinterpret_cast<QVariant *>(a[0]))  {
                //propertyWrite(propId);
                std::pair<QVariant, bool> &prop = m_data->getDataRef(propId);
                prop.first = propertyWriteValue(propId, *reinterpret_cast<QVariant *>(a[0]));
                prop.second = true;
                //propertyWritten(propId);
                activate(myObject(), type()->signalOffset() + propId, nullptr);
            }
        }
        return -1;
    } else {
        QDynamicMetaObjectData *dynamicParent = dynamicMetaObjectParent();
        if (dynamicParent)
            return dynamicParent->metaCall(o, call, id, a);
        else
            return myObject()->qt_metacall(call, id, a);
    }
}

//  from ../qtdeclarative/src/quick/designer/qqmldesignermetaobject.cpp, line 105, as _ZN22QQmlDesignerMetaObject14createPropertyEPKcS1_
inline int QQmlDesignerMetaObject::createProperty(const char *name, const char *passAlong)
{
    int ret = QQmlOpenMetaObject::createProperty(name, passAlong);
    if (ret != -1) {
        // compare createNewDynamicProperty
        cache()->invalidate(this);
    }
    return ret;
}
//  -----------------------------------------------------------------------

//  Only a class built on QQmlDesignerMetaObject may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlDesignerMetaObject : QQmlDesignerMetaObject {
  using QQmlDesignerMetaObject::createProperty;
  using QQmlDesignerMetaObject::propertyWriteValue;
};

//  A QQmlDesignerMetaObject that Python can take functions over in. Every QQmlDesignerMetaObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQQmlDesignerMetaObjectCall0)(const void *, const char *, const char *, int *);
typedef int (*CuteQQmlDesignerMetaObjectCall1)(const void *, QObject *, int, int, void **, int *);
typedef const QVariant * (*CuteQQmlDesignerMetaObjectCall2)(const void *, int, const QVariant *, int *);
typedef const QVariant * (*CuteQQmlDesignerMetaObjectCall3)(const void *, int, int *);
typedef void (*CuteQQmlDesignerMetaObjectCall4)(const void *, int, int *);
typedef void (*CuteQQmlDesignerMetaObjectCall5)(const void *, int, int *);
typedef void (*CuteQQmlDesignerMetaObjectCall6)(const void *, int, int *);
typedef void (*CuteQQmlDesignerMetaObjectCall7)(const void *, int, QMetaPropertyBuilder *, int *);
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef void * (*CuteQQmlDesignerMetaObjectCall8)(const void *, QObject *, int *);
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
typedef int (*CuteQQmlDesignerMetaObjectCall9)(const void *, int, int, void **, int *);
typedef void (*CuteQQmlDesignerMetaObjectCall10)(const void *, QObject *, int *);
class CuteQQmlDesignerMetaObject : public QQmlDesignerMetaObject {
public:
  using QQmlDesignerMetaObject::QQmlDesignerMetaObject;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData8metaCallEP7QObjectN11QMetaObject4CallEiPPv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVariant")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject12initialValueEi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject12propertyReadEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject13propertyWriteEi")) {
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

  //  int QQmlDesignerMetaObject::createProperty(const char *name, const
  //      char *passAlong)
  int createProperty(const char *name, const char *passAlong) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall0 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall0>(taken[0]);
      int cuteGiven = cuteCall(this, name, passAlong, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlDesignerMetaObject::createProperty(name, passAlong);
  }

  //  int QQmlDesignerMetaObject::metaCall(QObject *o, QMetaObject::Call
  //      _c, int _id, void **_a)
  int metaCall(
      QObject *o,
      QMetaObject::Call _c,
      int _id,
      void **_a) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall1 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall1>(taken[1]);
      int cuteGiven = cuteCall(this, o, static_cast<int>(_c), _id, _a, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlDesignerMetaObject::metaCall(o, _c, _id, _a);
  }

  //  QVariant QQmlDesignerMetaObject::propertyWriteValue(int a0, const
  //      QVariant &a1)
  QVariant propertyWriteValue(int a0, const QVariant &a1) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall2 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlDesignerMetaObject::propertyWriteValue(a0, a1);
  }

  //  QVariant QQmlOpenMetaObject::initialValue(int a0)
  QVariant initialValue(int a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall3 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlOpenMetaObject::initialValue(a0);
  }

  //  void QQmlOpenMetaObject::propertyRead(int a0)
  void propertyRead(int a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall4 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyRead(a0);
  }

  //  void QQmlOpenMetaObject::propertyWrite(int a0)
  void propertyWrite(int a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall5 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyWrite(a0);
  }

  //  void QQmlOpenMetaObject::propertyWritten(int a0)
  void propertyWritten(int a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall6 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall6>(taken[6]);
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
      CuteQQmlDesignerMetaObjectCall7 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall7>(taken[7]);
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
      CuteQQmlDesignerMetaObjectCall8 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall8>(taken[8]);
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
      CuteQQmlDesignerMetaObjectCall9 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall9>(taken[9]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), _id, a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractDynamicMetaObject::metaCall(a0, _id, a2);
  }

  //  void QDynamicMetaObjectData::objectDestroyed(QObject *a0)
  void objectDestroyed(QObject *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlDesignerMetaObjectCall10 cuteCall = reinterpret_cast<CuteQQmlDesignerMetaObjectCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDynamicMetaObjectData::objectDestroyed(a0);
  }
};

//  void QQmlDesignerMetaObject::createNewDynamicProperty(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlDesignerMetaObject24createNewDynamicPropertyERK7QString(
    QQmlDesignerMetaObject *self,
    const QString *name) {
  self->createNewDynamicProperty(*name);
}

//  int QQmlDesignerMetaObject::createProperty(const char *name, const char
//      *passAlong)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQmlDesignerMetaObject14createPropertyEPKcS1_(
    QQmlDesignerMetaObject *self,
    const char *name,
    const char *passAlong) {
  return self->createProperty(name, passAlong);
}

//  int QQmlDesignerMetaObject::metaCall(QObject *o, QMetaObject::Call _c,
//      int _id, void **_a)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQmlDesignerMetaObject8metaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlDesignerMetaObject *self,
    QObject *o,
    QMetaObject::Call _c,
    int _id,
    void **_a) {
  return self->metaCall(o, _c, _id, _a);
}

//  QVariant QQmlDesignerMetaObject::propertyWriteValue(int a0, const
//      QVariant &a1)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN22QQmlDesignerMetaObject18propertyWriteValueEiRK8QVariant(
    QQmlDesignerMetaObject *self,
    int a0,
    const QVariant *a1) {
  return new QVariant(self->propertyWriteValue(a0, *a1));
}

//  QObject *QQmlDesignerMetaObject::myObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK22QQmlDesignerMetaObject8myObjectEv(
    const QQmlDesignerMetaObject *self) {
  return self->myObject();
}

//  QDynamicMetaObjectData *QQmlDesignerMetaObject::dynamicMetaObjectParent()
//      const
extern "C" Q_DECL_EXPORT
QDynamicMetaObjectData *ritual_ZNK22QQmlDesignerMetaObject23dynamicMetaObjectParentEv(
    const QQmlDesignerMetaObject *self) {
  return self->dynamicMetaObjectParent();
}

//  int QQmlDesignerMetaObject::propertyOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQmlDesignerMetaObject14propertyOffsetEv(
    const QQmlDesignerMetaObject *self) {
  return self->propertyOffset();
}

//  int QQmlDesignerMetaObject::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQmlDesignerMetaObject5countEv(
    const QQmlDesignerMetaObject *self) {
  return self->count();
}

//  QByteArray QQmlDesignerMetaObject::name(int a0) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK22QQmlDesignerMetaObject4nameEi(
    const QQmlDesignerMetaObject *self,
    int a0) {
  return new QByteArray(self->name(a0));
}

//  QQmlPropertyCache::Ptr QQmlDesignerMetaObject::cache() const
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::Ptr *ritual_ZNK22QQmlDesignerMetaObject5cacheEv(
    const QQmlDesignerMetaObject *self) {
  return new QQmlPropertyCache::Ptr(self->cache());
}

//  a Python function taken by a CuteQQmlDesignerMetaObject, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlDesignerMetaObject(
    QQmlDesignerMetaObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlDesignerMetaObject *>(self)->take(key, call);
}

//  QVariant QQmlDesignerMetaObject::propertyWriteValue(int a0, const
//      QVariant &a1)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN22QQmlDesignerMetaObject18propertyWriteValueEiRK8QVariant(
    QQmlDesignerMetaObject *self,
    int a0,
    const QVariant *a1) {
  return new QVariant(
      static_cast<OwnQQmlDesignerMetaObject *>(self)->OwnQQmlDesignerMetaObject::propertyWriteValue(
          a0,
          *a1));
}

//  a QQmlPropertyCache::Ptr a ritual of QQmlDesignerMetaObject gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlDesignerMetaObject__QQmlPropertyCache_Ptr(
    QQmlPropertyCache::Ptr *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_designer)

//  int QQmlDesignerMetaObject::openMetaCall(QObject *o, QMetaObject::Call
//      _c, int _id, void **_a)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQmlDesignerMetaObject12openMetaCallEP7QObjectN11QMetaObject4CallEiPPv(
    QQmlDesignerMetaObject *self,
    QObject *o,
    QMetaObject::Call _c,
    int _id,
    void **_a) {
  return self->openMetaCall(o, _c, _id, _a);
}

//  void QQmlDesignerMetaObject::setValue(int id, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlDesignerMetaObject8setValueEiRK8QVariant(
    QQmlDesignerMetaObject *self,
    int id,
    const QVariant *value) {
  self->setValue(id, *value);
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQml/QtQml>
#include <QtQml/qqmlcontext.h>

#if QT_CONFIG(quick_designer)

//  reads the data member QPointer<QQmlContext>
//      QQmlDesignerMetaObject::m_context
extern "C" Q_DECL_EXPORT
QQmlContext *ritual_get_22QQmlDesignerMetaObject9m_context(
    QQmlDesignerMetaObject *self) {
  return (self->m_context).data();
}

//  writes the data member QPointer<QQmlContext>
//      QQmlDesignerMetaObject::m_context
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlDesignerMetaObject9m_context(
    QQmlDesignerMetaObject *self,
    QQmlContext *value) {
  self->m_context = QPointer<QQmlContext>(value);
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_designer)

//  int QQmlDesignerMetaObject::createProperty(const char *name, const char
//      *passAlong)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN22QQmlDesignerMetaObject14createPropertyEPKcS1_(
    QQmlDesignerMetaObject *self,
    const char *name,
    const char *passAlong) {
  return static_cast<OwnQQmlDesignerMetaObject *>(self)->OwnQQmlDesignerMetaObject::createProperty(
      name,
      passAlong);
}

//  the QMetaType of QQmlDesignerMetaObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDesignerMetaObject() {
  return new QMetaType(QMetaType::fromType<QQmlDesignerMetaObject>());
}

#endif  // QT_CONFIG(quick_designer)
