//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetacontainer.h>

//  QtMetaContainerPrivate::QMetaContainerInterface::QMetaContainerInterface(
//      )
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::QMetaContainerInterface *ritual_ZN22QtMetaContainerPrivate23QMetaContainerInterfaceC1Ev() {
  return new QtMetaContainerPrivate::QMetaContainerInterface();
}

//  QtMetaContainerPrivate::QMetaContainerInterface::~QMetaContainerInterface
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtMetaContainerPrivate23QMetaContainerInterfaceD1Ev(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMetaContainerPrivate::QMetaContainerInterface::QMetaContainerInterface(
//      const QtMetaContainerPrivate::QMetaContainerInterface &other)
extern "C" Q_DECL_EXPORT
QtMetaContainerPrivate::QMetaContainerInterface *ritual_ZN22QtMetaContainerPrivate23QMetaContainerInterfaceC1ERKS0_(
    const QtMetaContainerPrivate::QMetaContainerInterface *other) {
  return new QtMetaContainerPrivate::QMetaContainerInterface(*other);
}

//  reads the data member ushort
//      QtMetaContainerPrivate::QMetaContainerInterface::revision
extern "C" Q_DECL_EXPORT
ushort ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface8revision(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return self->revision;
}

//  writes the data member ushort
//      QtMetaContainerPrivate::QMetaContainerInterface::revision
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface8revision(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    ushort value) {
  self->revision = value;
}

//  reads the data member IteratorCapabilities
//      QtMetaContainerPrivate::QMetaContainerInterface::iteratorCapabilities
extern "C" Q_DECL_EXPORT
int ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface20iteratorCapabilities(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return static_cast<int>(self->iteratorCapabilities.toInt());
}

//  writes the data member IteratorCapabilities
//      QtMetaContainerPrivate::QMetaContainerInterface::iteratorCapabilities
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface20iteratorCapabilities(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    int value) {
  self->iteratorCapabilities = QFlags<QtMetaContainerPrivate::IteratorCapability>::fromInt(value);
}

//  reads the data member SizeFn
//      QtMetaContainerPrivate::QMetaContainerInterface::sizeFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface6sizeFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->sizeFn);
}

//  writes the data member SizeFn
//      QtMetaContainerPrivate::QMetaContainerInterface::sizeFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface6sizeFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->sizeFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::SizeFn>(value);
}

//  reads the data member ClearFn
//      QtMetaContainerPrivate::QMetaContainerInterface::clearFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface7clearFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->clearFn);
}

//  writes the data member ClearFn
//      QtMetaContainerPrivate::QMetaContainerInterface::clearFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface7clearFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->clearFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::ClearFn>(value);
}

//  reads the data member CreateIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::createIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface16createIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->createIteratorFn);
}

//  writes the data member CreateIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::createIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface16createIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->createIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::CreateIteratorFn>(value);
}

//  reads the data member DestroyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::destroyIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface17destroyIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->destroyIteratorFn);
}

//  writes the data member DestroyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::destroyIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface17destroyIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->destroyIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::DestroyIteratorFn>(value);
}

//  reads the data member CompareIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::compareIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface17compareIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->compareIteratorFn);
}

//  writes the data member CompareIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::compareIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface17compareIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->compareIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::CompareIteratorFn>(value);
}

//  reads the data member CopyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::copyIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface14copyIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->copyIteratorFn);
}

//  writes the data member CopyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::copyIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface14copyIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->copyIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::CopyIteratorFn>(value);
}

//  reads the data member AdvanceIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::advanceIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface17advanceIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->advanceIteratorFn);
}

//  writes the data member AdvanceIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::advanceIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface17advanceIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->advanceIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::AdvanceIteratorFn>(value);
}

//  reads the data member DiffIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::diffIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface14diffIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->diffIteratorFn);
}

//  writes the data member DiffIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::diffIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface14diffIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->diffIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::DiffIteratorFn>(value);
}

//  reads the data member CreateConstIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::createConstIteratorF
//      n
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface21createConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->createConstIteratorFn);
}

//  writes the data member CreateConstIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::createConstIteratorF
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface21createConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->createConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::CreateConstIteratorFn>(value);
}

//  reads the data member DestroyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::destroyConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface22destroyConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->destroyConstIteratorFn);
}

//  writes the data member DestroyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::destroyConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface22destroyConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->destroyConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::DestroyIteratorFn>(value);
}

//  reads the data member CompareIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::compareConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface22compareConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->compareConstIteratorFn);
}

//  writes the data member CompareIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::compareConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface22compareConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->compareConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::CompareIteratorFn>(value);
}

//  reads the data member CopyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::copyConstIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface19copyConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->copyConstIteratorFn);
}

//  writes the data member CopyIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::copyConstIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface19copyConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->copyConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::CopyIteratorFn>(value);
}

//  reads the data member AdvanceIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::advanceConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface22advanceConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->advanceConstIteratorFn);
}

//  writes the data member AdvanceIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::advanceConstIterator
//      Fn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface22advanceConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->advanceConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::AdvanceIteratorFn>(value);
}

//  reads the data member DiffIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::diffConstIteratorFn
extern "C" Q_DECL_EXPORT
void *ritual_get_22QtMetaContainerPrivate23QMetaContainerInterface19diffConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self) {
  return reinterpret_cast<void *>(self->diffConstIteratorFn);
}

//  writes the data member DiffIteratorFn
//      QtMetaContainerPrivate::QMetaContainerInterface::diffConstIteratorFn
extern "C" Q_DECL_EXPORT
void ritual_set_22QtMetaContainerPrivate23QMetaContainerInterface19diffConstIteratorFn(
    QtMetaContainerPrivate::QMetaContainerInterface *self,
    void *value) {
  self->diffConstIteratorFn = reinterpret_cast<QtMetaContainerPrivate::QMetaContainerInterface::DiffIteratorFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtMetaContainerPrivate::QMetaContainerInterface, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaContainerPrivate_QMetaContainerInterface() {
  return new QMetaType(QMetaType::fromType<QtMetaContainerPrivate::QMetaContainerInterface>());
}
