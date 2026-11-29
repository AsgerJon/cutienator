//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlDateForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlDateForeign20qt_qmlMarker_foreignEv(
    QQmlDateForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlDateForeign::~QQmlDateForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlDateForeignD1Ev(QQmlDateForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlDateForeign::QQmlDateForeign()
extern "C" Q_DECL_EXPORT
QQmlDateForeign *ritual_ZN15QQmlDateForeignC1Ev() {
  return new QQmlDateForeign();
}

//  QQmlDateForeign::QQmlDateForeign(const QQmlDateForeign &other)
extern "C" Q_DECL_EXPORT
QQmlDateForeign *ritual_ZN15QQmlDateForeignC1ERKS_(
    const QQmlDateForeign *other) {
  return new QQmlDateForeign(*other);
}
