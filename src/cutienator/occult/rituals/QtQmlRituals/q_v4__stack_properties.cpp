//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4stacklimits_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4stacklimits_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::StackProperties::~StackProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415StackPropertiesD1Ev(QV4::StackProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::StackProperties::StackProperties()
extern "C" Q_DECL_EXPORT
QV4::StackProperties *ritual_ZN3QV415StackPropertiesC1Ev() {
  return new QV4::StackProperties();
}

//  QV4::StackProperties::StackProperties(const QV4::StackProperties &other)
extern "C" Q_DECL_EXPORT
QV4::StackProperties *ritual_ZN3QV415StackPropertiesC1ERKS0_(
    const QV4::StackProperties *other) {
  return new QV4::StackProperties(*other);
}

//  reads the data member const void * QV4::StackProperties::base
extern "C" Q_DECL_EXPORT
const void *ritual_get_3QV415StackProperties4base(
    QV4::StackProperties *self) {
  return self->base;
}

//  writes the data member const void * QV4::StackProperties::base
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415StackProperties4base(
    QV4::StackProperties *self,
    const void *value) {
  self->base = value;
}

//  reads the data member const void * QV4::StackProperties::softLimit
extern "C" Q_DECL_EXPORT
const void *ritual_get_3QV415StackProperties9softLimit(
    QV4::StackProperties *self) {
  return self->softLimit;
}

//  writes the data member const void * QV4::StackProperties::softLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415StackProperties9softLimit(
    QV4::StackProperties *self,
    const void *value) {
  self->softLimit = value;
}

//  reads the data member const void * QV4::StackProperties::hardLimit
extern "C" Q_DECL_EXPORT
const void *ritual_get_3QV415StackProperties9hardLimit(
    QV4::StackProperties *self) {
  return self->hardLimit;
}

//  writes the data member const void * QV4::StackProperties::hardLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415StackProperties9hardLimit(
    QV4::StackProperties *self,
    const void *value) {
  self->hardLimit = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::StackProperties, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_StackProperties() {
  return new QMetaType(QMetaType::fromType<QV4::StackProperties>());
}
