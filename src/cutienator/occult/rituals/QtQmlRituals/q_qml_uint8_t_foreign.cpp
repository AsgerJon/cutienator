//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUint8TForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlUint8TForeign20qt_qmlMarker_foreignEv(
    QQmlUint8TForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUint8TForeign::~QQmlUint8TForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlUint8TForeignD1Ev(QQmlUint8TForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUint8TForeign::QQmlUint8TForeign()
extern "C" Q_DECL_EXPORT
QQmlUint8TForeign *ritual_ZN17QQmlUint8TForeignC1Ev() {
  return new QQmlUint8TForeign();
}

//  QQmlUint8TForeign::QQmlUint8TForeign(const QQmlUint8TForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUint8TForeign *ritual_ZN17QQmlUint8TForeignC1ERKS_(
    const QQmlUint8TForeign *other) {
  return new QQmlUint8TForeign(*other);
}
