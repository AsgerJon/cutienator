//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUint32TForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlUint32TForeign20qt_qmlMarker_foreignEv(
    QQmlUint32TForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUint32TForeign::~QQmlUint32TForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlUint32TForeignD1Ev(QQmlUint32TForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUint32TForeign::QQmlUint32TForeign()
extern "C" Q_DECL_EXPORT
QQmlUint32TForeign *ritual_ZN18QQmlUint32TForeignC1Ev() {
  return new QQmlUint32TForeign();
}

//  QQmlUint32TForeign::QQmlUint32TForeign(const QQmlUint32TForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUint32TForeign *ritual_ZN18QQmlUint32TForeignC1ERKS_(
    const QQmlUint32TForeign *other) {
  return new QQmlUint32TForeign(*other);
}
