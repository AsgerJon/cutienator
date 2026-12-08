//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4internalclass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::Heap::InternalClass::IndexAndAttribute::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13InternalClass17IndexAndAttribute7isValidEv(
    const QV4::Heap::InternalClass::IndexAndAttribute *self) {
  return self->isValid();
}

//  QV4::Heap::InternalClass::IndexAndAttribute::~IndexAndAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13InternalClass17IndexAndAttributeD1Ev(
    QV4::Heap::InternalClass::IndexAndAttribute *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4global_p.h>

//  QV4::Heap::InternalClass::IndexAndAttribute::IndexAndAttribute()
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass::IndexAndAttribute *ritual_ZN3QV44Heap13InternalClass17IndexAndAttributeC1Ev() {
  return new QV4::Heap::InternalClass::IndexAndAttribute();
}

//  QV4::Heap::InternalClass::IndexAndAttribute::IndexAndAttribute(const
//      QV4::Heap::InternalClass::IndexAndAttribute &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass::IndexAndAttribute *ritual_ZN3QV44Heap13InternalClass17IndexAndAttributeC1ERKS2_(
    const QV4::Heap::InternalClass::IndexAndAttribute *other) {
  return new QV4::Heap::InternalClass::IndexAndAttribute(*other);
}

//  reads the data member uint
//      QV4::Heap::InternalClass::IndexAndAttribute::index
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap13InternalClass17IndexAndAttribute5index(
    QV4::Heap::InternalClass::IndexAndAttribute *self) {
  return self->index;
}

//  writes the data member uint
//      QV4::Heap::InternalClass::IndexAndAttribute::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass17IndexAndAttribute5index(
    QV4::Heap::InternalClass::IndexAndAttribute *self,
    uint value) {
  self->index = value;
}

//  reads the data member PropertyAttributes
//      QV4::Heap::InternalClass::IndexAndAttribute::attrs
extern "C" Q_DECL_EXPORT
QV4::PropertyAttributes *ritual_get_3QV44Heap13InternalClass17IndexAndAttribute5attrs(
    QV4::Heap::InternalClass::IndexAndAttribute *self) {
  return &self->attrs;
}

//  writes the data member PropertyAttributes
//      QV4::Heap::InternalClass::IndexAndAttribute::attrs
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass17IndexAndAttribute5attrs(
    QV4::Heap::InternalClass::IndexAndAttribute *self,
    const QV4::PropertyAttributes *value) {
  self->attrs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::InternalClass::IndexAndAttribute, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_InternalClass_IndexAndAttribute() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::InternalClass::IndexAndAttribute>());
}
