//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxmlQml/6.12.0/QtScxmlQml/private/statemachineextended_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxmlQml/private/qscxmlqmlglobals_p.h>
#include <QtScxmlQml/QtScxmlQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxmlQml/private/statemachineextended_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QScxmlStateMachineForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachineForeign24qt_qmlMarker_uncreatableEv(
    QScxmlStateMachineForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  void QScxmlStateMachineForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachineForeign20qt_qmlMarker_foreignEv(
    QScxmlStateMachineForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QScxmlStateMachineForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachineForeign21qt_qmlMarker_extendedEv(
    QScxmlStateMachineForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QScxmlStateMachineForeign::~QScxmlStateMachineForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachineForeignD1Ev(
    QScxmlStateMachineForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlStateMachineForeign::QScxmlStateMachineForeign()
extern "C" Q_DECL_EXPORT
QScxmlStateMachineForeign *ritual_ZN25QScxmlStateMachineForeignC1Ev() {
  return new QScxmlStateMachineForeign();
}

//  QScxmlStateMachineForeign::QScxmlStateMachineForeign(const
//      QScxmlStateMachineForeign &other)
extern "C" Q_DECL_EXPORT
QScxmlStateMachineForeign *ritual_ZN25QScxmlStateMachineForeignC1ERKS_(
    const QScxmlStateMachineForeign *other) {
  return new QScxmlStateMachineForeign(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlStateMachineForeign, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlStateMachineForeign() {
  return new QMetaType(QMetaType::fromType<QScxmlStateMachineForeign>());
}

//  the meta-object moc wrote for QScxmlStateMachineForeign, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlStateMachineForeign() {
  return &QScxmlStateMachineForeign::staticMetaObject;
}
