//  Written by dev_tooling.RitualGenerator from the records of QtStateMachine
//  Qml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/private/statemachineforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QStateForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStateForeign20qt_qmlMarker_foreignEv(QStateForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QStateForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStateForeign24qt_qmlMarker_uncreatableEv(
    QStateForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QStateForeign::~QStateForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStateForeignD1Ev(QStateForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStateForeign::QStateForeign()
extern "C" Q_DECL_EXPORT
QStateForeign *ritual_ZN13QStateForeignC1Ev() {
  return new QStateForeign();
}

//  QStateForeign::QStateForeign(const QStateForeign &other)
extern "C" Q_DECL_EXPORT
QStateForeign *ritual_ZN13QStateForeignC1ERKS_(const QStateForeign *other) {
  return new QStateForeign(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStateForeign, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStateForeign() {
  return new QMetaType(QMetaType::fromType<QStateForeign>());
}

//  the meta-object moc wrote for QStateForeign, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QStateForeign() {
  return &QStateForeign::staticMetaObject;
}
