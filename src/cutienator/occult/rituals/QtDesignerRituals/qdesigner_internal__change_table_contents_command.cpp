//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::ChangeTableContentsCommand::ChangeTableContentsComman
//      d(QDesignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ChangeTableContentsCommand *ritual_ZN18qdesigner_internal26ChangeTableContentsCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::ChangeTableContentsCommand(formWindow);
}

//  void qdesigner_internal::ChangeTableContentsCommand::init(QTableWidget
//      *tableWidget, const TableWidgetContents &oldCont, const
//      TableWidgetContents &newCont)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal26ChangeTableContentsCommand4initEP12QTableWidgetRKNS_19TableWidgetContentsES5_(
    qdesigner_internal::ChangeTableContentsCommand *self,
    QTableWidget *tableWidget,
    const qdesigner_internal::TableWidgetContents *oldCont,
    const qdesigner_internal::TableWidgetContents *newCont) {
  self->init(tableWidget, *oldCont, *newCont);
}

//  void qdesigner_internal::ChangeTableContentsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal26ChangeTableContentsCommand4redoEv(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  self->redo();
}

//  void qdesigner_internal::ChangeTableContentsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal26ChangeTableContentsCommand4undoEv(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  self->undo();
}

//  void qdesigner_internal::ChangeTableContentsCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal26ChangeTableContentsCommand4redoEv(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  self->qdesigner_internal::ChangeTableContentsCommand::redo();
}

//  void qdesigner_internal::ChangeTableContentsCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal26ChangeTableContentsCommand4undoEv(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  self->qdesigner_internal::ChangeTableContentsCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member TableWidgetContents
//      qdesigner_internal::ChangeTableContentsCommand::m_oldContents
extern "C" Q_DECL_EXPORT
qdesigner_internal::TableWidgetContents *ritual_get_18qdesigner_internal26ChangeTableContentsCommand13m_oldContents(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  return &self->m_oldContents;
}

//  writes the data member TableWidgetContents
//      qdesigner_internal::ChangeTableContentsCommand::m_oldContents
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal26ChangeTableContentsCommand13m_oldContents(
    qdesigner_internal::ChangeTableContentsCommand *self,
    const qdesigner_internal::TableWidgetContents *value) {
  self->m_oldContents = *value;
}

//  reads the data member TableWidgetContents
//      qdesigner_internal::ChangeTableContentsCommand::m_newContents
extern "C" Q_DECL_EXPORT
qdesigner_internal::TableWidgetContents *ritual_get_18qdesigner_internal26ChangeTableContentsCommand13m_newContents(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  return &self->m_newContents;
}

//  writes the data member TableWidgetContents
//      qdesigner_internal::ChangeTableContentsCommand::m_newContents
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal26ChangeTableContentsCommand13m_newContents(
    qdesigner_internal::ChangeTableContentsCommand *self,
    const qdesigner_internal::TableWidgetContents *value) {
  self->m_newContents = *value;
}

//  reads the data member DesignerIconCache *
//      qdesigner_internal::ChangeTableContentsCommand::m_iconCache
extern "C" Q_DECL_EXPORT
qdesigner_internal::DesignerIconCache *ritual_get_18qdesigner_internal26ChangeTableContentsCommand11m_iconCache(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  return self->m_iconCache;
}

//  writes the data member DesignerIconCache *
//      qdesigner_internal::ChangeTableContentsCommand::m_iconCache
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal26ChangeTableContentsCommand11m_iconCache(
    qdesigner_internal::ChangeTableContentsCommand *self,
    qdesigner_internal::DesignerIconCache *value) {
  self->m_iconCache = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QTableWidget>
//      qdesigner_internal::ChangeTableContentsCommand::m_tableWidget
extern "C" Q_DECL_EXPORT
QTableWidget *ritual_get_18qdesigner_internal26ChangeTableContentsCommand13m_tableWidget(
    qdesigner_internal::ChangeTableContentsCommand *self) {
  return (self->m_tableWidget).data();
}

//  writes the data member QPointer<QTableWidget>
//      qdesigner_internal::ChangeTableContentsCommand::m_tableWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal26ChangeTableContentsCommand13m_tableWidget(
    qdesigner_internal::ChangeTableContentsCommand *self,
    QTableWidget *value) {
  self->m_tableWidget = QPointer<QTableWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ChangeTableContentsCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ChangeTableContentsCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ChangeTableContentsCommand>());
}
