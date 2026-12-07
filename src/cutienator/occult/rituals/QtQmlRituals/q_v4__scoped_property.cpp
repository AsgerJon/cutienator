//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4scopedvalue_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4scopedvalue_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ScopedProperty::ScopedProperty(Scope &scope)
extern "C" Q_DECL_EXPORT
QV4::ScopedProperty *ritual_ZN3QV414ScopedPropertyC1ERNS_5ScopeE(
    QV4::Scope *scope) {
  return new QV4::ScopedProperty(*scope);
}

//  Property *QV4::ScopedProperty::operator->()
extern "C" Q_DECL_EXPORT
QV4::Property *ritual_ZN3QV414ScopedPropertyptEv(QV4::ScopedProperty *self) {
  return self->operator->();
}

//  const Property *QV4::ScopedProperty::operator const QV4::Property *()
//      const
extern "C" Q_DECL_EXPORT
const QV4::Property *ritual_ZNK3QV414ScopedPropertycvPKNS_8PropertyEEv(
    const QV4::ScopedProperty *self) {
  return self->operator const QV4::Property *();
}

//  Property *QV4::ScopedProperty::operator QV4::Property *()
extern "C" Q_DECL_EXPORT
QV4::Property *ritual_ZN3QV414ScopedPropertycvPNS_8PropertyEEv(
    QV4::ScopedProperty *self) {
  return self->operator QV4::Property *();
}

//  QV4::ScopedProperty::~ScopedProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414ScopedPropertyD1Ev(QV4::ScopedProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::ScopedProperty::ScopedProperty(const QV4::ScopedProperty &other)
extern "C" Q_DECL_EXPORT
QV4::ScopedProperty *ritual_ZN3QV414ScopedPropertyC1ERKS0_(
    const QV4::ScopedProperty *other) {
  return new QV4::ScopedProperty(*other);
}

//  reads the data member Property * QV4::ScopedProperty::property
extern "C" Q_DECL_EXPORT
QV4::Property *ritual_get_3QV414ScopedProperty8property(
    QV4::ScopedProperty *self) {
  return self->property;
}

//  writes the data member Property * QV4::ScopedProperty::property
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414ScopedProperty8property(
    QV4::ScopedProperty *self,
    QV4::Property *value) {
  self->property = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ScopedProperty, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ScopedProperty() {
  return new QMetaType(QMetaType::fromType<QV4::ScopedProperty>());
}
