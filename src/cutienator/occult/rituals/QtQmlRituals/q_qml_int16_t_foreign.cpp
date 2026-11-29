//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlInt16TForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlInt16TForeign20qt_qmlMarker_foreignEv(
    QQmlInt16TForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlInt16TForeign::~QQmlInt16TForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlInt16TForeignD1Ev(QQmlInt16TForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlInt16TForeign::QQmlInt16TForeign()
extern "C" Q_DECL_EXPORT
QQmlInt16TForeign *ritual_ZN17QQmlInt16TForeignC1Ev() {
  return new QQmlInt16TForeign();
}

//  QQmlInt16TForeign::QQmlInt16TForeign(const QQmlInt16TForeign &other)
extern "C" Q_DECL_EXPORT
QQmlInt16TForeign *ritual_ZN17QQmlInt16TForeignC1ERKS_(
    const QQmlInt16TForeign *other) {
  return new QQmlInt16TForeign(*other);
}
