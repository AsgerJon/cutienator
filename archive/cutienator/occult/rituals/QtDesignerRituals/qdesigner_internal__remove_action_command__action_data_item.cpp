//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::RemoveActionCommand::ActionDataItem::ActionDataItem(Q
//      Action *_before, QWidget *_widget)
extern "C" Q_DECL_EXPORT
qdesigner_internal::RemoveActionCommand::ActionDataItem *ritual_ZN18qdesigner_internal19RemoveActionCommand14ActionDataItemC1EP7QActionP7QWidget(
    QAction *_before,
    QWidget *_widget) {
  return new qdesigner_internal::RemoveActionCommand::ActionDataItem(
      _before,
      _widget);
}

//  qdesigner_internal::RemoveActionCommand::ActionDataItem::~ActionDataItem(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19RemoveActionCommand14ActionDataItemD1Ev(
    qdesigner_internal::RemoveActionCommand::ActionDataItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::RemoveActionCommand::ActionDataItem::ActionDataItem(c
//      onst qdesigner_internal::RemoveActionCommand::ActionDataItem &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::RemoveActionCommand::ActionDataItem *ritual_ZN18qdesigner_internal19RemoveActionCommand14ActionDataItemC1ERKS1_(
    const qdesigner_internal::RemoveActionCommand::ActionDataItem *other) {
  return new qdesigner_internal::RemoveActionCommand::ActionDataItem(*other);
}

//  reads the data member QAction *
//      qdesigner_internal::RemoveActionCommand::ActionDataItem::before
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal19RemoveActionCommand14ActionDataItem6before(
    qdesigner_internal::RemoveActionCommand::ActionDataItem *self) {
  return self->before;
}

//  writes the data member QAction *
//      qdesigner_internal::RemoveActionCommand::ActionDataItem::before
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19RemoveActionCommand14ActionDataItem6before(
    qdesigner_internal::RemoveActionCommand::ActionDataItem *self,
    QAction *value) {
  self->before = value;
}

//  reads the data member QWidget *
//      qdesigner_internal::RemoveActionCommand::ActionDataItem::widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal19RemoveActionCommand14ActionDataItem6widget(
    qdesigner_internal::RemoveActionCommand::ActionDataItem *self) {
  return self->widget;
}

//  writes the data member QWidget *
//      qdesigner_internal::RemoveActionCommand::ActionDataItem::widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19RemoveActionCommand14ActionDataItem6widget(
    qdesigner_internal::RemoveActionCommand::ActionDataItem *self,
    QWidget *value) {
  self->widget = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::RemoveActionCommand::ActionDataItem,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_RemoveActionCommand_ActionDataItem() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::RemoveActionCommand::ActionDataItem>());
}
