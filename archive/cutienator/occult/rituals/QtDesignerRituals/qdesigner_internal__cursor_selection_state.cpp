//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::CursorSelectionState::CursorSelectionState()
extern "C" Q_DECL_EXPORT
qdesigner_internal::CursorSelectionState *ritual_ZN18qdesigner_internal20CursorSelectionStateC1Ev() {
  return new qdesigner_internal::CursorSelectionState();
}

//  void qdesigner_internal::CursorSelectionState::save(const
//      QDesignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20CursorSelectionState4saveEPK28QDesignerFormWindowInterface(
    qdesigner_internal::CursorSelectionState *self,
    const QDesignerFormWindowInterface *formWindow) {
  self->save(formWindow);
}

//  void qdesigner_internal::CursorSelectionState::restore(QDesignerFormWindo
//      wInterface *formWindow) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal20CursorSelectionState7restoreEP28QDesignerFormWindowInterface(
    const qdesigner_internal::CursorSelectionState *self,
    QDesignerFormWindowInterface *formWindow) {
  self->restore(formWindow);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::CursorSelectionState::m_current
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal20CursorSelectionState9m_current(
    qdesigner_internal::CursorSelectionState *self) {
  return (self->m_current).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::CursorSelectionState::m_current
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20CursorSelectionState9m_current(
    qdesigner_internal::CursorSelectionState *self,
    QWidget *value) {
  self->m_current = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::CursorSelectionState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_CursorSelectionState() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::CursorSelectionState>());
}
