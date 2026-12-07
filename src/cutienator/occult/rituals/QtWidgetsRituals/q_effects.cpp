//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qeffects_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(effects)
#if QT_CONFIG(effects)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qeffects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QEffects::~QEffects()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QEffectsD1Ev(QEffects *self) {
  delete self;
}

#endif  // QT_CONFIG(effects)
#endif  // QT_CONFIG(effects)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(effects)
#if QT_CONFIG(effects)

//  QEffects::QEffects()
extern "C" Q_DECL_EXPORT
QEffects *ritual_ZN8QEffectsC1Ev() {
  return new QEffects();
}

//  QEffects::QEffects(const QEffects &other)
extern "C" Q_DECL_EXPORT
QEffects *ritual_ZN8QEffectsC1ERKS_(const QEffects *other) {
  return new QEffects(*other);
}

#endif  // QT_CONFIG(effects)
#endif  // QT_CONFIG(effects)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(effects)
#if QT_CONFIG(effects)

//  the QMetaType of QEffects, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEffects() {
  return new QMetaType(QMetaType::fromType<QEffects>());
}

#endif  // QT_CONFIG(effects)
#endif  // QT_CONFIG(effects)
