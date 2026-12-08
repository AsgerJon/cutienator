//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_formeditorcommand_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_formeditorcommand_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  qdesigner_internal::QDesignerFormEditorCommand::QDesignerFormEditorComman
//      d(const QString &description, QDesignerFormEditorInterface *core)
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerFormEditorCommand *ritual_ZN18qdesigner_internal26QDesignerFormEditorCommandC1ERK7QStringP28QDesignerFormEditorInterface(
    const QString *description,
    QDesignerFormEditorInterface *core) {
  return new qdesigner_internal::QDesignerFormEditorCommand(
      *description,
      core);
}

//  QDesignerFormEditorInterface
//      *qdesigner_internal::QDesignerFormEditorCommand::core() const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK18qdesigner_internal26QDesignerFormEditorCommand4coreEv(
    const qdesigner_internal::QDesignerFormEditorCommand *self) {
  return self->core();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtDesigner/abstractformeditor.h>

//  reads the data member QPointer<QDesignerFormEditorInterface>
//      qdesigner_internal::QDesignerFormEditorCommand::m_core
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_get_18qdesigner_internal26QDesignerFormEditorCommand6m_core(
    qdesigner_internal::QDesignerFormEditorCommand *self) {
  return (self->m_core).data();
}

//  writes the data member QPointer<QDesignerFormEditorInterface>
//      qdesigner_internal::QDesignerFormEditorCommand::m_core
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal26QDesignerFormEditorCommand6m_core(
    qdesigner_internal::QDesignerFormEditorCommand *self,
    QDesignerFormEditorInterface *value) {
  self->m_core = QPointer<QDesignerFormEditorInterface>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::QDesignerFormEditorCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_QDesignerFormEditorCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::QDesignerFormEditorCommand>());
}
