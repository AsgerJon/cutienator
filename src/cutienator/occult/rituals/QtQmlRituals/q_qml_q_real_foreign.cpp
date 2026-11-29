//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQRealForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQRealForeign20qt_qmlMarker_foreignEv(
    QQmlQRealForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQRealForeign::~QQmlQRealForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQRealForeignD1Ev(QQmlQRealForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQRealForeign::QQmlQRealForeign()
extern "C" Q_DECL_EXPORT
QQmlQRealForeign *ritual_ZN16QQmlQRealForeignC1Ev() {
  return new QQmlQRealForeign();
}

//  QQmlQRealForeign::QQmlQRealForeign(const QQmlQRealForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQRealForeign *ritual_ZN16QQmlQRealForeignC1ERKS_(
    const QQmlQRealForeign *other) {
  return new QQmlQRealForeign(*other);
}
