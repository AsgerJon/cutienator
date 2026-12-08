//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::ChangeListContentsCommand::ChangeListContentsCommand(
//      QDesignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ChangeListContentsCommand *ritual_ZN18qdesigner_internal25ChangeListContentsCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::ChangeListContentsCommand(formWindow);
}

//  void qdesigner_internal::ChangeListContentsCommand::init(QListWidget
//      *listWidget, const ListContents &oldItems, const ListContents &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ChangeListContentsCommand4initEP11QListWidgetRKNS_12ListContentsES5_(
    qdesigner_internal::ChangeListContentsCommand *self,
    QListWidget *listWidget,
    const qdesigner_internal::ListContents *oldItems,
    const qdesigner_internal::ListContents *items) {
  self->init(listWidget, *oldItems, *items);
}

//  void qdesigner_internal::ChangeListContentsCommand::init(QComboBox
//      *comboBox, const ListContents &oldItems, const ListContents &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ChangeListContentsCommand4initEP9QComboBoxRKNS_12ListContentsES5_(
    qdesigner_internal::ChangeListContentsCommand *self,
    QComboBox *comboBox,
    const qdesigner_internal::ListContents *oldItems,
    const qdesigner_internal::ListContents *items) {
  self->init(comboBox, *oldItems, *items);
}

//  void qdesigner_internal::ChangeListContentsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ChangeListContentsCommand4redoEv(
    qdesigner_internal::ChangeListContentsCommand *self) {
  self->redo();
}

//  void qdesigner_internal::ChangeListContentsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ChangeListContentsCommand4undoEv(
    qdesigner_internal::ChangeListContentsCommand *self) {
  self->undo();
}

//  void qdesigner_internal::ChangeListContentsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal25ChangeListContentsCommand4redoEv(
    qdesigner_internal::ChangeListContentsCommand *self) {
  self->qdesigner_internal::ChangeListContentsCommand::redo();
}

//  void qdesigner_internal::ChangeListContentsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal25ChangeListContentsCommand4undoEv(
    qdesigner_internal::ChangeListContentsCommand *self) {
  self->qdesigner_internal::ChangeListContentsCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ListContents
//      qdesigner_internal::ChangeListContentsCommand::m_oldItemsState
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_get_18qdesigner_internal25ChangeListContentsCommand15m_oldItemsState(
    qdesigner_internal::ChangeListContentsCommand *self) {
  return &self->m_oldItemsState;
}

//  writes the data member ListContents
//      qdesigner_internal::ChangeListContentsCommand::m_oldItemsState
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeListContentsCommand15m_oldItemsState(
    qdesigner_internal::ChangeListContentsCommand *self,
    const qdesigner_internal::ListContents *value) {
  self->m_oldItemsState = *value;
}

//  reads the data member ListContents
//      qdesigner_internal::ChangeListContentsCommand::m_newItemsState
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_get_18qdesigner_internal25ChangeListContentsCommand15m_newItemsState(
    qdesigner_internal::ChangeListContentsCommand *self) {
  return &self->m_newItemsState;
}

//  writes the data member ListContents
//      qdesigner_internal::ChangeListContentsCommand::m_newItemsState
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeListContentsCommand15m_newItemsState(
    qdesigner_internal::ChangeListContentsCommand *self,
    const qdesigner_internal::ListContents *value) {
  self->m_newItemsState = *value;
}

//  reads the data member DesignerIconCache *
//      qdesigner_internal::ChangeListContentsCommand::m_iconCache
extern "C" Q_DECL_EXPORT
qdesigner_internal::DesignerIconCache *ritual_get_18qdesigner_internal25ChangeListContentsCommand11m_iconCache(
    qdesigner_internal::ChangeListContentsCommand *self) {
  return self->m_iconCache;
}

//  writes the data member DesignerIconCache *
//      qdesigner_internal::ChangeListContentsCommand::m_iconCache
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeListContentsCommand11m_iconCache(
    qdesigner_internal::ChangeListContentsCommand *self,
    qdesigner_internal::DesignerIconCache *value) {
  self->m_iconCache = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QListWidget>
//      qdesigner_internal::ChangeListContentsCommand::m_listWidget
extern "C" Q_DECL_EXPORT
QListWidget *ritual_get_18qdesigner_internal25ChangeListContentsCommand12m_listWidget(
    qdesigner_internal::ChangeListContentsCommand *self) {
  return (self->m_listWidget).data();
}

//  writes the data member QPointer<QListWidget>
//      qdesigner_internal::ChangeListContentsCommand::m_listWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeListContentsCommand12m_listWidget(
    qdesigner_internal::ChangeListContentsCommand *self,
    QListWidget *value) {
  self->m_listWidget = QPointer<QListWidget>(value);
}

//  reads the data member QPointer<QComboBox>
//      qdesigner_internal::ChangeListContentsCommand::m_comboBox
extern "C" Q_DECL_EXPORT
QComboBox *ritual_get_18qdesigner_internal25ChangeListContentsCommand10m_comboBox(
    qdesigner_internal::ChangeListContentsCommand *self) {
  return (self->m_comboBox).data();
}

//  writes the data member QPointer<QComboBox>
//      qdesigner_internal::ChangeListContentsCommand::m_comboBox
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ChangeListContentsCommand10m_comboBox(
    qdesigner_internal::ChangeListContentsCommand *self,
    QComboBox *value) {
  self->m_comboBox = QPointer<QComboBox>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ChangeListContentsCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ChangeListContentsCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ChangeListContentsCommand>());
}
