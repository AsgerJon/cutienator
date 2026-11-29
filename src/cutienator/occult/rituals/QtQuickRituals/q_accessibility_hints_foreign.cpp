//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAccessibilityHintsForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibilityHintsForeign20qt_qmlMarker_foreignEv(
    QAccessibilityHintsForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAccessibilityHintsForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibilityHintsForeign22qt_qmlMarker_anonymousEv(
    QAccessibilityHintsForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  QAccessibilityHintsForeign::~QAccessibilityHintsForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibilityHintsForeignD1Ev(
    QAccessibilityHintsForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAccessibilityHintsForeign::QAccessibilityHintsForeign()
extern "C" Q_DECL_EXPORT
QAccessibilityHintsForeign *ritual_ZN26QAccessibilityHintsForeignC1Ev() {
  return new QAccessibilityHintsForeign();
}

//  QAccessibilityHintsForeign::QAccessibilityHintsForeign(const
//      QAccessibilityHintsForeign &other)
extern "C" Q_DECL_EXPORT
QAccessibilityHintsForeign *ritual_ZN26QAccessibilityHintsForeignC1ERKS_(
    const QAccessibilityHintsForeign *other) {
  return new QAccessibilityHintsForeign(*other);
}
