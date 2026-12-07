//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4generatorobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4generatorobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::GeneratorObjectData::~GeneratorObjectData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap19GeneratorObjectDataD1Ev(
    QV4::Heap::GeneratorObjectData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4stackframe_p.h>

//  QV4::Heap::GeneratorObjectData::GeneratorObjectData()
extern "C" Q_DECL_EXPORT
QV4::Heap::GeneratorObjectData *ritual_ZN3QV44Heap19GeneratorObjectDataC1Ev() {
  return new QV4::Heap::GeneratorObjectData();
}

//  QV4::Heap::GeneratorObjectData::GeneratorObjectData(const
//      QV4::Heap::GeneratorObjectData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::GeneratorObjectData *ritual_ZN3QV44Heap19GeneratorObjectDataC1ERKS1_(
    const QV4::Heap::GeneratorObjectData *other) {
  return new QV4::Heap::GeneratorObjectData(*other);
}

//  reads the data member GeneratorState
//      QV4::Heap::GeneratorObjectData::state
extern "C" Q_DECL_EXPORT
QV4::GeneratorState ritual_get_3QV44Heap19GeneratorObjectData5state(
    QV4::Heap::GeneratorObjectData *self) {
  return self->state;
}

//  writes the data member GeneratorState
//      QV4::Heap::GeneratorObjectData::state
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap19GeneratorObjectData5state(
    QV4::Heap::GeneratorObjectData *self,
    QV4::GeneratorState value) {
  self->state = value;
}

//  reads the data member JSTypesStackFrame
//      QV4::Heap::GeneratorObjectData::cppFrame
extern "C" Q_DECL_EXPORT
QV4::JSTypesStackFrame *ritual_get_3QV44Heap19GeneratorObjectData8cppFrame(
    QV4::Heap::GeneratorObjectData *self) {
  return &self->cppFrame;
}

//  writes the data member JSTypesStackFrame
//      QV4::Heap::GeneratorObjectData::cppFrame
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap19GeneratorObjectData8cppFrame(
    QV4::Heap::GeneratorObjectData *self,
    const QV4::JSTypesStackFrame *value) {
  self->cppFrame = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::GeneratorObjectData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_GeneratorObjectData() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::GeneratorObjectData>());
}
