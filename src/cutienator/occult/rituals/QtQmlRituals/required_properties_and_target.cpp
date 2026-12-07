//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RequiredPropertiesAndTarget::RequiredPropertiesAndTarget(QObject *target)
extern "C" Q_DECL_EXPORT
RequiredPropertiesAndTarget *ritual_ZN27RequiredPropertiesAndTargetC1EP7QObject(
    QObject *target) {
  return new RequiredPropertiesAndTarget(target);
}

//  RequiredPropertiesAndTarget::RequiredPropertiesAndTarget(const
//      RequiredPropertiesAndTarget &a0)
extern "C" Q_DECL_EXPORT
RequiredPropertiesAndTarget *ritual_ZN27RequiredPropertiesAndTargetC1ERKS_(
    const RequiredPropertiesAndTarget *a0) {
  return new RequiredPropertiesAndTarget(*a0);
}

//  RequiredPropertiesAndTarget::RequiredPropertiesAndTarget(RequiredProperti
//      esAndTarget &&a0)
extern "C" Q_DECL_EXPORT
RequiredPropertiesAndTarget *ritual_ZN27RequiredPropertiesAndTargetC1EOS_(
    RequiredPropertiesAndTarget *a0) {
  return new RequiredPropertiesAndTarget(std::move(*a0));
}

//  RequiredPropertiesAndTarget &RequiredPropertiesAndTarget::operator=(const
//      RequiredPropertiesAndTarget &a0)
extern "C" Q_DECL_EXPORT
RequiredPropertiesAndTarget *ritual_ZN27RequiredPropertiesAndTargetaSERKS_(
    RequiredPropertiesAndTarget *self,
    const RequiredPropertiesAndTarget *a0) {
  return &(self->operator=(*a0));
}

//  RequiredPropertiesAndTarget
//      &RequiredPropertiesAndTarget::operator=(RequiredPropertiesAndTarget
//      &&a0)
extern "C" Q_DECL_EXPORT
RequiredPropertiesAndTarget *ritual_ZN27RequiredPropertiesAndTargetaSEOS_(
    RequiredPropertiesAndTarget *self,
    RequiredPropertiesAndTarget *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  RequiredPropertiesAndTarget::~RequiredPropertiesAndTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN27RequiredPropertiesAndTargetD1Ev(
    RequiredPropertiesAndTarget *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QObject * RequiredPropertiesAndTarget::target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_27RequiredPropertiesAndTarget6target(
    RequiredPropertiesAndTarget *self) {
  return self->target;
}

//  writes the data member QObject * RequiredPropertiesAndTarget::target
extern "C" Q_DECL_EXPORT
void ritual_set_27RequiredPropertiesAndTarget6target(
    RequiredPropertiesAndTarget *self,
    QObject *value) {
  self->target = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RequiredPropertiesAndTarget, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RequiredPropertiesAndTarget() {
  return new QMetaType(QMetaType::fromType<RequiredPropertiesAndTarget>());
}
