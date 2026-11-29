//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQTimeForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQTimeForeign22qt_qmlMarker_anonymousEv(
    QQmlQTimeForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQTimeForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQTimeForeign20qt_qmlMarker_foreignEv(
    QQmlQTimeForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQTimeForeign::~QQmlQTimeForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQTimeForeignD1Ev(QQmlQTimeForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQTimeForeign::QQmlQTimeForeign()
extern "C" Q_DECL_EXPORT
QQmlQTimeForeign *ritual_ZN16QQmlQTimeForeignC1Ev() {
  return new QQmlQTimeForeign();
}

//  QQmlQTimeForeign::QQmlQTimeForeign(const QQmlQTimeForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQTimeForeign *ritual_ZN16QQmlQTimeForeignC1ERKS_(
    const QQmlQTimeForeign *other) {
  return new QQmlQTimeForeign(*other);
}
