//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  qdesigner_internal::ChangeLayoutItemGeometry::ChangeLayoutItemGeometry(QD
//      esignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ChangeLayoutItemGeometry *ritual_ZN18qdesigner_internal24ChangeLayoutItemGeometryC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::ChangeLayoutItemGeometry(formWindow);
}

//  void qdesigner_internal::ChangeLayoutItemGeometry::init(QWidget *widget,
//      int row, int column, int rowspan, int colspan)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeLayoutItemGeometry4initEP7QWidgetiiii(
    qdesigner_internal::ChangeLayoutItemGeometry *self,
    QWidget *widget,
    int row,
    int column,
    int rowspan,
    int colspan) {
  self->init(widget, row, column, rowspan, colspan);
}

//  void qdesigner_internal::ChangeLayoutItemGeometry::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeLayoutItemGeometry4redoEv(
    qdesigner_internal::ChangeLayoutItemGeometry *self) {
  self->redo();
}

//  void qdesigner_internal::ChangeLayoutItemGeometry::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeLayoutItemGeometry4undoEv(
    qdesigner_internal::ChangeLayoutItemGeometry *self) {
  self->undo();
}

//  void
//      qdesigner_internal::ChangeLayoutItemGeometry::changeItemPosition(cons
//      t QRect &g)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeLayoutItemGeometry18changeItemPositionERK5QRect(
    qdesigner_internal::ChangeLayoutItemGeometry *self,
    const QRect *g) {
  self->changeItemPosition(*g);
}

//  void qdesigner_internal::ChangeLayoutItemGeometry::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24ChangeLayoutItemGeometry4redoEv(
    qdesigner_internal::ChangeLayoutItemGeometry *self) {
  self->qdesigner_internal::ChangeLayoutItemGeometry::redo();
}

//  void qdesigner_internal::ChangeLayoutItemGeometry::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24ChangeLayoutItemGeometry4undoEv(
    qdesigner_internal::ChangeLayoutItemGeometry *self) {
  self->qdesigner_internal::ChangeLayoutItemGeometry::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRect
//      qdesigner_internal::ChangeLayoutItemGeometry::m_oldInfo
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal24ChangeLayoutItemGeometry9m_oldInfo(
    qdesigner_internal::ChangeLayoutItemGeometry *self) {
  return &self->m_oldInfo;
}

//  writes the data member QRect
//      qdesigner_internal::ChangeLayoutItemGeometry::m_oldInfo
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24ChangeLayoutItemGeometry9m_oldInfo(
    qdesigner_internal::ChangeLayoutItemGeometry *self,
    const QRect *value) {
  self->m_oldInfo = *value;
}

//  reads the data member QRect
//      qdesigner_internal::ChangeLayoutItemGeometry::m_newInfo
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal24ChangeLayoutItemGeometry9m_newInfo(
    qdesigner_internal::ChangeLayoutItemGeometry *self) {
  return &self->m_newInfo;
}

//  writes the data member QRect
//      qdesigner_internal::ChangeLayoutItemGeometry::m_newInfo
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24ChangeLayoutItemGeometry9m_newInfo(
    qdesigner_internal::ChangeLayoutItemGeometry *self,
    const QRect *value) {
  self->m_newInfo = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ChangeLayoutItemGeometry::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal24ChangeLayoutItemGeometry8m_widget(
    qdesigner_internal::ChangeLayoutItemGeometry *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ChangeLayoutItemGeometry::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24ChangeLayoutItemGeometry8m_widget(
    qdesigner_internal::ChangeLayoutItemGeometry *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ChangeLayoutItemGeometry, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ChangeLayoutItemGeometry() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ChangeLayoutItemGeometry>());
}
