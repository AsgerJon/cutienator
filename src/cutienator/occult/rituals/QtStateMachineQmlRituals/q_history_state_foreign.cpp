//  Written by dev_tooling.RitualGenerator from the records of QtStateMachine
//  Qml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtStateMachineQml/6.12.0/QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QHistoryStateForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHistoryStateForeign20qt_qmlMarker_foreignEv(
    QHistoryStateForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QHistoryStateForeign::~QHistoryStateForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHistoryStateForeignD1Ev(QHistoryStateForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHistoryStateForeign::QHistoryStateForeign()
extern "C" Q_DECL_EXPORT
QHistoryStateForeign *ritual_ZN20QHistoryStateForeignC1Ev() {
  return new QHistoryStateForeign();
}

//  QHistoryStateForeign::QHistoryStateForeign(const QHistoryStateForeign
//      &other)
extern "C" Q_DECL_EXPORT
QHistoryStateForeign *ritual_ZN20QHistoryStateForeignC1ERKS_(
    const QHistoryStateForeign *other) {
  return new QHistoryStateForeign(*other);
}
