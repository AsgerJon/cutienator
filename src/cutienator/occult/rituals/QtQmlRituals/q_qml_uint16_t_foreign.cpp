//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUint16TForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlUint16TForeign20qt_qmlMarker_foreignEv(
    QQmlUint16TForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUint16TForeign::~QQmlUint16TForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlUint16TForeignD1Ev(QQmlUint16TForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUint16TForeign::QQmlUint16TForeign()
extern "C" Q_DECL_EXPORT
QQmlUint16TForeign *ritual_ZN18QQmlUint16TForeignC1Ev() {
  return new QQmlUint16TForeign();
}

//  QQmlUint16TForeign::QQmlUint16TForeign(const QQmlUint16TForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUint16TForeign *ritual_ZN18QQmlUint16TForeignC1ERKS_(
    const QQmlUint16TForeign *other) {
  return new QQmlUint16TForeign(*other);
}
