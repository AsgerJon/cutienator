//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qwidget.h>
#include <QtCore/qlist.h>

//  qdesigner_internal::TabOrderCommand::TabOrderCommand(QDesignerFormWindowI
//      nterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::TabOrderCommand *ritual_ZN18qdesigner_internal15TabOrderCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::TabOrderCommand(formWindow);
}

//  void qdesigner_internal::TabOrderCommand::init(const QWidgetList
//      &newTabOrder)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15TabOrderCommand4initERK5QListIP7QWidgetE(
    qdesigner_internal::TabOrderCommand *self,
    const QList<QWidget *> *newTabOrder) {
  self->init(*newTabOrder);
}

//  QWidgetList qdesigner_internal::TabOrderCommand::oldTabOrder() const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal15TabOrderCommand11oldTabOrderEv(
    const qdesigner_internal::TabOrderCommand *self) {
  return new QList<QWidget *>(self->oldTabOrder());
}

//  QWidgetList qdesigner_internal::TabOrderCommand::newTabOrder() const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal15TabOrderCommand11newTabOrderEv(
    const qdesigner_internal::TabOrderCommand *self) {
  return new QList<QWidget *>(self->newTabOrder());
}

//  void qdesigner_internal::TabOrderCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15TabOrderCommand4redoEv(
    qdesigner_internal::TabOrderCommand *self) {
  self->redo();
}

//  void qdesigner_internal::TabOrderCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15TabOrderCommand4undoEv(
    qdesigner_internal::TabOrderCommand *self) {
  self->undo();
}

//  void qdesigner_internal::TabOrderCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal15TabOrderCommand4redoEv(
    qdesigner_internal::TabOrderCommand *self) {
  self->qdesigner_internal::TabOrderCommand::redo();
}

//  void qdesigner_internal::TabOrderCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal15TabOrderCommand4undoEv(
    qdesigner_internal::TabOrderCommand *self) {
  self->qdesigner_internal::TabOrderCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QDesignerMetaDataBaseItemInterface *
//      qdesigner_internal::TabOrderCommand::m_widgetItem
extern "C" Q_DECL_EXPORT
QDesignerMetaDataBaseItemInterface *ritual_get_18qdesigner_internal15TabOrderCommand12m_widgetItem(
    qdesigner_internal::TabOrderCommand *self) {
  return self->m_widgetItem;
}

//  writes the data member QDesignerMetaDataBaseItemInterface *
//      qdesigner_internal::TabOrderCommand::m_widgetItem
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal15TabOrderCommand12m_widgetItem(
    qdesigner_internal::TabOrderCommand *self,
    QDesignerMetaDataBaseItemInterface *value) {
  self->m_widgetItem = value;
}

//  reads the data member QWidgetList
//      qdesigner_internal::TabOrderCommand::m_oldTabOrder
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal15TabOrderCommand13m_oldTabOrder(
    qdesigner_internal::TabOrderCommand *self) {
  return &self->m_oldTabOrder;
}

//  writes the data member QWidgetList
//      qdesigner_internal::TabOrderCommand::m_oldTabOrder
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal15TabOrderCommand13m_oldTabOrder(
    qdesigner_internal::TabOrderCommand *self,
    const QList<QWidget *> *value) {
  self->m_oldTabOrder = *value;
}

//  reads the data member QWidgetList
//      qdesigner_internal::TabOrderCommand::m_newTabOrder
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal15TabOrderCommand13m_newTabOrder(
    qdesigner_internal::TabOrderCommand *self) {
  return &self->m_newTabOrder;
}

//  writes the data member QWidgetList
//      qdesigner_internal::TabOrderCommand::m_newTabOrder
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal15TabOrderCommand13m_newTabOrder(
    qdesigner_internal::TabOrderCommand *self,
    const QList<QWidget *> *value) {
  self->m_newTabOrder = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::TabOrderCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_TabOrderCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::TabOrderCommand>());
}
