//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQJsonValueForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonValueForeign22qt_qmlMarker_anonymousEv(
    QQmlQJsonValueForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQJsonValueForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonValueForeign20qt_qmlMarker_foreignEv(
    QQmlQJsonValueForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlQJsonValueForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonValueForeign21qt_qmlMarker_extendedEv(
    QQmlQJsonValueForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlQJsonValueForeign::~QQmlQJsonValueForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonValueForeignD1Ev(QQmlQJsonValueForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQJsonValueForeign::QQmlQJsonValueForeign()
extern "C" Q_DECL_EXPORT
QQmlQJsonValueForeign *ritual_ZN21QQmlQJsonValueForeignC1Ev() {
  return new QQmlQJsonValueForeign();
}

//  QQmlQJsonValueForeign::QQmlQJsonValueForeign(const QQmlQJsonValueForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQmlQJsonValueForeign *ritual_ZN21QQmlQJsonValueForeignC1ERKS_(
    const QQmlQJsonValueForeign *other) {
  return new QQmlQJsonValueForeign(*other);
}
