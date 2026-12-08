//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4argumentsobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4argumentsobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ArgumentsObjectOffsetStruct::~ArgumentsObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap27ArgumentsObjectOffsetStructD1Ev(
    QV4::Heap::ArgumentsObjectOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ArgumentsObjectOffsetStruct::ArgumentsObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::ArgumentsObjectOffsetStruct *ritual_ZN3QV44Heap27ArgumentsObjectOffsetStructC1Ev() {
  return new QV4::Heap::ArgumentsObjectOffsetStruct();
}

//  QV4::Heap::ArgumentsObjectOffsetStruct::ArgumentsObjectOffsetStruct(const
//      QV4::Heap::ArgumentsObjectOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ArgumentsObjectOffsetStruct *ritual_ZN3QV44Heap27ArgumentsObjectOffsetStructC1ERKS1_(
    const QV4::Heap::ArgumentsObjectOffsetStruct *other) {
  return new QV4::Heap::ArgumentsObjectOffsetStruct(*other);
}

//  reads the data member bool
//      QV4::Heap::ArgumentsObjectOffsetStruct::fullyCreated
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV44Heap27ArgumentsObjectOffsetStruct12fullyCreated(
    QV4::Heap::ArgumentsObjectOffsetStruct *self) {
  return self->fullyCreated;
}

//  writes the data member bool
//      QV4::Heap::ArgumentsObjectOffsetStruct::fullyCreated
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap27ArgumentsObjectOffsetStruct12fullyCreated(
    QV4::Heap::ArgumentsObjectOffsetStruct *self,
    bool value) {
  self->fullyCreated = value;
}

//  reads the data member uint
//      QV4::Heap::ArgumentsObjectOffsetStruct::argCount
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap27ArgumentsObjectOffsetStruct8argCount(
    QV4::Heap::ArgumentsObjectOffsetStruct *self) {
  return self->argCount;
}

//  writes the data member uint
//      QV4::Heap::ArgumentsObjectOffsetStruct::argCount
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap27ArgumentsObjectOffsetStruct8argCount(
    QV4::Heap::ArgumentsObjectOffsetStruct *self,
    uint value) {
  self->argCount = value;
}

//  reads the data member quint64
//      QV4::Heap::ArgumentsObjectOffsetStruct::mapped
extern "C" Q_DECL_EXPORT
quint64 ritual_get_3QV44Heap27ArgumentsObjectOffsetStruct6mapped(
    QV4::Heap::ArgumentsObjectOffsetStruct *self) {
  return self->mapped;
}

//  writes the data member quint64
//      QV4::Heap::ArgumentsObjectOffsetStruct::mapped
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap27ArgumentsObjectOffsetStruct6mapped(
    QV4::Heap::ArgumentsObjectOffsetStruct *self,
    quint64 value) {
  self->mapped = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::ArgumentsObjectOffsetStruct, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_ArgumentsObjectOffsetStruct() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::ArgumentsObjectOffsetStruct>());
}
