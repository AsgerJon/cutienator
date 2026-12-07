//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtPrivate::CurrentCompatPropertyThief::CurrentCompatPropertyThief(QBindin
//      gStatus *status)
extern "C" Q_DECL_EXPORT
QtPrivate::CurrentCompatPropertyThief *ritual_ZN9QtPrivate26CurrentCompatPropertyThiefC1EP14QBindingStatus(
    QBindingStatus *status) {
  return new QtPrivate::CurrentCompatPropertyThief(status);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::CurrentCompatPropertyThief, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_CurrentCompatPropertyThief() {
  return new QMetaType(QMetaType::fromType<QtPrivate::CurrentCompatPropertyThief>());
}
