//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RequiredProperties::~RequiredProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN18RequiredPropertiesD1Ev(RequiredProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  RequiredProperties::RequiredProperties()
extern "C" Q_DECL_EXPORT
RequiredProperties *ritual_ZN18RequiredPropertiesC1Ev() {
  return new RequiredProperties();
}

//  RequiredProperties::RequiredProperties(const RequiredProperties &other)
extern "C" Q_DECL_EXPORT
RequiredProperties *ritual_ZN18RequiredPropertiesC1ERKS_(
    const RequiredProperties *other) {
  return new RequiredProperties(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RequiredProperties, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RequiredProperties() {
  return new QMetaType(QMetaType::fromType<RequiredProperties>());
}
