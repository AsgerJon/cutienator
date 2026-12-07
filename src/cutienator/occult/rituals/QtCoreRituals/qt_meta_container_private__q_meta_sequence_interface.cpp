//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetacontainer.h>

//  QtMetaContainerPrivate::QMetaSequenceInterface::QMetaSequenceInterface()
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::QMetaSequenceInterface *ritual_ZN22QtMetaContainerPrivate22QMetaSequenceInterfaceC1Ev() {
  return new QtMetaContainerPrivate::QMetaSequenceInterface();
}

//  QtMetaContainerPrivate::QMetaSequenceInterface::~QMetaSequenceInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate22QMetaSequenceInterfaceD1Ev(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMetaContainerPrivate::QMetaSequenceInterface::QMetaSequenceInterface(co
//      nst QtMetaContainerPrivate::QMetaSequenceInterface &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::QMetaSequenceInterface *ritual_ZN22QtMetaContainerPrivate22QMetaSequenceInterfaceC1ERKS0_(
    const QtMetaContainerPrivate::QMetaSequenceInterface *other) {
  return new QtMetaContainerPrivate::QMetaSequenceInterface(*other);
}

//  reads the data member const QtPrivate::QMetaTypeInterface *
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueMetaType
extern "C" Q_DECL_EXPORT
const QtPrivate::QMetaTypeInterface *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface13valueMetaType(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return self->valueMetaType;
}

//  writes the data member const QtPrivate::QMetaTypeInterface *
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueMetaType
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface13valueMetaType(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    const QtPrivate::QMetaTypeInterface *value) {
  self->valueMetaType = value;
}

//  reads the data member AddRemoveCapabilities
//      QtMetaContainerPrivate::QMetaSequenceInterface::addRemoveCapabilities
extern "C" Q_DECL_EXPORT
int ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface21addRemoveCapabilities(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return static_cast<int>(self->addRemoveCapabilities.toInt());
}

//  writes the data member AddRemoveCapabilities
//      QtMetaContainerPrivate::QMetaSequenceInterface::addRemoveCapabilities
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface21addRemoveCapabilities(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    int value) {
  self->addRemoveCapabilities = QFlags<QtMetaContainerPrivate::AddRemoveCapability>::fromInt(value);
}

//  reads the data member ValueAtIndexFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIndexFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface14valueAtIndexFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->valueAtIndexFn);
}

//  writes the data member ValueAtIndexFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIndexFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface14valueAtIndexFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->valueAtIndexFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::ValueAtIndexFn>(value);
}

//  reads the data member SetValueAtIndexFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIndexFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface17setValueAtIndexFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->setValueAtIndexFn);
}

//  writes the data member SetValueAtIndexFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIndexFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface17setValueAtIndexFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->setValueAtIndexFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::SetValueAtIndexFn>(value);
}

//  reads the data member AddValueFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::addValueFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface10addValueFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->addValueFn);
}

//  writes the data member AddValueFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::addValueFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface10addValueFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->addValueFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::AddValueFn>(value);
}

//  reads the data member RemoveValueFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::removeValueFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface13removeValueFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->removeValueFn);
}

//  writes the data member RemoveValueFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::removeValueFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface13removeValueFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->removeValueFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::RemoveValueFn>(value);
}

//  reads the data member ValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface17valueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->valueAtIteratorFn);
}

//  writes the data member ValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface17valueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->valueAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::ValueAtIteratorFn>(value);
}

//  reads the data member SetValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface20setValueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->setValueAtIteratorFn);
}

//  writes the data member SetValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::setValueAtIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface20setValueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->setValueAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::SetValueAtIteratorFn>(value);
}

//  reads the data member InsertValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::insertValueAtIterator
//      Fn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface23insertValueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->insertValueAtIteratorFn);
}

//  writes the data member InsertValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::insertValueAtIterator
//      Fn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface23insertValueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->insertValueAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::InsertValueAtIteratorFn>(value);
}

//  reads the data member ValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtConstIteratorF
//      n
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface22valueAtConstIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->valueAtConstIteratorFn);
}

//  writes the data member ValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::valueAtConstIteratorF
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface22valueAtConstIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->valueAtConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::ValueAtIteratorFn>(value);
}

//  reads the data member EraseValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::eraseValueAtIteratorF
//      n
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface22eraseValueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->eraseValueAtIteratorFn);
}

//  writes the data member EraseValueAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::eraseValueAtIteratorF
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface22eraseValueAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->eraseValueAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::EraseValueAtIteratorFn>(value);
}

//  reads the data member EraseRangeAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::eraseRangeAtIteratorF
//      n
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate22QMetaSequenceInterface22eraseRangeAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self) {
  return reinterpret_cast<void *>(self->eraseRangeAtIteratorFn);
}

//  writes the data member EraseRangeAtIteratorFn
//      QtMetaContainerPrivate::QMetaSequenceInterface::eraseRangeAtIteratorF
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate22QMetaSequenceInterface22eraseRangeAtIteratorFn(
    QtMetaContainerPrivate::QMetaSequenceInterface *self,
    void *value) {
  self->eraseRangeAtIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaSequenceInterface::EraseRangeAtIteratorFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMetaContainerPrivate::QMetaSequenceInterface, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_QMetaSequenceInterface() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::QMetaSequenceInterface>());
}
