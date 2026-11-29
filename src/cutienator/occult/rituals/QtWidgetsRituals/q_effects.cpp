//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qeffects_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(effects)
#if QT_CONFIG(effects)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qeffects_p.h>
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
