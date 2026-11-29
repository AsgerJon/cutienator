//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(validator)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QValidatorForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QValidatorForeign20qt_qmlMarker_foreignEv(
    QValidatorForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QValidatorForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QValidatorForeign22qt_qmlMarker_anonymousEv(
    QValidatorForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  QValidatorForeign::~QValidatorForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QValidatorForeignD1Ev(QValidatorForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(validator)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(validator)

//  QValidatorForeign::QValidatorForeign()
extern "C" Q_DECL_EXPORT
QValidatorForeign *ritual_ZN17QValidatorForeignC1Ev() {
  return new QValidatorForeign();
}

//  QValidatorForeign::QValidatorForeign(const QValidatorForeign &other)
extern "C" Q_DECL_EXPORT
QValidatorForeign *ritual_ZN17QValidatorForeignC1ERKS_(
    const QValidatorForeign *other) {
  return new QValidatorForeign(*other);
}

#endif  // QT_CONFIG(validator)
