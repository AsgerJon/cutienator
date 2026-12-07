//  Written by hand on 2026-11-25 from
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt's library offers nothing of this class by name (no export macro
//  on the class line): only its inline function and its virtual
//  functions are called, through the object. Of the two declarations of
//  'toDynamicMetaObject' the one Qt 6 builds is written (the other
//  stands under QT_VERSION 7).
//  Not written: the constructor; 'get', 'updateValues' and
//  'emitDirectNotifies' (defined in Qt's library under no export);
//  'updateValues(QList)' (a QList).
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_list_model)
#include <QtQmlModels/private/qqmllistmodel_p_p.h>

//  ModelNodeMetaObject::~ModelNodeMetaObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN19ModelNodeMetaObjectD1Ev(ModelNodeMetaObject *self) {
  delete self;
}

//  QMetaObject *ModelNodeMetaObject::toDynamicMetaObject(QObject *object)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN19ModelNodeMetaObject18toDynamicMetaObjectEP7QObject(
    ModelNodeMetaObject *self,
    QObject *object) {
  return self->toDynamicMetaObject(object);
}

//  bool ModelNodeMetaObject::initialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19ModelNodeMetaObject11initializedEv(
    const ModelNodeMetaObject *self) {
  return self->initialized();
}

//  void ModelNodeMetaObject::propertyWritten(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN19ModelNodeMetaObject15propertyWrittenEi(
    ModelNodeMetaObject *self,
    int index) {
  self->propertyWritten(index);
}

#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)

//  reads the data member bool ModelNodeMetaObject::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_19ModelNodeMetaObject9m_enabled(ModelNodeMetaObject *self) {
  return self->m_enabled;
}

//  writes the data member bool ModelNodeMetaObject::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_19ModelNodeMetaObject9m_enabled(
    ModelNodeMetaObject *self,
    bool value) {
  self->m_enabled = value;
}

//  reads the data member QQmlListModel * ModelNodeMetaObject::m_model
extern "C" Q_DECL_EXPORT
QQmlListModel *ritual_get_19ModelNodeMetaObject7m_model(
    ModelNodeMetaObject *self) {
  return self->m_model;
}

//  writes the data member QQmlListModel * ModelNodeMetaObject::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_19ModelNodeMetaObject7m_model(
    ModelNodeMetaObject *self,
    QQmlListModel *value) {
  self->m_model = value;
}

//  reads the data member int ModelNodeMetaObject::m_elementIndex
extern "C" Q_DECL_EXPORT
int ritual_get_19ModelNodeMetaObject14m_elementIndex(
    ModelNodeMetaObject *self) {
  return self->m_elementIndex;
}

//  writes the data member int ModelNodeMetaObject::m_elementIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19ModelNodeMetaObject14m_elementIndex(
    ModelNodeMetaObject *self,
    int value) {
  self->m_elementIndex = value;
}

//  reads the data member bool ModelNodeMetaObject::m_initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_19ModelNodeMetaObject13m_initialized(
    ModelNodeMetaObject *self) {
  return self->m_initialized;
}

//  writes the data member bool ModelNodeMetaObject::m_initialized
extern "C" Q_DECL_EXPORT
void ritual_set_19ModelNodeMetaObject13m_initialized(
    ModelNodeMetaObject *self,
    bool value) {
  self->m_initialized = value;
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmllistmodel_p_p.h>
#include <QtQmlModels/private/qqmllistmodelworkeragent_p.h>
#include <QtQml/private/qjsvalue_p.h>
#include <QtQml/private/qqmlcustomparser_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qqmljsengine_p.h>
#include <QtQml/private/qqmllistwrapper_p.h>
#include <QtQml/private/qqmlnotifier_p.h>
#include <QtQml/private/qqmlopenmetaobject_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/private/qv4dateobject_p.h>
#include <QtQml/private/qv4lookup_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4objectiterator_p.h>
#include <QtQml/private/qv4qmlcontext_p.h>
#include <QtQml/private/qv4sequenceobject_p.h>
#include <QtQml/private/qv4urlobject_p.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/qdebug.h>
#include <QtCore/qstack.h>
#include <QtCore/QXmlStreamReader>
#include <QtCore/qdatetime.h>
#include <QtCore/QScopedValueRollback>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 45, as local:qqmllistmodel.cpp:isMemoryUsed
template <typename T>
static bool isMemoryUsed(const char *mem)
{
    for (size_t i=0 ; i < sizeof(T) ; ++i) {
        if (mem[i] != 0)
            return true;
    }

    return false;
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 56, as local:qqmllistmodel.cpp:roleTypeName
static QString roleTypeName(ListLayout::Role::DataType t)
{
    static const QString roleTypeNames[] = {
        QStringLiteral("String"), QStringLiteral("Number"), QStringLiteral("Bool"),
        QStringLiteral("List"), QStringLiteral("QObject"), QStringLiteral("VariantMap"),
        QStringLiteral("DateTime"), QStringLiteral("Url"), QStringLiteral("Function")
    };

    if (t > ListLayout::Role::Invalid && t < ListLayout::Role::MaxDataType)
        return roleTypeNames[t];

    return QString();
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 1570, as _ZN19ModelNodeMetaObjectD1Ev
inline ModelNodeMetaObject::~ModelNodeMetaObject()
{
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 1587, as _ZN19ModelNodeMetaObject3getEP7QObject
inline ModelNodeMetaObject *ModelNodeMetaObject::get(QObject *obj)
{
    QObjectPrivate *op = QObjectPrivate::get(obj);
    return static_cast<ModelNodeMetaObject*>(op->metaObject);
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 1593, as _ZN19ModelNodeMetaObject12updateValuesEv
inline void ModelNodeMetaObject::updateValues()
{
    Q_ALLOCA_INIT();
    const int roleCount = m_model->m_listModel->roleCount();
    if (!m_initialized) {
        if (roleCount) {
            Q_ALLOCA_VAR(int, changedRoles, roleCount * sizeof(int));
            for (int i = 0; i < roleCount; ++i)
                changedRoles[i] = i;
            emitDirectNotifies(changedRoles, roleCount);
        }
        return;
    }
    for (int i=0 ; i < roleCount ; ++i) {
        const ListLayout::Role &role = m_model->m_listModel->getExistingRole(i);
        QByteArray name = role.name.toUtf8();
        const QVariant &data = m_model->data(m_elementIndex, i);
        setValue(name, data, role.type == ListLayout::Role::List);
    }
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 1614, as _ZN19ModelNodeMetaObject12updateValuesERK5QListIiE
inline void ModelNodeMetaObject::updateValues(const QList<int> &roles)
{
    if (!m_initialized) {
        emitDirectNotifies(roles.constData(), roles.size());
        return;
    }
    int roleCount = roles.size();
    for (int i=0 ; i < roleCount ; ++i) {
        int roleIndex = roles.at(i);
        const ListLayout::Role &role = m_model->m_listModel->getExistingRole(roleIndex);
        QByteArray name = role.name.toUtf8();
        const QVariant &data = m_model->data(m_elementIndex, roleIndex);
        setValue(name, data, role.type == ListLayout::Role::List);
    }
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 1647, as _ZN19ModelNodeMetaObject18emitDirectNotifiesEPKii
inline void ModelNodeMetaObject::emitDirectNotifies(const int *changedRoles, int roleCount)
{
    Q_ASSERT(!m_initialized);
    QQmlData *ddata = QQmlData::get(object(), /*create*/false);
    if (!ddata)
        return;
    // There's nothing to emit if we're a list model in a worker thread.
    if (!qmlEngine(m_model))
        return;
    for (int i = 0; i < roleCount; ++i) {
        const int changedRole = changedRoles[i];
        QQmlNotifier::notify(ddata, changedRole);
    }
}

//  from ../qtdeclarative/src/qmlmodels/qqmllistmodel.cpp, line 1555, as _ZN19ModelNodeMetaObject10initializeEv
inline void ModelNodeMetaObject::initialize()
{
    const int roleCount = m_model->m_listModel->roleCount();
    QList<QByteArray> properties;
    properties.reserve(roleCount);
    for (int i = 0 ; i < roleCount ; ++i) {
        const ListLayout::Role &role = m_model->m_listModel->getExistingRole(i);
        QByteArray name = role.name.toUtf8();
        properties << name;
    }
    type()->createProperties(properties);
    updateValues();
    m_enabled = true;
}

//  -----------------------------------------------------------------------

//  A ModelNodeMetaObject that Python can take functions over in. Every ModelNodeMetaObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
#if QT_CONFIG(qml_list_model)
typedef void * (*CuteModelNodeMetaObjectCall0)(const void *, QObject *, int *);
#endif  // QT_CONFIG(qml_list_model)
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
#if QT_CONFIG(qml_list_model)
typedef void (*CuteModelNodeMetaObjectCall1)(const void *, int, int *);
#endif  // QT_CONFIG(qml_list_model)
typedef const QVariant * (*CuteModelNodeMetaObjectCall2)(const void *, int, int *);
typedef int (*CuteModelNodeMetaObjectCall3)(const void *, QObject *, int, int, void **, int *);
typedef int (*CuteModelNodeMetaObjectCall4)(const void *, const char *, const char *, int *);
typedef void (*CuteModelNodeMetaObjectCall5)(const void *, int, int *);
typedef void (*CuteModelNodeMetaObjectCall6)(const void *, int, int *);
typedef const QVariant * (*CuteModelNodeMetaObjectCall7)(const void *, int, const QVariant *, int *);
typedef void (*CuteModelNodeMetaObjectCall8)(const void *, int, QMetaPropertyBuilder *, int *);
typedef int (*CuteModelNodeMetaObjectCall9)(const void *, int, int, void **, int *);
typedef void (*CuteModelNodeMetaObjectCall10)(const void *, QObject *, int *);
class CuteModelNodeMetaObject : public ModelNodeMetaObject {
public:
  using ModelNodeMetaObject::ModelNodeMetaObject;
  CuteModelNodeMetaObject(const ModelNodeMetaObject & other) : ModelNodeMetaObject(other) {}
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
#if QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_list_model)
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
#if QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject15propertyWrittenEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject12initialValueEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QDynamicMetaObjectData8metaCallEP7QObjectN11QMetaObject4CallEiPPv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject12propertyReadEi")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject13propertyWriteEi")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVariant")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QQmlOpenMetaObject15propertyCreatedEiR20QMetaPropertyBuilder")) {
      taken[8] = call;
      return true;
    }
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

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
#if QT_CONFIG(qml_list_model)
  //  QMetaObject *ModelNodeMetaObject::toDynamicMetaObject(QObject
  //      *object)
  QMetaObject *toDynamicMetaObject(QObject *object) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall0 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return static_cast<QMetaObject *>(cuteGiven);
    }
    return ModelNodeMetaObject::toDynamicMetaObject(object);
  }
#endif  // QT_CONFIG(qml_list_model)
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

#if QT_CONFIG(qml_list_model)
  //  void ModelNodeMetaObject::propertyWritten(int index)
  void propertyWritten(int index) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall1 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall1>(taken[1]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
    ModelNodeMetaObject::propertyWritten(index);
  }
#endif  // QT_CONFIG(qml_list_model)

  //  QVariant QQmlOpenMetaObject::initialValue(int a0)
  QVariant initialValue(int a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall2 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall2>(taken[2]);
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
    if (taken[3]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall3 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall3>(taken[3]);
      int cuteGiven = cuteCall(this, o, static_cast<int>(_c), _id, _a, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlOpenMetaObject::metaCall(o, _c, _id, _a);
  }

  //  int QQmlOpenMetaObject::createProperty(const char *a0, const char
  //      *a1)
  int createProperty(const char *a0, const char *a1) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall4 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall4>(taken[4]);
      int cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlOpenMetaObject::createProperty(a0, a1);
  }

  //  void QQmlOpenMetaObject::propertyRead(int a0)
  void propertyRead(int a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall5 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyRead(a0);
  }

  //  void QQmlOpenMetaObject::propertyWrite(int a0)
  void propertyWrite(int a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall6 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyWrite(a0);
  }

  //  QVariant QQmlOpenMetaObject::propertyWriteValue(int a0, const
  //      QVariant &a1)
  QVariant propertyWriteValue(int a0, const QVariant &a1) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall7 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall7>(taken[7]);
      const QVariant * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlOpenMetaObject::propertyWriteValue(a0, a1);
  }

  //  void QQmlOpenMetaObject::propertyCreated(int a0, QMetaPropertyBuilder
  //      &a1)
  void propertyCreated(int a0, QMetaPropertyBuilder &a1) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall8 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall8>(taken[8]);
      cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlOpenMetaObject::propertyCreated(a0, a1);
  }

  //  int QAbstractDynamicMetaObject::metaCall(QMetaObject::Call a0, int
  //      _id, void **a2)
  int metaCall(QMetaObject::Call a0, int _id, void **a2) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall9 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall9>(taken[9]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), _id, a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractDynamicMetaObject::metaCall(a0, _id, a2);
  }

  //  void QDynamicMetaObjectData::objectDestroyed(QObject *a0)
  void objectDestroyed(QObject *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteModelNodeMetaObjectCall10 cuteCall = reinterpret_cast<CuteModelNodeMetaObjectCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDynamicMetaObjectData::objectDestroyed(a0);
  }
};

#if !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))
//  QMetaObject *ModelNodeMetaObject::toDynamicMetaObject(QObject *object)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN19ModelNodeMetaObject19toDynamicMetaObjectEP7QObject(
    ModelNodeMetaObject *self,
    QObject *object) {
  return self->toDynamicMetaObject(object);
}
#endif  // !(QT_VERSION >= QT_VERSION_CHECK(7, 0, 0))

//  ModelNodeMetaObject *ModelNodeMetaObject::get(QObject *obj)
extern "C" Q_DECL_EXPORT
ModelNodeMetaObject *ritual_ZN19ModelNodeMetaObject3getEP7QObject(
    QObject *obj) {
  return ModelNodeMetaObject::get(obj);
}

//  void ModelNodeMetaObject::updateValues()
extern "C" Q_DECL_EXPORT
void ritual_ZN19ModelNodeMetaObject12updateValuesEv(
    ModelNodeMetaObject *self) {
  self->updateValues();
}

//  void ModelNodeMetaObject::updateValues(const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN19ModelNodeMetaObject12updateValuesERK5QListIiE(
    ModelNodeMetaObject *self,
    const QList<int> *roles) {
  self->updateValues(*roles);
}

//  void ModelNodeMetaObject::emitDirectNotifies(const int *changedRoles, int
//      roleCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19ModelNodeMetaObject18emitDirectNotifiesEPKii(
    ModelNodeMetaObject *self,
    const int *changedRoles,
    int roleCount) {
  self->emitDirectNotifies(changedRoles, roleCount);
}

//  void ModelNodeMetaObject::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN19ModelNodeMetaObject10initializeEv(
    ModelNodeMetaObject *self) {
  self->initialize();
}

//  a Python function taken by a CuteModelNodeMetaObject, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_ModelNodeMetaObject(
    ModelNodeMetaObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteModelNodeMetaObject *>(self)->take(key, call);
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)
