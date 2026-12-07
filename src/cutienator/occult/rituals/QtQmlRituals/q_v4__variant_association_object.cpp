//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4variantassociationobject_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4variantassociationobject_p.h>
#include <QtQml/private/qv4propertykey_p.h>
#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4global_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QV4::VTable *QV4::VariantAssociationObject::staticVTable()
extern "C" Q_DECL_EXPORT
const QV4::VTable *ritual_ZN3QV424VariantAssociationObject12staticVTableEv() {
  return QV4::VariantAssociationObject::staticVTable();
}

//  void QV4::VariantAssociationObject::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV424VariantAssociationObject10__dataTestEv(
    QV4::VariantAssociationObject *self) {
  self->__dataTest();
}

//  QV4::Heap::VariantAssociationObject
//      *QV4::VariantAssociationObject::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::VariantAssociationObject *ritual_ZNK3QV424VariantAssociationObject11d_uncheckedEv(
    const QV4::VariantAssociationObject *self) {
  return self->d_unchecked();
}

//  QV4::Heap::VariantAssociationObject *QV4::VariantAssociationObject::d()
//      const
extern "C" Q_DECL_EXPORT
QV4::Heap::VariantAssociationObject *ritual_ZNK3QV424VariantAssociationObject1dEv(
    const QV4::VariantAssociationObject *self) {
  return self->d();
}

//  QV4::Object
//      *QV4::VariantAssociationObject::defaultPrototype(QV4::ExecutionEngine
//      *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV424VariantAssociationObject16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::VariantAssociationObject::defaultPrototype(e);
}

//  bool QV4::VariantAssociationObject::virtualPut(Managed *that, PropertyKey
//      id, const QV4::Value &value, Value *receiver)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV424VariantAssociationObject10virtualPutEPNS_7ManagedENS_11PropertyKeyERKNS_5ValueEPS4_(
    QV4::Managed *that,
    const QV4::PropertyKey *id,
    const QV4::Value *value,
    QV4::Value *receiver) {
  return QV4::VariantAssociationObject::virtualPut(
      that,
      *id,
      *value,
      receiver);
}

//  QV4::ReturnedValue QV4::VariantAssociationObject::virtualGet(const
//      QV4::Managed *that, PropertyKey id, const Value *receiver, bool
//      *hasProperty)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN3QV424VariantAssociationObject10virtualGetEPKNS_7ManagedENS_11PropertyKeyEPKNS_5ValueEPb(
    const QV4::Managed *that,
    const QV4::PropertyKey *id,
    const QV4::Value *receiver,
    bool *hasProperty) {
  return QV4::VariantAssociationObject::virtualGet(
      that,
      *id,
      receiver,
      hasProperty);
}

//  bool QV4::VariantAssociationObject::virtualDeleteProperty(QV4::Managed
//      *that, PropertyKey id)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV424VariantAssociationObject21virtualDeletePropertyEPNS_7ManagedENS_11PropertyKeyE(
    QV4::Managed *that,
    const QV4::PropertyKey *id) {
  return QV4::VariantAssociationObject::virtualDeleteProperty(that, *id);
}

//  QV4::OwnPropertyKeyIterator
//      *QV4::VariantAssociationObject::virtualOwnPropertyKeys(const Object
//      *m, Value *target)
extern "C" Q_DECL_EXPORT
QV4::OwnPropertyKeyIterator *ritual_ZN3QV424VariantAssociationObject22virtualOwnPropertyKeysEPKNS_6ObjectEPNS_5ValueE(
    const QV4::Object *m,
    QV4::Value *target) {
  return QV4::VariantAssociationObject::virtualOwnPropertyKeys(m, target);
}

//  PropertyAttributes
//      QV4::VariantAssociationObject::virtualGetOwnProperty(const Managed
//      *m, PropertyKey id, Property *p)
extern "C" Q_DECL_EXPORT
QV4::PropertyAttributes *ritual_ZN3QV424VariantAssociationObject21virtualGetOwnPropertyEPKNS_7ManagedENS_11PropertyKeyEPNS_8PropertyE(
    const QV4::Managed *m,
    const QV4::PropertyKey *id,
    QV4::Property *p) {
  return new QV4::PropertyAttributes(
      QV4::VariantAssociationObject::virtualGetOwnProperty(
          m,
          *id,
          p));
}

//  int QV4::VariantAssociationObject::virtualMetacall(Object *object,
//      QMetaObject::Call call, int index, void **a)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV424VariantAssociationObject15virtualMetacallEPNS_6ObjectEN11QMetaObject4CallEiPPv(
    QV4::Object *object,
    QMetaObject::Call call,
    int index,
    void **a) {
  return QV4::VariantAssociationObject::virtualMetacall(
      object,
      call,
      index,
      a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4variantassociationobject_p.h>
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

//  from ../qtdeclarative/src/qml/jsruntime/qv4variantassociationobject.cpp, line 42, as local:qv4variantassociationobject.cpp:visitVariantAssociation
inline template<typename Return, typename MapCallable, typename HashCallable>
Return visitVariantAssociation(
        const QV4::Heap::VariantAssociationObject *association,
        MapCallable &&mapCallable, HashCallable &&hashCallable)
{
    switch (association->m_type) {
        case QV4::Heap::VariantAssociationObject::AssociationType::VariantMap:
            return std::invoke(
                std::forward<MapCallable>(mapCallable),
                reinterpret_cast<const QVariantMap *>(&association->m_variantAssociation));
        case QV4::Heap::VariantAssociationObject::AssociationType::VariantHash:
            return std::invoke(
                std::forward<HashCallable>(hashCallable),
                reinterpret_cast<const QVariantHash *>(&association->m_variantAssociation));
        default: Q_UNREACHABLE();
    };
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4variantassociationobject.cpp, line 60, as local:qv4variantassociationobject.cpp:visitVariantAssociation@60
inline template<typename Return, typename MapCallable, typename HashCallable>
Return visitVariantAssociation(
        QV4::Heap::VariantAssociationObject *association,
        MapCallable &&mapCallable, HashCallable &&hashCallable)
{
    switch (association->m_type) {
        case QV4::Heap::VariantAssociationObject::AssociationType::VariantMap:
            return std::invoke(
                std::forward<MapCallable>(mapCallable),
                reinterpret_cast<QVariantMap *>(&association->m_variantAssociation));
        case QV4::Heap::VariantAssociationObject::AssociationType::VariantHash:
            return std::invoke(
                std::forward<HashCallable>(hashCallable),
                reinterpret_cast<QVariantHash *>(&association->m_variantAssociation));
        default: Q_UNREACHABLE();
    };
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4variantassociationobject.cpp, line 78, as local:qv4variantassociationobject.cpp:visitVariantAssociation@78
inline template<typename Return, typename Callable>
Return visitVariantAssociation(
        const QV4::Heap::VariantAssociationObject *association, Callable &&callable)
{
    return visitVariantAssociation<Return>(association, callable, callable);
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4variantassociationobject.cpp, line 85, as local:qv4variantassociationobject.cpp:visitVariantAssociation@85
inline template<typename Return, typename Callable>
Return visitVariantAssociation(
        QV4::Heap::VariantAssociationObject *association, Callable &&callable)
{
    return visitVariantAssociation<Return>(association, callable, callable);
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4variantassociationobject.cpp, line 140, as _ZN3QV44Heap24VariantAssociationObject7destroyEv
namespace QV4::Heap {
inline void VariantAssociationObject::destroy()
{
    if (object()) {
        visitVariantAssociation<void>(
                this, std::destroy_at<QVariantMap>, std::destroy_at<QVariantHash>);
    }
    ReferenceObject::destroy();
}
}  // namespace QV4::Heap

//  -----------------------------------------------------------------------

//  void QV4::VariantAssociationObject::virtualDestroy(QV4::Heap::Base *b)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV424VariantAssociationObject14virtualDestroyEPNS_4Heap4BaseE(
    QV4::Heap::Base *b) {
  QV4::VariantAssociationObject::virtualDestroy(b);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::VariantAssociationObject, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_VariantAssociationObject() {
  return new QMetaType(QMetaType::fromType<QV4::VariantAssociationObject>());
}
