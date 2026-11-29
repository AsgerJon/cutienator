//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlStringForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlStringForeign20qt_qmlMarker_foreignEv(
    QQmlStringForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlStringForeign::~QQmlStringForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlStringForeignD1Ev(QQmlStringForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlStringForeign::QQmlStringForeign()
extern "C" Q_DECL_EXPORT
QQmlStringForeign *ritual_ZN17QQmlStringForeignC1Ev() {
  return new QQmlStringForeign();
}

//  QQmlStringForeign::QQmlStringForeign(const QQmlStringForeign &other)
extern "C" Q_DECL_EXPORT
QQmlStringForeign *ritual_ZN17QQmlStringForeignC1ERKS_(
    const QQmlStringForeign *other) {
  return new QQmlStringForeign(*other);
}
