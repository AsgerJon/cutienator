//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/connectionedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::CECommand::CECommand(ConnectionEdit *edit)
extern "C" Q_DECL_EXPORT
qdesigner_internal::CECommand *ritual_ZN18qdesigner_internal9CECommandC1EPNS_14ConnectionEditE(
    qdesigner_internal::ConnectionEdit *edit) {
  return new qdesigner_internal::CECommand(edit);
}

//  bool qdesigner_internal::CECommand::mergeWith(const QUndoCommand *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal9CECommand9mergeWithEPK12QUndoCommand(
    qdesigner_internal::CECommand *self,
    const QUndoCommand *a0) {
  return self->mergeWith(a0);
}

//  ConnectionEdit *qdesigner_internal::CECommand::edit() const
extern "C" Q_DECL_EXPORT
qdesigner_internal::ConnectionEdit *ritual_ZNK18qdesigner_internal9CECommand4editEv(
    const qdesigner_internal::CECommand *self) {
  return self->edit();
}

//  qdesigner_internal::CECommand as the qdesigner_internal::CETypes it is
//      built on
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes *ritual_cast_qdesigner_internal_CECommand_qdesigner_internal_CETypes(
    qdesigner_internal::CECommand *self) {
  return static_cast<qdesigner_internal::CETypes *>(self);
}

//  bool qdesigner_internal::CECommand::mergeWith(const QUndoCommand *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18qdesigner_internal9CECommand9mergeWithEPK12QUndoCommand(
    qdesigner_internal::CECommand *self,
    const QUndoCommand *a0) {
  return self->qdesigner_internal::CECommand::mergeWith(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ConnectionEdit *
//      qdesigner_internal::CECommand::m_edit
extern "C" Q_DECL_EXPORT
qdesigner_internal::ConnectionEdit *ritual_get_18qdesigner_internal9CECommand6m_edit(
    qdesigner_internal::CECommand *self) {
  return self->m_edit;
}

//  writes the data member ConnectionEdit *
//      qdesigner_internal::CECommand::m_edit
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal9CECommand6m_edit(
    qdesigner_internal::CECommand *self,
    qdesigner_internal::ConnectionEdit *value) {
  self->m_edit = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::CECommand, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_CECommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::CECommand>());
}
