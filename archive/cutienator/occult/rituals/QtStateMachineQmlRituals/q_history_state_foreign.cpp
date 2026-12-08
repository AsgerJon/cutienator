//  Written by dev_tooling.RitualGenerator from the records of QtStateMachine
//  Qml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/private/statemachineforeign_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHistoryStateForeign, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHistoryStateForeign() {
  return new QMetaType(QMetaType::fromType<QHistoryStateForeign>());
}

//  the meta-object moc wrote for QHistoryStateForeign, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHistoryStateForeign() {
  return &QHistoryStateForeign::staticMetaObject;
}
