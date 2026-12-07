//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/connectionedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::AddConnectionCommand::AddConnectionCommand(Connection
//      Edit *edit, Connection *con)
extern "C" Q_DECL_EXPORT
qdesigner_internal::AddConnectionCommand *ritual_ZN18qdesigner_internal20AddConnectionCommandC1EPNS_14ConnectionEditEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *edit,
    qdesigner_internal::Connection *con) {
  return new qdesigner_internal::AddConnectionCommand(edit, con);
}

//  void qdesigner_internal::AddConnectionCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20AddConnectionCommand4redoEv(
    qdesigner_internal::AddConnectionCommand *self) {
  self->redo();
}

//  void qdesigner_internal::AddConnectionCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20AddConnectionCommand4undoEv(
    qdesigner_internal::AddConnectionCommand *self) {
  self->undo();
}

//  void qdesigner_internal::AddConnectionCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal20AddConnectionCommand4redoEv(
    qdesigner_internal::AddConnectionCommand *self) {
  self->qdesigner_internal::AddConnectionCommand::redo();
}

//  void qdesigner_internal::AddConnectionCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal20AddConnectionCommand4undoEv(
    qdesigner_internal::AddConnectionCommand *self) {
  self->qdesigner_internal::AddConnectionCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Connection *
//      qdesigner_internal::AddConnectionCommand::m_con
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_get_18qdesigner_internal20AddConnectionCommand5m_con(
    qdesigner_internal::AddConnectionCommand *self) {
  return self->m_con;
}

//  writes the data member Connection *
//      qdesigner_internal::AddConnectionCommand::m_con
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20AddConnectionCommand5m_con(
    qdesigner_internal::AddConnectionCommand *self,
    qdesigner_internal::Connection *value) {
  self->m_con = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::AddConnectionCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_AddConnectionCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::AddConnectionCommand>());
}
