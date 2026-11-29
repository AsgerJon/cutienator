//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4generatorobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4generatorobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::GeneratorObjectOffsetStruct::~GeneratorObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap27GeneratorObjectOffsetStructD1Ev(
    QV4::Heap::GeneratorObjectOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/6.12.0/QtQml/private/qv4stackframe_p.h>

//  QV4::Heap::GeneratorObjectOffsetStruct::GeneratorObjectOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::GeneratorObjectOffsetStruct *ritual_ZN3QV44Heap27GeneratorObjectOffsetStructC1Ev() {
  return new QV4::Heap::GeneratorObjectOffsetStruct();
}

//  QV4::Heap::GeneratorObjectOffsetStruct::GeneratorObjectOffsetStruct(const
//      QV4::Heap::GeneratorObjectOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::GeneratorObjectOffsetStruct *ritual_ZN3QV44Heap27GeneratorObjectOffsetStructC1ERKS1_(
    const QV4::Heap::GeneratorObjectOffsetStruct *other) {
  return new QV4::Heap::GeneratorObjectOffsetStruct(*other);
}

//  reads the data member GeneratorState
//      QV4::Heap::GeneratorObjectOffsetStruct::state
extern "C" Q_DECL_EXPORT
QV4::GeneratorState ritual_get_3QV44Heap27GeneratorObjectOffsetStruct5state(
    QV4::Heap::GeneratorObjectOffsetStruct *self) {
  return self->state;
}

//  writes the data member GeneratorState
//      QV4::Heap::GeneratorObjectOffsetStruct::state
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap27GeneratorObjectOffsetStruct5state(
    QV4::Heap::GeneratorObjectOffsetStruct *self,
    QV4::GeneratorState value) {
  self->state = value;
}

//  reads the data member JSTypesStackFrame
//      QV4::Heap::GeneratorObjectOffsetStruct::cppFrame
extern "C" Q_DECL_EXPORT
QV4::JSTypesStackFrame *ritual_get_3QV44Heap27GeneratorObjectOffsetStruct8cppFrame(
    QV4::Heap::GeneratorObjectOffsetStruct *self) {
  return &self->cppFrame;
}

//  writes the data member JSTypesStackFrame
//      QV4::Heap::GeneratorObjectOffsetStruct::cppFrame
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap27GeneratorObjectOffsetStruct8cppFrame(
    QV4::Heap::GeneratorObjectOffsetStruct *self,
    const QV4::JSTypesStackFrame *value) {
  self->cppFrame = *value;
}
