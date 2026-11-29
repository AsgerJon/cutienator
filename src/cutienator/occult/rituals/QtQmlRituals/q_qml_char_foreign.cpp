//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlCharForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlCharForeign20qt_qmlMarker_foreignEv(
    QQmlCharForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlCharForeign::~QQmlCharForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlCharForeignD1Ev(QQmlCharForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlCharForeign::QQmlCharForeign()
extern "C" Q_DECL_EXPORT
QQmlCharForeign *ritual_ZN15QQmlCharForeignC1Ev() {
  return new QQmlCharForeign();
}

//  QQmlCharForeign::QQmlCharForeign(const QQmlCharForeign &other)
extern "C" Q_DECL_EXPORT
QQmlCharForeign *ritual_ZN15QQmlCharForeignC1ERKS_(
    const QQmlCharForeign *other) {
  return new QQmlCharForeign(*other);
}
