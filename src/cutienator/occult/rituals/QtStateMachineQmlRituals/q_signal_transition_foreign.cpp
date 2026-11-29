//  Written by dev_tooling.RitualGenerator from the records of QtStateMachine
//  Qml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtStateMachineQml/6.12.0/QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSignalTransitionForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSignalTransitionForeign20qt_qmlMarker_foreignEv(
    QSignalTransitionForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QSignalTransitionForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSignalTransitionForeign24qt_qmlMarker_uncreatableEv(
    QSignalTransitionForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QSignalTransitionForeign::~QSignalTransitionForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSignalTransitionForeignD1Ev(
    QSignalTransitionForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSignalTransitionForeign::QSignalTransitionForeign()
extern "C" Q_DECL_EXPORT
QSignalTransitionForeign *ritual_ZN24QSignalTransitionForeignC1Ev() {
  return new QSignalTransitionForeign();
}

//  QSignalTransitionForeign::QSignalTransitionForeign(const
//      QSignalTransitionForeign &other)
extern "C" Q_DECL_EXPORT
QSignalTransitionForeign *ritual_ZN24QSignalTransitionForeignC1ERKS_(
    const QSignalTransitionForeign *other) {
  return new QSignalTransitionForeign(*other);
}
