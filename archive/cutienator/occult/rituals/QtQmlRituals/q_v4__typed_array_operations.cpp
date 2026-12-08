//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4typedarray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::TypedArrayOperations::~TypedArrayOperations()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV420TypedArrayOperationsD1Ev(
    QV4::TypedArrayOperations *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::TypedArrayOperations::TypedArrayOperations()
extern "C" Q_DECL_EXPORT
QV4::TypedArrayOperations *ritual_ZN3QV420TypedArrayOperationsC1Ev() {
  return new QV4::TypedArrayOperations();
}

//  QV4::TypedArrayOperations::TypedArrayOperations(const
//      QV4::TypedArrayOperations &other)
extern "C" Q_DECL_EXPORT
QV4::TypedArrayOperations *ritual_ZN3QV420TypedArrayOperationsC1ERKS0_(
    const QV4::TypedArrayOperations *other) {
  return new QV4::TypedArrayOperations(*other);
}

//  reads the data member int QV4::TypedArrayOperations::bytesPerElement
extern "C" Q_DECL_EXPORT
int ritual_get_3QV420TypedArrayOperations15bytesPerElement(
    QV4::TypedArrayOperations *self) {
  return self->bytesPerElement;
}

//  writes the data member int QV4::TypedArrayOperations::bytesPerElement
extern "C" Q_DECL_EXPORT
void ritual_set_3QV420TypedArrayOperations15bytesPerElement(
    QV4::TypedArrayOperations *self,
    int value) {
  self->bytesPerElement = value;
}

//  reads the data member const char * QV4::TypedArrayOperations::name
extern "C" Q_DECL_EXPORT
const char *ritual_get_3QV420TypedArrayOperations4name(
    QV4::TypedArrayOperations *self) {
  return self->name;
}

//  writes the data member const char * QV4::TypedArrayOperations::name
extern "C" Q_DECL_EXPORT
void ritual_set_3QV420TypedArrayOperations4name(
    QV4::TypedArrayOperations *self,
    const char *value) {
  self->name = value;
}

//  reads the data member Read QV4::TypedArrayOperations::read
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV420TypedArrayOperations4read(
    QV4::TypedArrayOperations *self) {
  return reinterpret_cast<void *>(self->read);
}

//  writes the data member Read QV4::TypedArrayOperations::read
extern "C" Q_DECL_EXPORT
void ritual_set_3QV420TypedArrayOperations4read(
    QV4::TypedArrayOperations *self,
    void *value) {
  self->read = reinterpret_cast<QV4::TypedArrayOperations::Read>(value);
}

//  reads the data member Write QV4::TypedArrayOperations::write
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV420TypedArrayOperations5write(
    QV4::TypedArrayOperations *self) {
  return reinterpret_cast<void *>(self->write);
}

//  writes the data member Write QV4::TypedArrayOperations::write
extern "C" Q_DECL_EXPORT
void ritual_set_3QV420TypedArrayOperations5write(
    QV4::TypedArrayOperations *self,
    void *value) {
  self->write = reinterpret_cast<QV4::TypedArrayOperations::Write>(value);
}

//  reads the data member AtomicCompareExchange
//      QV4::TypedArrayOperations::atomicCompareExchange
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV420TypedArrayOperations21atomicCompareExchange(
    QV4::TypedArrayOperations *self) {
  return reinterpret_cast<void *>(self->atomicCompareExchange);
}

//  writes the data member AtomicCompareExchange
//      QV4::TypedArrayOperations::atomicCompareExchange
extern "C" Q_DECL_EXPORT
void ritual_set_3QV420TypedArrayOperations21atomicCompareExchange(
    QV4::TypedArrayOperations *self,
    void *value) {
  self->atomicCompareExchange = reinterpret_cast<QV4::TypedArrayOperations::AtomicCompareExchange>(value);
}

//  reads the data member AtomicLoad QV4::TypedArrayOperations::atomicLoad
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV420TypedArrayOperations10atomicLoad(
    QV4::TypedArrayOperations *self) {
  return reinterpret_cast<void *>(self->atomicLoad);
}

//  writes the data member AtomicLoad QV4::TypedArrayOperations::atomicLoad
extern "C" Q_DECL_EXPORT
void ritual_set_3QV420TypedArrayOperations10atomicLoad(
    QV4::TypedArrayOperations *self,
    void *value) {
  self->atomicLoad = reinterpret_cast<QV4::TypedArrayOperations::AtomicLoad>(value);
}

//  reads the data member AtomicStore QV4::TypedArrayOperations::atomicStore
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV420TypedArrayOperations11atomicStore(
    QV4::TypedArrayOperations *self) {
  return reinterpret_cast<void *>(self->atomicStore);
}

//  writes the data member AtomicStore QV4::TypedArrayOperations::atomicStore
extern "C" Q_DECL_EXPORT
void ritual_set_3QV420TypedArrayOperations11atomicStore(
    QV4::TypedArrayOperations *self,
    void *value) {
  self->atomicStore = reinterpret_cast<QV4::TypedArrayOperations::AtomicStore>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::TypedArrayOperations, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_TypedArrayOperations() {
  return new QMetaType(QMetaType::fromType<QV4::TypedArrayOperations>());
}
