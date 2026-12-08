//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::AddActionCommand::AddActionCommand(QDesignerFormWindo
//      wInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::AddActionCommand *ritual_ZN18qdesigner_internal16AddActionCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::AddActionCommand(formWindow);
}

//  void qdesigner_internal::AddActionCommand::init(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16AddActionCommand4initEP7QAction(
    qdesigner_internal::AddActionCommand *self,
    QAction *action) {
  self->init(action);
}

//  void qdesigner_internal::AddActionCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16AddActionCommand4redoEv(
    qdesigner_internal::AddActionCommand *self) {
  self->redo();
}

//  void qdesigner_internal::AddActionCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16AddActionCommand4undoEv(
    qdesigner_internal::AddActionCommand *self) {
  self->undo();
}

//  void qdesigner_internal::AddActionCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal16AddActionCommand4redoEv(
    qdesigner_internal::AddActionCommand *self) {
  self->qdesigner_internal::AddActionCommand::redo();
}

//  void qdesigner_internal::AddActionCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal16AddActionCommand4undoEv(
    qdesigner_internal::AddActionCommand *self) {
  self->qdesigner_internal::AddActionCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAction *
//      qdesigner_internal::AddActionCommand::m_action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal16AddActionCommand8m_action(
    qdesigner_internal::AddActionCommand *self) {
  return self->m_action;
}

//  writes the data member QAction *
//      qdesigner_internal::AddActionCommand::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16AddActionCommand8m_action(
    qdesigner_internal::AddActionCommand *self,
    QAction *value) {
  self->m_action = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::AddActionCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_AddActionCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::AddActionCommand>());
}
