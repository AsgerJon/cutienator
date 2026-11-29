//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQListQObjectForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQListQObjectForeign20qt_qmlMarker_foreignEv(
    QQmlQListQObjectForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQListQObjectForeign::~QQmlQListQObjectForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQListQObjectForeignD1Ev(QQmlQListQObjectForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQListQObjectForeign::QQmlQListQObjectForeign()
extern "C" Q_DECL_EXPORT
QQmlQListQObjectForeign *ritual_ZN23QQmlQListQObjectForeignC1Ev() {
  return new QQmlQListQObjectForeign();
}

//  QQmlQListQObjectForeign::QQmlQListQObjectForeign(const
//      QQmlQListQObjectForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQListQObjectForeign *ritual_ZN23QQmlQListQObjectForeignC1ERKS_(
    const QQmlQListQObjectForeign *other) {
  return new QQmlQListQObjectForeign(*other);
}
