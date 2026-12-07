//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>

//  const QPropertyBindingData
//      &QtPrivate::QPropertyAdaptorSlotObject::bindingData() const
extern "C" Q_DECL_EXPORT
const QtPrivate::QPropertyBindingData *ritual_ZNK9QtPrivate26QPropertyAdaptorSlotObject11bindingDataEv(
    const QtPrivate::QPropertyAdaptorSlotObject *self) {
  return &(self->bindingData());
}

//  QPropertyBindingData
//      &QtPrivate::QPropertyAdaptorSlotObject::bindingData()
extern "C" Q_DECL_EXPORT
QtPrivate::QPropertyBindingData *ritual_ZN9QtPrivate26QPropertyAdaptorSlotObject11bindingDataEv(
    QtPrivate::QPropertyAdaptorSlotObject *self) {
  return &(self->bindingData());
}

//  QObject *QtPrivate::QPropertyAdaptorSlotObject::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK9QtPrivate26QPropertyAdaptorSlotObject6objectEv(
    const QtPrivate::QPropertyAdaptorSlotObject *self) {
  return self->object();
}

//  const QMetaProperty
//      &QtPrivate::QPropertyAdaptorSlotObject::metaProperty() const
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZNK9QtPrivate26QPropertyAdaptorSlotObject12metaPropertyEv(
    const QtPrivate::QPropertyAdaptorSlotObject *self) {
  return new QMetaProperty(self->metaProperty());
}

//  QtPrivate::QPropertyAdaptorSlotObject as the QtPrivate::QSlotObjectBase
//      it is built on
extern "C" Q_DECL_EXPORT
QtPrivate::QSlotObjectBase *ritual_cast_QtPrivate_QPropertyAdaptorSlotObject_QtPrivate_QSlotObjectBase(
    QtPrivate::QPropertyAdaptorSlotObject *self) {
  return static_cast<QtPrivate::QSlotObjectBase *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QObject *
//      QtPrivate::QPropertyAdaptorSlotObject::obj
extern "C" Q_DECL_EXPORT
QObject *ritual_get_9QtPrivate26QPropertyAdaptorSlotObject3obj(
    QtPrivate::QPropertyAdaptorSlotObject *self) {
  return self->obj;
}

//  writes the data member QObject *
//      QtPrivate::QPropertyAdaptorSlotObject::obj
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate26QPropertyAdaptorSlotObject3obj(
    QtPrivate::QPropertyAdaptorSlotObject *self,
    QObject *value) {
  self->obj = value;
}

//  reads the data member QMetaProperty
//      QtPrivate::QPropertyAdaptorSlotObject::metaProperty_
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_get_9QtPrivate26QPropertyAdaptorSlotObject13metaProperty_(
    QtPrivate::QPropertyAdaptorSlotObject *self) {
  return &self->metaProperty_;
}

//  writes the data member QMetaProperty
//      QtPrivate::QPropertyAdaptorSlotObject::metaProperty_
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate26QPropertyAdaptorSlotObject13metaProperty_(
    QtPrivate::QPropertyAdaptorSlotObject *self,
    const QMetaProperty *value) {
  self->metaProperty_ = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QPropertyAdaptorSlotObject, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QPropertyAdaptorSlotObject() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QPropertyAdaptorSlotObject>());
}
