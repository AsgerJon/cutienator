//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::Property::~Property()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR8PropertyD1Ev(QmlIR::Property *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmlIR::Property::Property()
extern "C" Q_DECL_EXPORT
QmlIR::Property *ritual_ZN5QmlIR8PropertyC1Ev() {
  return new QmlIR::Property();
}

//  QmlIR::Property::Property(const QmlIR::Property &other)
extern "C" Q_DECL_EXPORT
QmlIR::Property *ritual_ZN5QmlIR8PropertyC1ERKS0_(
    const QmlIR::Property *other) {
  return new QmlIR::Property(*other);
}

//  reads the data member Property * QmlIR::Property::next
extern "C" Q_DECL_EXPORT
QmlIR::Property *ritual_get_5QmlIR8Property4next(QmlIR::Property *self) {
  return self->next;
}

//  writes the data member Property * QmlIR::Property::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR8Property4next(
    QmlIR::Property *self,
    QmlIR::Property *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::Property, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_Property() {
  return new QMetaType(QMetaType::fromType<QmlIR::Property>());
}
