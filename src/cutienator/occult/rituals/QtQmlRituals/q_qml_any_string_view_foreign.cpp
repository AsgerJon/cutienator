//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlAnyStringViewForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlAnyStringViewForeign22qt_qmlMarker_anonymousEv(
    QQmlAnyStringViewForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlAnyStringViewForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlAnyStringViewForeign20qt_qmlMarker_foreignEv(
    QQmlAnyStringViewForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlAnyStringViewForeign::~QQmlAnyStringViewForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlAnyStringViewForeignD1Ev(
    QQmlAnyStringViewForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlAnyStringViewForeign::QQmlAnyStringViewForeign()
extern "C" Q_DECL_EXPORT
QQmlAnyStringViewForeign *ritual_ZN24QQmlAnyStringViewForeignC1Ev() {
  return new QQmlAnyStringViewForeign();
}

//  QQmlAnyStringViewForeign::QQmlAnyStringViewForeign(const
//      QQmlAnyStringViewForeign &other)
extern "C" Q_DECL_EXPORT
QQmlAnyStringViewForeign *ritual_ZN24QQmlAnyStringViewForeignC1ERKS_(
    const QQmlAnyStringViewForeign *other) {
  return new QQmlAnyStringViewForeign(*other);
}
