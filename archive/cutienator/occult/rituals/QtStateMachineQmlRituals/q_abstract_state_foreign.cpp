//  Written by dev_tooling.RitualGenerator from the records of QtStateMachine
//  Qml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/private/statemachineforeign_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractStateForeign, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractStateForeign() {
  return new QMetaType(QMetaType::fromType<QAbstractStateForeign>());
}

//  the meta-object moc wrote for QAbstractStateForeign, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractStateForeign() {
  return &QAbstractStateForeign::staticMetaObject;
}
