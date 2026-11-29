//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQStringListForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQStringListForeign22qt_qmlMarker_anonymousEv(
    QQmlQStringListForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQStringListForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQStringListForeign20qt_qmlMarker_foreignEv(
    QQmlQStringListForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlQStringListForeign::qt_qmlMarker_sequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQStringListForeign21qt_qmlMarker_sequenceEv(
    QQmlQStringListForeign *self) {
  self->qt_qmlMarker_sequence();
}

//  QQmlQStringListForeign::~QQmlQStringListForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQStringListForeignD1Ev(QQmlQStringListForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQStringListForeign::QQmlQStringListForeign()
extern "C" Q_DECL_EXPORT
QQmlQStringListForeign *ritual_ZN22QQmlQStringListForeignC1Ev() {
  return new QQmlQStringListForeign();
}

//  QQmlQStringListForeign::QQmlQStringListForeign(const
//      QQmlQStringListForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQStringListForeign *ritual_ZN22QQmlQStringListForeignC1ERKS_(
    const QQmlQStringListForeign *other) {
  return new QQmlQStringListForeign(*other);
}
