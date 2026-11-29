//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUint64TForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlUint64TForeign20qt_qmlMarker_foreignEv(
    QQmlUint64TForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUint64TForeign::~QQmlUint64TForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlUint64TForeignD1Ev(QQmlUint64TForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUint64TForeign::QQmlUint64TForeign()
extern "C" Q_DECL_EXPORT
QQmlUint64TForeign *ritual_ZN18QQmlUint64TForeignC1Ev() {
  return new QQmlUint64TForeign();
}

//  QQmlUint64TForeign::QQmlUint64TForeign(const QQmlUint64TForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUint64TForeign *ritual_ZN18QQmlUint64TForeignC1ERKS_(
    const QQmlUint64TForeign *other) {
  return new QQmlUint64TForeign(*other);
}
