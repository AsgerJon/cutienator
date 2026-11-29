//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlBoolForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlBoolForeign20qt_qmlMarker_foreignEv(
    QQmlBoolForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlBoolForeign::~QQmlBoolForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlBoolForeignD1Ev(QQmlBoolForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlBoolForeign::QQmlBoolForeign()
extern "C" Q_DECL_EXPORT
QQmlBoolForeign *ritual_ZN15QQmlBoolForeignC1Ev() {
  return new QQmlBoolForeign();
}

//  QQmlBoolForeign::QQmlBoolForeign(const QQmlBoolForeign &other)
extern "C" Q_DECL_EXPORT
QQmlBoolForeign *ritual_ZN15QQmlBoolForeignC1ERKS_(
    const QQmlBoolForeign *other) {
  return new QQmlBoolForeign(*other);
}
