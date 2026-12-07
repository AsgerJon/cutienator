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

//  void qdesigner_internal::ChangeZOrderCommand::init(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19ChangeZOrderCommand4initEP7QWidget(
    qdesigner_internal::ChangeZOrderCommand *self,
    QWidget *widget) {
  self->init(widget);
}

//  void qdesigner_internal::ChangeZOrderCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19ChangeZOrderCommand4redoEv(
    qdesigner_internal::ChangeZOrderCommand *self) {
  self->redo();
}

//  void qdesigner_internal::ChangeZOrderCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19ChangeZOrderCommand4undoEv(
    qdesigner_internal::ChangeZOrderCommand *self) {
  self->undo();
}

//  QWidgetList qdesigner_internal::ChangeZOrderCommand::reorderWidget(const
//      QWidgetList &list, QWidget *widget) const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal19ChangeZOrderCommand13reorderWidgetERK5QListIP7QWidgetES3_(
    const qdesigner_internal::ChangeZOrderCommand *self,
    const QList<QWidget *> *list,
    QWidget *widget) {
  return new QList<QWidget *>(self->reorderWidget(*list, widget));
}

//  void qdesigner_internal::ChangeZOrderCommand::reorder(QWidget *widget)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal19ChangeZOrderCommand7reorderEP7QWidget(
    const qdesigner_internal::ChangeZOrderCommand *self,
    QWidget *widget) {
  self->reorder(widget);
}

//  void qdesigner_internal::ChangeZOrderCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal19ChangeZOrderCommand4redoEv(
    qdesigner_internal::ChangeZOrderCommand *self) {
  self->qdesigner_internal::ChangeZOrderCommand::redo();
}

//  void qdesigner_internal::ChangeZOrderCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal19ChangeZOrderCommand4undoEv(
    qdesigner_internal::ChangeZOrderCommand *self) {
  self->qdesigner_internal::ChangeZOrderCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWidgetList
//      qdesigner_internal::ChangeZOrderCommand::m_oldParentZOrder
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal19ChangeZOrderCommand17m_oldParentZOrder(
    qdesigner_internal::ChangeZOrderCommand *self) {
  return &self->m_oldParentZOrder;
}

//  writes the data member QWidgetList
//      qdesigner_internal::ChangeZOrderCommand::m_oldParentZOrder
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19ChangeZOrderCommand17m_oldParentZOrder(
    qdesigner_internal::ChangeZOrderCommand *self,
    const QList<QWidget *> *value) {
  self->m_oldParentZOrder = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ChangeZOrderCommand::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal19ChangeZOrderCommand8m_widget(
    qdesigner_internal::ChangeZOrderCommand *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ChangeZOrderCommand::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19ChangeZOrderCommand8m_widget(
    qdesigner_internal::ChangeZOrderCommand *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ChangeZOrderCommand::m_oldPreceding
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal19ChangeZOrderCommand14m_oldPreceding(
    qdesigner_internal::ChangeZOrderCommand *self) {
  return (self->m_oldPreceding).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ChangeZOrderCommand::m_oldPreceding
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19ChangeZOrderCommand14m_oldPreceding(
    qdesigner_internal::ChangeZOrderCommand *self,
    QWidget *value) {
  self->m_oldPreceding = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ChangeZOrderCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ChangeZOrderCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ChangeZOrderCommand>());
}
