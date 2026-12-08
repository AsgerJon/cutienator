//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4functionobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::DynamicFunctionObjectOffsetStruct::~DynamicFunctionObjectOffse
//      tStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap33DynamicFunctionObjectOffsetStructD1Ev(
    QV4::Heap::DynamicFunctionObjectOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::DynamicFunctionObjectOffsetStruct::DynamicFunctionObjectOffset
//      Struct()
extern "C" Q_DECL_EXPORT
QV4::Heap::DynamicFunctionObjectOffsetStruct *ritual_ZN3QV44Heap33DynamicFunctionObjectOffsetStructC1Ev() {
  return new QV4::Heap::DynamicFunctionObjectOffsetStruct();
}

//  QV4::Heap::DynamicFunctionObjectOffsetStruct::DynamicFunctionObjectOffset
//      Struct(const QV4::Heap::DynamicFunctionObjectOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::DynamicFunctionObjectOffsetStruct *ritual_ZN3QV44Heap33DynamicFunctionObjectOffsetStructC1ERKS1_(
    const QV4::Heap::DynamicFunctionObjectOffsetStruct *other) {
  return new QV4::Heap::DynamicFunctionObjectOffsetStruct(*other);
}

//  reads the data member VTable::Call
//      QV4::Heap::DynamicFunctionObjectOffsetStruct::jsCall
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV44Heap33DynamicFunctionObjectOffsetStruct6jsCall(
    QV4::Heap::DynamicFunctionObjectOffsetStruct *self) {
  return reinterpret_cast<void *>(self->jsCall);
}

//  writes the data member VTable::Call
//      QV4::Heap::DynamicFunctionObjectOffsetStruct::jsCall
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap33DynamicFunctionObjectOffsetStruct6jsCall(
    QV4::Heap::DynamicFunctionObjectOffsetStruct *self,
    void *value) {
  self->jsCall = reinterpret_cast<QV4::VTable::Call>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::DynamicFunctionObjectOffsetStruct, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_DynamicFunctionObjectOffsetStruct() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::DynamicFunctionObjectOffsetStruct>());
}
