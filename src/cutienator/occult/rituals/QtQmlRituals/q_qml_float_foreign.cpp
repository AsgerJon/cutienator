//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlFloatForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlFloatForeign22qt_qmlMarker_anonymousEv(
    QQmlFloatForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlFloatForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlFloatForeign20qt_qmlMarker_foreignEv(
    QQmlFloatForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlFloatForeign::~QQmlFloatForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlFloatForeignD1Ev(QQmlFloatForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlFloatForeign::QQmlFloatForeign()
extern "C" Q_DECL_EXPORT
QQmlFloatForeign *ritual_ZN16QQmlFloatForeignC1Ev() {
  return new QQmlFloatForeign();
}

//  QQmlFloatForeign::QQmlFloatForeign(const QQmlFloatForeign &other)
extern "C" Q_DECL_EXPORT
QQmlFloatForeign *ritual_ZN16QQmlFloatForeignC1ERKS_(
    const QQmlFloatForeign *other) {
  return new QQmlFloatForeign(*other);
}
