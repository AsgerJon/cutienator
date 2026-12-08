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

//  qdesigner_internal::ManageWidgetCommandHelper::ManageWidgetCommandHelper(
//      )
extern "C" Q_DECL_EXPORT
qdesigner_internal::ManageWidgetCommandHelper *ritual_ZN18qdesigner_internal25ManageWidgetCommandHelperC1Ev() {
  return new qdesigner_internal::ManageWidgetCommandHelper();
}

//  void qdesigner_internal::ManageWidgetCommandHelper::init(const
//      QDesignerFormWindowInterface *fw, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper4initEPK28QDesignerFormWindowInterfaceP7QWidget(
    qdesigner_internal::ManageWidgetCommandHelper *self,
    const QDesignerFormWindowInterface *fw,
    QWidget *widget) {
  self->init(fw, widget);
}

//  void qdesigner_internal::ManageWidgetCommandHelper::init(QWidget *widget,
//      const QWidgetList &managedChildren)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper4initEP7QWidgetRK5QListIS2_E(
    qdesigner_internal::ManageWidgetCommandHelper *self,
    QWidget *widget,
    const QList<QWidget *> *managedChildren) {
  self->init(widget, *managedChildren);
}

//  void qdesigner_internal::ManageWidgetCommandHelper::manage(QDesignerFormW
//      indowInterface *fw)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper6manageEP28QDesignerFormWindowInterface(
    qdesigner_internal::ManageWidgetCommandHelper *self,
    QDesignerFormWindowInterface *fw) {
  self->manage(fw);
}

//  void qdesigner_internal::ManageWidgetCommandHelper::unmanage(QDesignerFor
//      mWindowInterface *fw)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ManageWidgetCommandHelper8unmanageEP28QDesignerFormWindowInterface(
    qdesigner_internal::ManageWidgetCommandHelper *self,
    QDesignerFormWindowInterface *fw) {
  self->unmanage(fw);
}

//  const QWidgetList
//      &qdesigner_internal::ManageWidgetCommandHelper::managedChildren()
//      const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal25ManageWidgetCommandHelper15managedChildrenEv(
    const qdesigner_internal::ManageWidgetCommandHelper *self) {
  return new QList<QWidget *>(self->managedChildren());
}

//  qdesigner_internal::ManageWidgetCommandHelper::~ManageWidgetCommandHelper
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal25ManageWidgetCommandHelperD1Ev(
    qdesigner_internal::ManageWidgetCommandHelper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::ManageWidgetCommandHelper::ManageWidgetCommandHelper(
//      const qdesigner_internal::ManageWidgetCommandHelper &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ManageWidgetCommandHelper *ritual_ZN18qdesigner_internal25ManageWidgetCommandHelperC1ERKS0_(
    const qdesigner_internal::ManageWidgetCommandHelper *other) {
  return new qdesigner_internal::ManageWidgetCommandHelper(*other);
}

//  reads the data member QWidget *
//      qdesigner_internal::ManageWidgetCommandHelper::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal25ManageWidgetCommandHelper8m_widget(
    qdesigner_internal::ManageWidgetCommandHelper *self) {
  return self->m_widget;
}

//  writes the data member QWidget *
//      qdesigner_internal::ManageWidgetCommandHelper::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ManageWidgetCommandHelper8m_widget(
    qdesigner_internal::ManageWidgetCommandHelper *self,
    QWidget *value) {
  self->m_widget = value;
}

//  reads the data member QWidgetList
//      qdesigner_internal::ManageWidgetCommandHelper::m_managedChildren
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal25ManageWidgetCommandHelper17m_managedChildren(
    qdesigner_internal::ManageWidgetCommandHelper *self) {
  return &self->m_managedChildren;
}

//  writes the data member QWidgetList
//      qdesigner_internal::ManageWidgetCommandHelper::m_managedChildren
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal25ManageWidgetCommandHelper17m_managedChildren(
    qdesigner_internal::ManageWidgetCommandHelper *self,
    const QList<QWidget *> *value) {
  self->m_managedChildren = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ManageWidgetCommandHelper, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ManageWidgetCommandHelper() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ManageWidgetCommandHelper>());
}
