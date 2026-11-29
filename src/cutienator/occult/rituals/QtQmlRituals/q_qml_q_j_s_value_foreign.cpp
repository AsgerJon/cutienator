//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQJSValueForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlQJSValueForeign22qt_qmlMarker_anonymousEv(
    QQmlQJSValueForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQJSValueForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlQJSValueForeign20qt_qmlMarker_foreignEv(
    QQmlQJSValueForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlQJSValueForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlQJSValueForeign21qt_qmlMarker_extendedEv(
    QQmlQJSValueForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlQJSValueForeign::~QQmlQJSValueForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlQJSValueForeignD1Ev(QQmlQJSValueForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQJSValueForeign::QQmlQJSValueForeign()
extern "C" Q_DECL_EXPORT
QQmlQJSValueForeign *ritual_ZN19QQmlQJSValueForeignC1Ev() {
  return new QQmlQJSValueForeign();
}

//  QQmlQJSValueForeign::QQmlQJSValueForeign(const QQmlQJSValueForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQmlQJSValueForeign *ritual_ZN19QQmlQJSValueForeignC1ERKS_(
    const QQmlQJSValueForeign *other) {
  return new QQmlQJSValueForeign(*other);
}
