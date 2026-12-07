//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::AdjustWidgetSizeCommand::AdjustWidgetSizeCommand(QDes
//      ignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::AdjustWidgetSizeCommand *ritual_ZN18qdesigner_internal23AdjustWidgetSizeCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::AdjustWidgetSizeCommand(formWindow);
}

//  void qdesigner_internal::AdjustWidgetSizeCommand::init(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal23AdjustWidgetSizeCommand4initEP7QWidget(
    qdesigner_internal::AdjustWidgetSizeCommand *self,
    QWidget *widget) {
  self->init(widget);
}

//  void qdesigner_internal::AdjustWidgetSizeCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal23AdjustWidgetSizeCommand4redoEv(
    qdesigner_internal::AdjustWidgetSizeCommand *self) {
  self->redo();
}

//  void qdesigner_internal::AdjustWidgetSizeCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal23AdjustWidgetSizeCommand4undoEv(
    qdesigner_internal::AdjustWidgetSizeCommand *self) {
  self->undo();
}

//  QWidget *qdesigner_internal::AdjustWidgetSizeCommand::widgetForAdjust()
//      const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal23AdjustWidgetSizeCommand15widgetForAdjustEv(
    const qdesigner_internal::AdjustWidgetSizeCommand *self) {
  return self->widgetForAdjust();
}

//  void qdesigner_internal::AdjustWidgetSizeCommand::updatePropertyEditor()
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal23AdjustWidgetSizeCommand20updatePropertyEditorEv(
    const qdesigner_internal::AdjustWidgetSizeCommand *self) {
  self->updatePropertyEditor();
}

//  void qdesigner_internal::AdjustWidgetSizeCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal23AdjustWidgetSizeCommand4redoEv(
    qdesigner_internal::AdjustWidgetSizeCommand *self) {
  self->qdesigner_internal::AdjustWidgetSizeCommand::redo();
}

//  void qdesigner_internal::AdjustWidgetSizeCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal23AdjustWidgetSizeCommand4undoEv(
    qdesigner_internal::AdjustWidgetSizeCommand *self) {
  self->qdesigner_internal::AdjustWidgetSizeCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  reads the data member QRect
//      qdesigner_internal::AdjustWidgetSizeCommand::m_geometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal23AdjustWidgetSizeCommand10m_geometry(
    qdesigner_internal::AdjustWidgetSizeCommand *self) {
  return &self->m_geometry;
}

//  writes the data member QRect
//      qdesigner_internal::AdjustWidgetSizeCommand::m_geometry
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal23AdjustWidgetSizeCommand10m_geometry(
    qdesigner_internal::AdjustWidgetSizeCommand *self,
    const QRect *value) {
  self->m_geometry = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::AdjustWidgetSizeCommand::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal23AdjustWidgetSizeCommand8m_widget(
    qdesigner_internal::AdjustWidgetSizeCommand *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::AdjustWidgetSizeCommand::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal23AdjustWidgetSizeCommand8m_widget(
    qdesigner_internal::AdjustWidgetSizeCommand *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::AdjustWidgetSizeCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_AdjustWidgetSizeCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::AdjustWidgetSizeCommand>());
}
