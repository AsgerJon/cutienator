//  Written by dev_tooling.RitualGenerator from the records of QtStateMachine
//  Qml/6.12.0/QtStateMachineQml/private/statemachineforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/private/statemachineforeign_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSignalTransitionForeign, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSignalTransitionForeign() {
  return new QMetaType(QMetaType::fromType<QSignalTransitionForeign>());
}

//  the meta-object moc wrote for QSignalTransitionForeign, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSignalTransitionForeign() {
  return &QSignalTransitionForeign::staticMetaObject;
}
