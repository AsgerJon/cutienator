//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/connectionedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::DeleteConnectionsCommand::DeleteConnectionsCommand(Co
//      nnectionEdit *edit, const ConnectionList &con_list)
extern "C" Q_DECL_EXPORT
qdesigner_internal::DeleteConnectionsCommand *ritual_ZN18qdesigner_internal24DeleteConnectionsCommandC1EPNS_14ConnectionEditERK5QListIPNS_10ConnectionEE(
    qdesigner_internal::ConnectionEdit *edit,
    const qdesigner_internal::CETypes::ConnectionList *con_list) {
  return new qdesigner_internal::DeleteConnectionsCommand(edit, *con_list);
}

//  void qdesigner_internal::DeleteConnectionsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24DeleteConnectionsCommand4redoEv(
    qdesigner_internal::DeleteConnectionsCommand *self) {
  self->redo();
}

//  void qdesigner_internal::DeleteConnectionsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24DeleteConnectionsCommand4undoEv(
    qdesigner_internal::DeleteConnectionsCommand *self) {
  self->undo();
}

//  void qdesigner_internal::DeleteConnectionsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24DeleteConnectionsCommand4redoEv(
    qdesigner_internal::DeleteConnectionsCommand *self) {
  self->qdesigner_internal::DeleteConnectionsCommand::redo();
}

//  void qdesigner_internal::DeleteConnectionsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24DeleteConnectionsCommand4undoEv(
    qdesigner_internal::DeleteConnectionsCommand *self) {
  self->qdesigner_internal::DeleteConnectionsCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member ConnectionList
//      qdesigner_internal::DeleteConnectionsCommand::m_con_list
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::Connection *> *ritual_get_18qdesigner_internal24DeleteConnectionsCommand10m_con_list(
    qdesigner_internal::DeleteConnectionsCommand *self) {
  return &self->m_con_list;
}

//  writes the data member ConnectionList
//      qdesigner_internal::DeleteConnectionsCommand::m_con_list
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24DeleteConnectionsCommand10m_con_list(
    qdesigner_internal::DeleteConnectionsCommand *self,
    const QList<qdesigner_internal::Connection *> *value) {
  self->m_con_list = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::DeleteConnectionsCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_DeleteConnectionsCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::DeleteConnectionsCommand>());
}
