//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlComponentForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlComponentForeign20qt_qmlMarker_foreignEv(
    QQmlComponentForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlComponentForeign::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlComponentForeign21qt_qmlMarker_attachedEv(
    QQmlComponentForeign *self) {
  self->qt_qmlMarker_attached();
}

//  QQmlComponentForeign::~QQmlComponentForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlComponentForeignD1Ev(QQmlComponentForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlComponentForeign::QQmlComponentForeign()
extern "C" Q_DECL_EXPORT
QQmlComponentForeign *ritual_ZN20QQmlComponentForeignC1Ev() {
  return new QQmlComponentForeign();
}

//  QQmlComponentForeign::QQmlComponentForeign(const QQmlComponentForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQmlComponentForeign *ritual_ZN20QQmlComponentForeignC1ERKS_(
    const QQmlComponentForeign *other) {
  return new QQmlComponentForeign(*other);
}
