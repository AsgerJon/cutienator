//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::ReparentWidgetCommand::ReparentWidgetCommand(QDesigne
//      rFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ReparentWidgetCommand *ritual_ZN18qdesigner_internal21ReparentWidgetCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::ReparentWidgetCommand(formWindow);
}

//  void qdesigner_internal::ReparentWidgetCommand::init(QWidget *widget,
//      QWidget *parentWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal21ReparentWidgetCommand4initEP7QWidgetS2_(
    qdesigner_internal::ReparentWidgetCommand *self,
    QWidget *widget,
    QWidget *parentWidget) {
  self->init(widget, parentWidget);
}

//  void qdesigner_internal::ReparentWidgetCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal21ReparentWidgetCommand4redoEv(
    qdesigner_internal::ReparentWidgetCommand *self) {
  self->redo();
}

//  void qdesigner_internal::ReparentWidgetCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal21ReparentWidgetCommand4undoEv(
    qdesigner_internal::ReparentWidgetCommand *self) {
  self->undo();
}

//  void qdesigner_internal::ReparentWidgetCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal21ReparentWidgetCommand4redoEv(
    qdesigner_internal::ReparentWidgetCommand *self) {
  self->qdesigner_internal::ReparentWidgetCommand::redo();
}

//  void qdesigner_internal::ReparentWidgetCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal21ReparentWidgetCommand4undoEv(
    qdesigner_internal::ReparentWidgetCommand *self) {
  self->qdesigner_internal::ReparentWidgetCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qlist.h>

//  reads the data member QPoint
//      qdesigner_internal::ReparentWidgetCommand::m_oldPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal21ReparentWidgetCommand8m_oldPos(
    qdesigner_internal::ReparentWidgetCommand *self) {
  return &self->m_oldPos;
}

//  writes the data member QPoint
//      qdesigner_internal::ReparentWidgetCommand::m_oldPos
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21ReparentWidgetCommand8m_oldPos(
    qdesigner_internal::ReparentWidgetCommand *self,
    const QPoint *value) {
  self->m_oldPos = *value;
}

//  reads the data member QPoint
//      qdesigner_internal::ReparentWidgetCommand::m_newPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal21ReparentWidgetCommand8m_newPos(
    qdesigner_internal::ReparentWidgetCommand *self) {
  return &self->m_newPos;
}

//  writes the data member QPoint
//      qdesigner_internal::ReparentWidgetCommand::m_newPos
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21ReparentWidgetCommand8m_newPos(
    qdesigner_internal::ReparentWidgetCommand *self,
    const QPoint *value) {
  self->m_newPos = *value;
}

//  reads the data member QWidgetList
//      qdesigner_internal::ReparentWidgetCommand::m_oldParentList
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal21ReparentWidgetCommand15m_oldParentList(
    qdesigner_internal::ReparentWidgetCommand *self) {
  return &self->m_oldParentList;
}

//  writes the data member QWidgetList
//      qdesigner_internal::ReparentWidgetCommand::m_oldParentList
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21ReparentWidgetCommand15m_oldParentList(
    qdesigner_internal::ReparentWidgetCommand *self,
    const QList<QWidget *> *value) {
  self->m_oldParentList = *value;
}

//  reads the data member QWidgetList
//      qdesigner_internal::ReparentWidgetCommand::m_oldParentZOrder
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal21ReparentWidgetCommand17m_oldParentZOrder(
    qdesigner_internal::ReparentWidgetCommand *self) {
  return &self->m_oldParentZOrder;
}

//  writes the data member QWidgetList
//      qdesigner_internal::ReparentWidgetCommand::m_oldParentZOrder
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21ReparentWidgetCommand17m_oldParentZOrder(
    qdesigner_internal::ReparentWidgetCommand *self,
    const QList<QWidget *> *value) {
  self->m_oldParentZOrder = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ReparentWidgetCommand::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal21ReparentWidgetCommand8m_widget(
    qdesigner_internal::ReparentWidgetCommand *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ReparentWidgetCommand::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21ReparentWidgetCommand8m_widget(
    qdesigner_internal::ReparentWidgetCommand *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ReparentWidgetCommand::m_oldParentWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal21ReparentWidgetCommand17m_oldParentWidget(
    qdesigner_internal::ReparentWidgetCommand *self) {
  return (self->m_oldParentWidget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ReparentWidgetCommand::m_oldParentWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21ReparentWidgetCommand17m_oldParentWidget(
    qdesigner_internal::ReparentWidgetCommand *self,
    QWidget *value) {
  self->m_oldParentWidget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ReparentWidgetCommand::m_newParentWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal21ReparentWidgetCommand17m_newParentWidget(
    qdesigner_internal::ReparentWidgetCommand *self) {
  return (self->m_newParentWidget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ReparentWidgetCommand::m_newParentWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21ReparentWidgetCommand17m_newParentWidget(
    qdesigner_internal::ReparentWidgetCommand *self,
    QWidget *value) {
  self->m_newParentWidget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ReparentWidgetCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ReparentWidgetCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ReparentWidgetCommand>());
}
