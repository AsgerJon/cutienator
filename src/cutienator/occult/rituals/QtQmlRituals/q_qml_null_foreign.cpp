//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlNullForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlNullForeign22qt_qmlMarker_anonymousEv(
    QQmlNullForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlNullForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlNullForeign20qt_qmlMarker_foreignEv(
    QQmlNullForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlNullForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlNullForeign21qt_qmlMarker_extendedEv(
    QQmlNullForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlNullForeign::~QQmlNullForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlNullForeignD1Ev(QQmlNullForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlNullForeign::QQmlNullForeign()
extern "C" Q_DECL_EXPORT
QQmlNullForeign *ritual_ZN15QQmlNullForeignC1Ev() {
  return new QQmlNullForeign();
}

//  QQmlNullForeign::QQmlNullForeign(const QQmlNullForeign &other)
extern "C" Q_DECL_EXPORT
QQmlNullForeign *ritual_ZN15QQmlNullForeignC1ERKS_(
    const QQmlNullForeign *other) {
  return new QQmlNullForeign(*other);
}
