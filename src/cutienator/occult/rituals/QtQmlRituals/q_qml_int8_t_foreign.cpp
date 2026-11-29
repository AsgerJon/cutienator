//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlInt8TForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlInt8TForeign20qt_qmlMarker_foreignEv(
    QQmlInt8TForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlInt8TForeign::~QQmlInt8TForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlInt8TForeignD1Ev(QQmlInt8TForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlInt8TForeign::QQmlInt8TForeign()
extern "C" Q_DECL_EXPORT
QQmlInt8TForeign *ritual_ZN16QQmlInt8TForeignC1Ev() {
  return new QQmlInt8TForeign();
}

//  QQmlInt8TForeign::QQmlInt8TForeign(const QQmlInt8TForeign &other)
extern "C" Q_DECL_EXPORT
QQmlInt8TForeign *ritual_ZN16QQmlInt8TForeignC1ERKS_(
    const QQmlInt8TForeign *other) {
  return new QQmlInt8TForeign(*other);
}
