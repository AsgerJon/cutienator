//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/qglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(validator)
#if QT_CONFIG(regularexpression)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QRegularExpressionValidatorForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRegularExpressionValidatorForeign20qt_qmlMarker_foreignEv(
    QRegularExpressionValidatorForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QRegularExpressionValidatorForeign::~QRegularExpressionValidatorForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRegularExpressionValidatorForeignD1Ev(
    QRegularExpressionValidatorForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(validator)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(validator)
#if QT_CONFIG(regularexpression)

//  QRegularExpressionValidatorForeign::QRegularExpressionValidatorForeign()
extern "C" Q_DECL_EXPORT
QRegularExpressionValidatorForeign *ritual_ZN34QRegularExpressionValidatorForeignC1Ev() {
  return new QRegularExpressionValidatorForeign();
}

//  QRegularExpressionValidatorForeign::QRegularExpressionValidatorForeign(co
//      nst QRegularExpressionValidatorForeign &other)
extern "C" Q_DECL_EXPORT
QRegularExpressionValidatorForeign *ritual_ZN34QRegularExpressionValidatorForeignC1ERKS_(
    const QRegularExpressionValidatorForeign *other) {
  return new QRegularExpressionValidatorForeign(*other);
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(validator)
