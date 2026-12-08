//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::GCStateMachine::GCStateInfo::~GCStateInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414GCStateMachine11GCStateInfoD1Ev(
    QV4::GCStateMachine::GCStateInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::GCStateMachine::GCStateInfo::GCStateInfo()
extern "C" Q_DECL_EXPORT
QV4::GCStateMachine::GCStateInfo *ritual_ZN3QV414GCStateMachine11GCStateInfoC1Ev() {
  return new QV4::GCStateMachine::GCStateInfo();
}

//  QV4::GCStateMachine::GCStateInfo::GCStateInfo(const
//      QV4::GCStateMachine::GCStateInfo &other)
extern "C" Q_DECL_EXPORT
QV4::GCStateMachine::GCStateInfo *ritual_ZN3QV414GCStateMachine11GCStateInfoC1ERKS1_(
    const QV4::GCStateMachine::GCStateInfo *other) {
  return new QV4::GCStateMachine::GCStateInfo(*other);
}

//  reads the data member GCState (*)(GCStateMachine *, ExtraData &)
//      QV4::GCStateMachine::GCStateInfo::execute
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV414GCStateMachine11GCStateInfo7execute(
    QV4::GCStateMachine::GCStateInfo *self) {
  return reinterpret_cast<void *>(self->execute);
}

//  writes the data member GCState (*)(GCStateMachine *, ExtraData &)
//      QV4::GCStateMachine::GCStateInfo::execute
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine11GCStateInfo7execute(
    QV4::GCStateMachine::GCStateInfo *self,
    void *value) {
  self->execute = reinterpret_cast<QV4::GCStateMachine::GCState (*)(QV4::GCStateMachine *, QV4::GCStateMachine::GCStateInfo::ExtraData &)>(value);
}

//  reads the data member bool QV4::GCStateMachine::GCStateInfo::breakAfter
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV414GCStateMachine11GCStateInfo10breakAfter(
    QV4::GCStateMachine::GCStateInfo *self) {
  return self->breakAfter;
}

//  writes the data member bool QV4::GCStateMachine::GCStateInfo::breakAfter
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine11GCStateInfo10breakAfter(
    QV4::GCStateMachine::GCStateInfo *self,
    bool value) {
  self->breakAfter = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::GCStateMachine::GCStateInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_GCStateMachine_GCStateInfo() {
  return new QMetaType(QMetaType::fromType<QV4::GCStateMachine::GCStateInfo>());
}
