//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qanimationjobutil_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qanimationjobutil_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  SelfDeletable::~SelfDeletable()
extern "C" Q_DECL_EXPORT
void ritual_ZN13SelfDeletableD1Ev(SelfDeletable *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)

//  SelfDeletable::SelfDeletable()
extern "C" Q_DECL_EXPORT
SelfDeletable *ritual_ZN13SelfDeletableC1Ev() {
  return new SelfDeletable();
}

//  SelfDeletable::SelfDeletable(const SelfDeletable &other)
extern "C" Q_DECL_EXPORT
SelfDeletable *ritual_ZN13SelfDeletableC1ERKS_(const SelfDeletable *other) {
  return new SelfDeletable(*other);
}

#endif  // QT_CONFIG(qml_animation)
#endif  // QT_CONFIG(qml_animation)
