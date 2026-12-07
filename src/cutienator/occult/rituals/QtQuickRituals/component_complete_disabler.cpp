//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdesignersupport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_designer)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignersupport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ComponentCompleteDisabler::ComponentCompleteDisabler()
extern "C" Q_DECL_EXPORT
ComponentCompleteDisabler *ritual_ZN25ComponentCompleteDisablerC1Ev() {
  return new ComponentCompleteDisabler();
}

//  ComponentCompleteDisabler::~ComponentCompleteDisabler()
extern "C" Q_DECL_EXPORT
void ritual_ZN25ComponentCompleteDisablerD1Ev(
    ComponentCompleteDisabler *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_designer)

//  ComponentCompleteDisabler::ComponentCompleteDisabler(const
//      ComponentCompleteDisabler &other)
extern "C" Q_DECL_EXPORT
ComponentCompleteDisabler *ritual_ZN25ComponentCompleteDisablerC1ERKS_(
    const ComponentCompleteDisabler *other) {
  return new ComponentCompleteDisabler(*other);
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_designer)

//  the QMetaType of ComponentCompleteDisabler, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ComponentCompleteDisabler() {
  return new QMetaType(QMetaType::fromType<ComponentCompleteDisabler>());
}

#endif  // QT_CONFIG(quick_designer)
