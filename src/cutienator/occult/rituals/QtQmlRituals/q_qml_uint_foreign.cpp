//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUintForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlUintForeign22qt_qmlMarker_anonymousEv(
    QQmlUintForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlUintForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlUintForeign20qt_qmlMarker_foreignEv(
    QQmlUintForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUintForeign::~QQmlUintForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlUintForeignD1Ev(QQmlUintForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUintForeign::QQmlUintForeign()
extern "C" Q_DECL_EXPORT
QQmlUintForeign *ritual_ZN15QQmlUintForeignC1Ev() {
  return new QQmlUintForeign();
}

//  QQmlUintForeign::QQmlUintForeign(const QQmlUintForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUintForeign *ritual_ZN15QQmlUintForeignC1ERKS_(
    const QQmlUintForeign *other) {
  return new QQmlUintForeign(*other);
}
