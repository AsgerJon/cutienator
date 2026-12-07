//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4arraydata_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4arraydata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ArrayDataOffsetStruct::~ArrayDataOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap21ArrayDataOffsetStructD1Ev(
    QV4::Heap::ArrayDataOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ArrayDataOffsetStruct::ArrayDataOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::ArrayDataOffsetStruct *ritual_ZN3QV44Heap21ArrayDataOffsetStructC1Ev() {
  return new QV4::Heap::ArrayDataOffsetStruct();
}

//  QV4::Heap::ArrayDataOffsetStruct::ArrayDataOffsetStruct(const
//      QV4::Heap::ArrayDataOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ArrayDataOffsetStruct *ritual_ZN3QV44Heap21ArrayDataOffsetStructC1ERKS1_(
    const QV4::Heap::ArrayDataOffsetStruct *other) {
  return new QV4::Heap::ArrayDataOffsetStruct(*other);
}

//  reads the data member ushort QV4::Heap::ArrayDataOffsetStruct::type
extern "C" Q_DECL_EXPORT
ushort ritual_get_3QV44Heap21ArrayDataOffsetStruct4type(
    QV4::Heap::ArrayDataOffsetStruct *self) {
  return self->type;
}

//  writes the data member ushort QV4::Heap::ArrayDataOffsetStruct::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21ArrayDataOffsetStruct4type(
    QV4::Heap::ArrayDataOffsetStruct *self,
    ushort value) {
  self->type = value;
}

//  reads the data member ushort QV4::Heap::ArrayDataOffsetStruct::unused
extern "C" Q_DECL_EXPORT
ushort ritual_get_3QV44Heap21ArrayDataOffsetStruct6unused(
    QV4::Heap::ArrayDataOffsetStruct *self) {
  return self->unused;
}

//  writes the data member ushort QV4::Heap::ArrayDataOffsetStruct::unused
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21ArrayDataOffsetStruct6unused(
    QV4::Heap::ArrayDataOffsetStruct *self,
    ushort value) {
  self->unused = value;
}

//  reads the data member uint QV4::Heap::ArrayDataOffsetStruct::offset
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap21ArrayDataOffsetStruct6offset(
    QV4::Heap::ArrayDataOffsetStruct *self) {
  return self->offset;
}

//  writes the data member uint QV4::Heap::ArrayDataOffsetStruct::offset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21ArrayDataOffsetStruct6offset(
    QV4::Heap::ArrayDataOffsetStruct *self,
    uint value) {
  self->offset = value;
}

//  reads the data member PropertyAttributes *
//      QV4::Heap::ArrayDataOffsetStruct::attrs
extern "C" Q_DECL_EXPORT
QV4::PropertyAttributes *ritual_get_3QV44Heap21ArrayDataOffsetStruct5attrs(
    QV4::Heap::ArrayDataOffsetStruct *self) {
  return self->attrs;
}

//  writes the data member PropertyAttributes *
//      QV4::Heap::ArrayDataOffsetStruct::attrs
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21ArrayDataOffsetStruct5attrs(
    QV4::Heap::ArrayDataOffsetStruct *self,
    QV4::PropertyAttributes *value) {
  self->attrs = value;
}

//  reads the data member SparseArray *
//      QV4::Heap::ArrayDataOffsetStruct::sparse
extern "C" Q_DECL_EXPORT
QV4::SparseArray *ritual_get_3QV44Heap21ArrayDataOffsetStruct6sparse(
    QV4::Heap::ArrayDataOffsetStruct *self) {
  return self->sparse;
}

//  writes the data member SparseArray *
//      QV4::Heap::ArrayDataOffsetStruct::sparse
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap21ArrayDataOffsetStruct6sparse(
    QV4::Heap::ArrayDataOffsetStruct *self,
    QV4::SparseArray *value) {
  self->sparse = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::ArrayDataOffsetStruct, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_ArrayDataOffsetStruct() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::ArrayDataOffsetStruct>());
}
