//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::InlineComponentData::InlineComponentData()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::InlineComponentData *ritual_ZN3QV412CompiledData19InlineComponentDataC1Ev() {
  return new QV4::CompiledData::InlineComponentData();
}

//  QV4::CompiledData::InlineComponentData::InlineComponentData(const
//      QQmlType &qmlType, int objectIndex, int nameIndex)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::InlineComponentData *ritual_ZN3QV412CompiledData19InlineComponentDataC1ERK8QQmlTypeii(
    const QQmlType *qmlType,
    int objectIndex,
    int nameIndex) {
  return new QV4::CompiledData::InlineComponentData(
      *qmlType,
      objectIndex,
      nameIndex);
}

//  QV4::CompiledData::InlineComponentData::~InlineComponentData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData19InlineComponentDataD1Ev(
    QV4::CompiledData::InlineComponentData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::InlineComponentData::InlineComponentData(const
//      QV4::CompiledData::InlineComponentData &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::InlineComponentData *ritual_ZN3QV412CompiledData19InlineComponentDataC1ERKS1_(
    const QV4::CompiledData::InlineComponentData *other) {
  return new QV4::CompiledData::InlineComponentData(*other);
}

//  reads the data member QQmlType
//      QV4::CompiledData::InlineComponentData::qmlType
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_3QV412CompiledData19InlineComponentData7qmlType(
    QV4::CompiledData::InlineComponentData *self) {
  return &self->qmlType;
}

//  writes the data member QQmlType
//      QV4::CompiledData::InlineComponentData::qmlType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData19InlineComponentData7qmlType(
    QV4::CompiledData::InlineComponentData *self,
    const QQmlType *value) {
  self->qmlType = *value;
}

//  reads the data member int
//      QV4::CompiledData::InlineComponentData::objectIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV412CompiledData19InlineComponentData11objectIndex(
    QV4::CompiledData::InlineComponentData *self) {
  return self->objectIndex;
}

//  writes the data member int
//      QV4::CompiledData::InlineComponentData::objectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData19InlineComponentData11objectIndex(
    QV4::CompiledData::InlineComponentData *self,
    int value) {
  self->objectIndex = value;
}

//  reads the data member int
//      QV4::CompiledData::InlineComponentData::nameIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV412CompiledData19InlineComponentData9nameIndex(
    QV4::CompiledData::InlineComponentData *self) {
  return self->nameIndex;
}

//  writes the data member int
//      QV4::CompiledData::InlineComponentData::nameIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData19InlineComponentData9nameIndex(
    QV4::CompiledData::InlineComponentData *self,
    int value) {
  self->nameIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::InlineComponentData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_InlineComponentData() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::InlineComponentData>());
}
