//  Written by dev_tooling.RitualGenerator from the records of QtStateMachine
//  Qml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtStateMachineQml/6.12.0/QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractStateForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractStateForeign20qt_qmlMarker_foreignEv(
    QAbstractStateForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAbstractStateForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractStateForeign24qt_qmlMarker_uncreatableEv(
    QAbstractStateForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QAbstractStateForeign::~QAbstractStateForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QAbstractStateForeignD1Ev(QAbstractStateForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractStateForeign::QAbstractStateForeign()
extern "C" Q_DECL_EXPORT
QAbstractStateForeign *ritual_ZN21QAbstractStateForeignC1Ev() {
  return new QAbstractStateForeign();
}

//  QAbstractStateForeign::QAbstractStateForeign(const QAbstractStateForeign
//      &other)
extern "C" Q_DECL_EXPORT
QAbstractStateForeign *ritual_ZN21QAbstractStateForeignC1ERKS_(
    const QAbstractStateForeign *other) {
  return new QAbstractStateForeign(*other);
}
