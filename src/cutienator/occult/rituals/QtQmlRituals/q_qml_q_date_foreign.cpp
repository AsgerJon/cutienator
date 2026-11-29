//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQDateForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQDateForeign22qt_qmlMarker_anonymousEv(
    QQmlQDateForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQDateForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQDateForeign20qt_qmlMarker_foreignEv(
    QQmlQDateForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQDateForeign::~QQmlQDateForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQDateForeignD1Ev(QQmlQDateForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQDateForeign::QQmlQDateForeign()
extern "C" Q_DECL_EXPORT
QQmlQDateForeign *ritual_ZN16QQmlQDateForeignC1Ev() {
  return new QQmlQDateForeign();
}

//  QQmlQDateForeign::QQmlQDateForeign(const QQmlQDateForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQDateForeign *ritual_ZN16QQmlQDateForeignC1ERKS_(
    const QQmlQDateForeign *other) {
  return new QQmlQDateForeign(*other);
}
