//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQJsonArrayForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonArrayForeign22qt_qmlMarker_anonymousEv(
    QQmlQJsonArrayForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQJsonArrayForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonArrayForeign20qt_qmlMarker_foreignEv(
    QQmlQJsonArrayForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlQJsonArrayForeign::qt_qmlMarker_sequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonArrayForeign21qt_qmlMarker_sequenceEv(
    QQmlQJsonArrayForeign *self) {
  self->qt_qmlMarker_sequence();
}

//  QQmlQJsonArrayForeign::~QQmlQJsonArrayForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQJsonArrayForeignD1Ev(QQmlQJsonArrayForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQJsonArrayForeign::QQmlQJsonArrayForeign()
extern "C" Q_DECL_EXPORT
QQmlQJsonArrayForeign *ritual_ZN21QQmlQJsonArrayForeignC1Ev() {
  return new QQmlQJsonArrayForeign();
}

//  QQmlQJsonArrayForeign::QQmlQJsonArrayForeign(const QQmlQJsonArrayForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQmlQJsonArrayForeign *ritual_ZN21QQmlQJsonArrayForeignC1ERKS_(
    const QQmlQJsonArrayForeign *other) {
  return new QQmlQJsonArrayForeign(*other);
}
