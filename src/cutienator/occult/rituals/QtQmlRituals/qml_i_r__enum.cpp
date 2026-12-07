//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QmlIR::Enum::enumValueCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QmlIR4Enum14enumValueCountEv(const QmlIR::Enum *self) {
  return self->enumValueCount();
}

//  QmlIR::Enum::~Enum()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR4EnumD1Ev(QmlIR::Enum *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4compileddata_p.h>

//  QmlIR::Enum::Enum()
extern "C" Q_DECL_EXPORT
QmlIR::Enum *ritual_ZN5QmlIR4EnumC1Ev() {
  return new QmlIR::Enum();
}

//  QmlIR::Enum::Enum(const QmlIR::Enum &other)
extern "C" Q_DECL_EXPORT
QmlIR::Enum *ritual_ZN5QmlIR4EnumC1ERKS0_(const QmlIR::Enum *other) {
  return new QmlIR::Enum(*other);
}

//  reads the data member int QmlIR::Enum::nameIndex
extern "C" Q_DECL_EXPORT
int ritual_get_5QmlIR4Enum9nameIndex(QmlIR::Enum *self) {
  return self->nameIndex;
}

//  writes the data member int QmlIR::Enum::nameIndex
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR4Enum9nameIndex(QmlIR::Enum *self, int value) {
  self->nameIndex = value;
}

//  reads the data member QV4::CompiledData::Location QmlIR::Enum::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_5QmlIR4Enum8location(
    QmlIR::Enum *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location QmlIR::Enum::location
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR4Enum8location(
    QmlIR::Enum *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member Enum * QmlIR::Enum::next
extern "C" Q_DECL_EXPORT
QmlIR::Enum *ritual_get_5QmlIR4Enum4next(QmlIR::Enum *self) {
  return self->next;
}

//  writes the data member Enum * QmlIR::Enum::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR4Enum4next(QmlIR::Enum *self, QmlIR::Enum *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::Enum, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_Enum() {
  return new QMetaType(QMetaType::fromType<QmlIR::Enum>());
}
