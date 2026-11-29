//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlV4FunctionPtrForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlV4FunctionPtrForeign22qt_qmlMarker_anonymousEv(
    QQmlV4FunctionPtrForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlV4FunctionPtrForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlV4FunctionPtrForeign20qt_qmlMarker_foreignEv(
    QQmlV4FunctionPtrForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlV4FunctionPtrForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlV4FunctionPtrForeign21qt_qmlMarker_extendedEv(
    QQmlV4FunctionPtrForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlV4FunctionPtrForeign::~QQmlV4FunctionPtrForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlV4FunctionPtrForeignD1Ev(
    QQmlV4FunctionPtrForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlV4FunctionPtrForeign::QQmlV4FunctionPtrForeign()
extern "C" Q_DECL_EXPORT
QQmlV4FunctionPtrForeign *ritual_ZN24QQmlV4FunctionPtrForeignC1Ev() {
  return new QQmlV4FunctionPtrForeign();
}

//  QQmlV4FunctionPtrForeign::QQmlV4FunctionPtrForeign(const
//      QQmlV4FunctionPtrForeign &other)
extern "C" Q_DECL_EXPORT
QQmlV4FunctionPtrForeign *ritual_ZN24QQmlV4FunctionPtrForeignC1ERKS_(
    const QQmlV4FunctionPtrForeign *other) {
  return new QQmlV4FunctionPtrForeign(*other);
}
