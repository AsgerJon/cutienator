//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(regularexpression)
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlRegexpForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRegexpForeign20qt_qmlMarker_foreignEv(
    QQmlRegexpForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlRegexpForeign::~QQmlRegexpForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRegexpForeignD1Ev(QQmlRegexpForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(regularexpression)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(regularexpression)

//  QQmlRegexpForeign::QQmlRegexpForeign()
extern "C" Q_DECL_EXPORT
QQmlRegexpForeign *ritual_ZN17QQmlRegexpForeignC1Ev() {
  return new QQmlRegexpForeign();
}

//  QQmlRegexpForeign::QQmlRegexpForeign(const QQmlRegexpForeign &other)
extern "C" Q_DECL_EXPORT
QQmlRegexpForeign *ritual_ZN17QQmlRegexpForeignC1ERKS_(
    const QQmlRegexpForeign *other) {
  return new QQmlRegexpForeign(*other);
}

#endif  // QT_CONFIG(regularexpression)
