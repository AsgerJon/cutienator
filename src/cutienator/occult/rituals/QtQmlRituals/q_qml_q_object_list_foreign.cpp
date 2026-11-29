//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQObjectListForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQObjectListForeign22qt_qmlMarker_anonymousEv(
    QQmlQObjectListForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQObjectListForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQObjectListForeign20qt_qmlMarker_foreignEv(
    QQmlQObjectListForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlQObjectListForeign::qt_qmlMarker_sequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQObjectListForeign21qt_qmlMarker_sequenceEv(
    QQmlQObjectListForeign *self) {
  self->qt_qmlMarker_sequence();
}

//  QQmlQObjectListForeign::~QQmlQObjectListForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQObjectListForeignD1Ev(QQmlQObjectListForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQObjectListForeign::QQmlQObjectListForeign()
extern "C" Q_DECL_EXPORT
QQmlQObjectListForeign *ritual_ZN22QQmlQObjectListForeignC1Ev() {
  return new QQmlQObjectListForeign();
}

//  QQmlQObjectListForeign::QQmlQObjectListForeign(const
//      QQmlQObjectListForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQObjectListForeign *ritual_ZN22QQmlQObjectListForeignC1ERKS_(
    const QQmlQObjectListForeign *other) {
  return new QQmlQObjectListForeign(*other);
}
