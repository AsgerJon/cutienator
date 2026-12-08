//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::ChangeTreeContentsCommand::ChangeTreeContentsCommand(
//      QDesignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ChangeTreeContentsCommand *ritual_ZN18qdesigner_internal25ChangeTreeContentsCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::ChangeTreeContentsCommand(formWindow);
}

//  void qdesigner_internal::ChangeTreeContentsCommand::init(QTreeWidget
//      *treeWidget, const TreeWidgetContents &oldState, const
//      TreeWidgetContents &newState)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ChangeTreeContentsCommand4initEP11QTreeWidgetRKNS_18TreeWidgetContentsES5_(
    qdesigner_internal::ChangeTreeContentsCommand *self,
    QTreeWidget *treeWidget,
    const qdesigner_internal::TreeWidgetContents *oldState,
    const qdesigner_internal::TreeWidgetContents *newState) {
  self->init(treeWidget, *oldState, *newState);
}

//  void qdesigner_internal::ChangeTreeContentsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ChangeTreeContentsCommand4redoEv(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  self->redo();
}

//  void qdesigner_internal::ChangeTreeContentsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ChangeTreeContentsCommand4undoEv(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  self->undo();
}

//  void qdesigner_internal::ChangeTreeContentsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal25ChangeTreeContentsCommand4redoEv(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  self->qdesigner_internal::ChangeTreeContentsCommand::redo();
}

//  void qdesigner_internal::ChangeTreeContentsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal25ChangeTreeContentsCommand4undoEv(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  self->qdesigner_internal::ChangeTreeContentsCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member TreeWidgetContents
//      qdesigner_internal::ChangeTreeContentsCommand::m_oldState
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents *ritual_get_18qdesigner_internal25ChangeTreeContentsCommand10m_oldState(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  return &self->m_oldState;
}

//  writes the data member TreeWidgetContents
//      qdesigner_internal::ChangeTreeContentsCommand::m_oldState
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeTreeContentsCommand10m_oldState(
    qdesigner_internal::ChangeTreeContentsCommand *self,
    const qdesigner_internal::TreeWidgetContents *value) {
  self->m_oldState = *value;
}

//  reads the data member TreeWidgetContents
//      qdesigner_internal::ChangeTreeContentsCommand::m_newState
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents *ritual_get_18qdesigner_internal25ChangeTreeContentsCommand10m_newState(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  return &self->m_newState;
}

//  writes the data member TreeWidgetContents
//      qdesigner_internal::ChangeTreeContentsCommand::m_newState
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeTreeContentsCommand10m_newState(
    qdesigner_internal::ChangeTreeContentsCommand *self,
    const qdesigner_internal::TreeWidgetContents *value) {
  self->m_newState = *value;
}

//  reads the data member DesignerIconCache *
//      qdesigner_internal::ChangeTreeContentsCommand::m_iconCache
extern "C" Q_DECL_EXPORT
qdesigner_internal::DesignerIconCache *ritual_get_18qdesigner_internal25ChangeTreeContentsCommand11m_iconCache(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  return self->m_iconCache;
}

//  writes the data member DesignerIconCache *
//      qdesigner_internal::ChangeTreeContentsCommand::m_iconCache
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeTreeContentsCommand11m_iconCache(
    qdesigner_internal::ChangeTreeContentsCommand *self,
    qdesigner_internal::DesignerIconCache *value) {
  self->m_iconCache = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QTreeWidget>
//      qdesigner_internal::ChangeTreeContentsCommand::m_treeWidget
extern "C" Q_DECL_EXPORT
QTreeWidget *ritual_get_18qdesigner_internal25ChangeTreeContentsCommand12m_treeWidget(
    qdesigner_internal::ChangeTreeContentsCommand *self) {
  return (self->m_treeWidget).data();
}

//  writes the data member QPointer<QTreeWidget>
//      qdesigner_internal::ChangeTreeContentsCommand::m_treeWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeTreeContentsCommand12m_treeWidget(
    qdesigner_internal::ChangeTreeContentsCommand *self,
    QTreeWidget *value) {
  self->m_treeWidget = QPointer<QTreeWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ChangeTreeContentsCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ChangeTreeContentsCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ChangeTreeContentsCommand>());
}
