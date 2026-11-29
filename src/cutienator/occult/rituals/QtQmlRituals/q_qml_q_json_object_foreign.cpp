//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQJsonObjectForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQJsonObjectForeign22qt_qmlMarker_anonymousEv(
    QQmlQJsonObjectForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQJsonObjectForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQJsonObjectForeign20qt_qmlMarker_foreignEv(
    QQmlQJsonObjectForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQJsonObjectForeign::~QQmlQJsonObjectForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQJsonObjectForeignD1Ev(QQmlQJsonObjectForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQJsonObjectForeign::QQmlQJsonObjectForeign()
extern "C" Q_DECL_EXPORT
QQmlQJsonObjectForeign *ritual_ZN22QQmlQJsonObjectForeignC1Ev() {
  return new QQmlQJsonObjectForeign();
}

//  QQmlQJsonObjectForeign::QQmlQJsonObjectForeign(const
//      QQmlQJsonObjectForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQJsonObjectForeign *ritual_ZN22QQmlQJsonObjectForeignC1ERKS_(
    const QQmlQJsonObjectForeign *other) {
  return new QQmlQJsonObjectForeign(*other);
}
