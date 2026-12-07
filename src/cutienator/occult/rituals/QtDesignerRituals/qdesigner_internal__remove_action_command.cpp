//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::RemoveActionCommand::RemoveActionCommand(QDesignerFor
//      mWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::RemoveActionCommand *ritual_ZN18qdesigner_internal19RemoveActionCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::RemoveActionCommand(formWindow);
}

//  void qdesigner_internal::RemoveActionCommand::init(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19RemoveActionCommand4initEP7QAction(
    qdesigner_internal::RemoveActionCommand *self,
    QAction *action) {
  self->init(action);
}

//  void qdesigner_internal::RemoveActionCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19RemoveActionCommand4redoEv(
    qdesigner_internal::RemoveActionCommand *self) {
  self->redo();
}

//  void qdesigner_internal::RemoveActionCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19RemoveActionCommand4undoEv(
    qdesigner_internal::RemoveActionCommand *self) {
  self->undo();
}

//  void qdesigner_internal::RemoveActionCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal19RemoveActionCommand4redoEv(
    qdesigner_internal::RemoveActionCommand *self) {
  self->qdesigner_internal::RemoveActionCommand::redo();
}

//  void qdesigner_internal::RemoveActionCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal19RemoveActionCommand4undoEv(
    qdesigner_internal::RemoveActionCommand *self) {
  self->qdesigner_internal::RemoveActionCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QAction *
//      qdesigner_internal::RemoveActionCommand::m_action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal19RemoveActionCommand8m_action(
    qdesigner_internal::RemoveActionCommand *self) {
  return self->m_action;
}

//  writes the data member QAction *
//      qdesigner_internal::RemoveActionCommand::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19RemoveActionCommand8m_action(
    qdesigner_internal::RemoveActionCommand *self,
    QAction *value) {
  self->m_action = value;
}

//  reads the data member ActionData
//      qdesigner_internal::RemoveActionCommand::m_actionData
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::RemoveActionCommand::ActionDataItem> *ritual_get_18qdesigner_internal19RemoveActionCommand12m_actionData(
    qdesigner_internal::RemoveActionCommand *self) {
  return &self->m_actionData;
}

//  writes the data member ActionData
//      qdesigner_internal::RemoveActionCommand::m_actionData
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19RemoveActionCommand12m_actionData(
    qdesigner_internal::RemoveActionCommand *self,
    const QList<qdesigner_internal::RemoveActionCommand::ActionDataItem> *value) {
  self->m_actionData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::RemoveActionCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_RemoveActionCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::RemoveActionCommand>());
}
