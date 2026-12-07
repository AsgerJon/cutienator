//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const Import *QV4::CompiledData::QmlUnit::importAt(int idx) const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Import *ritual_ZNK3QV412CompiledData7QmlUnit8importAtEi(
    const QV4::CompiledData::QmlUnit *self,
    int idx) {
  return self->importAt(idx);
}

//  const Object *QV4::CompiledData::QmlUnit::objectAt(int idx) const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Object *ritual_ZNK3QV412CompiledData7QmlUnit8objectAtEi(
    const QV4::CompiledData::QmlUnit *self,
    int idx) {
  return self->objectAt(idx);
}

//  QV4::CompiledData::QmlUnit::~QmlUnit()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData7QmlUnitD1Ev(
    QV4::CompiledData::QmlUnit *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::QmlUnit::QmlUnit()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::QmlUnit *ritual_ZN3QV412CompiledData7QmlUnitC1Ev() {
  return new QV4::CompiledData::QmlUnit();
}

//  QV4::CompiledData::QmlUnit::QmlUnit(const QV4::CompiledData::QmlUnit
//      &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::QmlUnit *ritual_ZN3QV412CompiledData7QmlUnitC1ERKS1_(
    const QV4::CompiledData::QmlUnit *other) {
  return new QV4::CompiledData::QmlUnit(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::QmlUnit, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_QmlUnit() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::QmlUnit>());
}
