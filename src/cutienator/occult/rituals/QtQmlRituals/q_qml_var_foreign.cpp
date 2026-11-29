//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlVarForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlVarForeign20qt_qmlMarker_foreignEv(
    QQmlVarForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlVarForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlVarForeign21qt_qmlMarker_extendedEv(
    QQmlVarForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlVarForeign::~QQmlVarForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlVarForeignD1Ev(QQmlVarForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlVarForeign::QQmlVarForeign()
extern "C" Q_DECL_EXPORT
QQmlVarForeign *ritual_ZN14QQmlVarForeignC1Ev() {
  return new QQmlVarForeign();
}

//  QQmlVarForeign::QQmlVarForeign(const QQmlVarForeign &other)
extern "C" Q_DECL_EXPORT
QQmlVarForeign *ritual_ZN14QQmlVarForeignC1ERKS_(
    const QQmlVarForeign *other) {
  return new QQmlVarForeign(*other);
}
