//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4referenceobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4referenceobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ReferenceObjectEndpoint::ReferenceObjectEndpoint(ReferenceObje
//      ct *reference)
extern "C" Q_DECL_EXPORT
QV4::Heap::ReferenceObjectEndpoint *ritual_ZN3QV44Heap23ReferenceObjectEndpointC1EPNS0_15ReferenceObjectE(
    QV4::Heap::ReferenceObject *reference) {
  return new QV4::Heap::ReferenceObjectEndpoint(reference);
}

//  QV4::Heap::ReferenceObjectEndpoint::~ReferenceObjectEndpoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap23ReferenceObjectEndpointD1Ev(
    QV4::Heap::ReferenceObjectEndpoint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ReferenceObjectEndpoint::ReferenceObjectEndpoint(const
//      QV4::Heap::ReferenceObjectEndpoint &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ReferenceObjectEndpoint *ritual_ZN3QV44Heap23ReferenceObjectEndpointC1ERKS1_(
    const QV4::Heap::ReferenceObjectEndpoint *other) {
  return new QV4::Heap::ReferenceObjectEndpoint(*other);
}

//  reads the data member ReferenceObject *
//      QV4::Heap::ReferenceObjectEndpoint::reference
extern "C" Q_DECL_EXPORT
QV4::Heap::ReferenceObject *ritual_get_3QV44Heap23ReferenceObjectEndpoint9reference(
    QV4::Heap::ReferenceObjectEndpoint *self) {
  return self->reference;
}

//  writes the data member ReferenceObject *
//      QV4::Heap::ReferenceObjectEndpoint::reference
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap23ReferenceObjectEndpoint9reference(
    QV4::Heap::ReferenceObjectEndpoint *self,
    QV4::Heap::ReferenceObject *value) {
  self->reference = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::ReferenceObjectEndpoint, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_ReferenceObjectEndpoint() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::ReferenceObjectEndpoint>());
}
