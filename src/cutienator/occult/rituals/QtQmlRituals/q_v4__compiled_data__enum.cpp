//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const EnumValue *QV4::CompiledData::Enum::enumValueAt(int idx) const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::EnumValue *ritual_ZNK3QV412CompiledData4Enum11enumValueAtEi(
    const QV4::CompiledData::Enum *self,
    int idx) {
  return self->enumValueAt(idx);
}

//  int QV4::CompiledData::Enum::calculateSize(int nEnumValues)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV412CompiledData4Enum13calculateSizeEi(int nEnumValues) {
  return QV4::CompiledData::Enum::calculateSize(nEnumValues);
}

//  const EnumValue *QV4::CompiledData::Enum::enumValuesBegin() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::EnumValue *ritual_ZNK3QV412CompiledData4Enum15enumValuesBeginEv(
    const QV4::CompiledData::Enum *self) {
  return self->enumValuesBegin();
}

//  const EnumValue *QV4::CompiledData::Enum::enumValuesEnd() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::EnumValue *ritual_ZNK3QV412CompiledData4Enum13enumValuesEndEv(
    const QV4::CompiledData::Enum *self) {
  return self->enumValuesEnd();
}

//  int QV4::CompiledData::Enum::enumValueCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV412CompiledData4Enum14enumValueCountEv(
    const QV4::CompiledData::Enum *self) {
  return self->enumValueCount();
}

//  QV4::CompiledData::Enum::~Enum()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData4EnumD1Ev(QV4::CompiledData::Enum *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::Enum::Enum()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Enum *ritual_ZN3QV412CompiledData4EnumC1Ev() {
  return new QV4::CompiledData::Enum();
}

//  QV4::CompiledData::Enum::Enum(const QV4::CompiledData::Enum &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Enum *ritual_ZN3QV412CompiledData4EnumC1ERKS1_(
    const QV4::CompiledData::Enum *other) {
  return new QV4::CompiledData::Enum(*other);
}

//  reads the data member Location QV4::CompiledData::Enum::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData4Enum8location(
    QV4::CompiledData::Enum *self) {
  return &self->location;
}

//  writes the data member Location QV4::CompiledData::Enum::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData4Enum8location(
    QV4::CompiledData::Enum *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::Enum, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_Enum() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::Enum>());
}
