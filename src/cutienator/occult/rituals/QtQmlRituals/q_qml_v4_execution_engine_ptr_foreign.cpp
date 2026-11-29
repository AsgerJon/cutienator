//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlV4ExecutionEnginePtrForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQmlV4ExecutionEnginePtrForeign22qt_qmlMarker_anonymousEv(
    QQmlV4ExecutionEnginePtrForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlV4ExecutionEnginePtrForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQmlV4ExecutionEnginePtrForeign20qt_qmlMarker_foreignEv(
    QQmlV4ExecutionEnginePtrForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlV4ExecutionEnginePtrForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQmlV4ExecutionEnginePtrForeign21qt_qmlMarker_extendedEv(
    QQmlV4ExecutionEnginePtrForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlV4ExecutionEnginePtrForeign::~QQmlV4ExecutionEnginePtrForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQmlV4ExecutionEnginePtrForeignD1Ev(
    QQmlV4ExecutionEnginePtrForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlV4ExecutionEnginePtrForeign::QQmlV4ExecutionEnginePtrForeign()
extern "C" Q_DECL_EXPORT
QQmlV4ExecutionEnginePtrForeign *ritual_ZN31QQmlV4ExecutionEnginePtrForeignC1Ev() {
  return new QQmlV4ExecutionEnginePtrForeign();
}

//  QQmlV4ExecutionEnginePtrForeign::QQmlV4ExecutionEnginePtrForeign(const
//      QQmlV4ExecutionEnginePtrForeign &other)
extern "C" Q_DECL_EXPORT
QQmlV4ExecutionEnginePtrForeign *ritual_ZN31QQmlV4ExecutionEnginePtrForeignC1ERKS_(
    const QQmlV4ExecutionEnginePtrForeign *other) {
  return new QQmlV4ExecutionEnginePtrForeign(*other);
}
