//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQtObjectForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlQtObjectForeign20qt_qmlMarker_foreignEv(
    QQmlQtObjectForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQtObjectForeign::~QQmlQtObjectForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlQtObjectForeignD1Ev(QQmlQtObjectForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQtObjectForeign::QQmlQtObjectForeign()
extern "C" Q_DECL_EXPORT
QQmlQtObjectForeign *ritual_ZN19QQmlQtObjectForeignC1Ev() {
  return new QQmlQtObjectForeign();
}

//  QQmlQtObjectForeign::QQmlQtObjectForeign(const QQmlQtObjectForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQmlQtObjectForeign *ritual_ZN19QQmlQtObjectForeignC1ERKS_(
    const QQmlQtObjectForeign *other) {
  return new QQmlQtObjectForeign(*other);
}
