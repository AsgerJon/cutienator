//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlLongForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlLongForeign20qt_qmlMarker_foreignEv(
    QQmlLongForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlLongForeign::~QQmlLongForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlLongForeignD1Ev(QQmlLongForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlLongForeign::QQmlLongForeign()
extern "C" Q_DECL_EXPORT
QQmlLongForeign *ritual_ZN15QQmlLongForeignC1Ev() {
  return new QQmlLongForeign();
}

//  QQmlLongForeign::QQmlLongForeign(const QQmlLongForeign &other)
extern "C" Q_DECL_EXPORT
QQmlLongForeign *ritual_ZN15QQmlLongForeignC1ERKS_(
    const QQmlLongForeign *other) {
  return new QQmlLongForeign(*other);
}
