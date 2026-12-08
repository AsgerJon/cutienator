//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::DeleteStatusBarCommand::DeleteStatusBarCommand(QDesig
//      nerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::DeleteStatusBarCommand *ritual_ZN18qdesigner_internal22DeleteStatusBarCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::DeleteStatusBarCommand(formWindow);
}

//  void qdesigner_internal::DeleteStatusBarCommand::init(QStatusBar
//      *statusBar)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22DeleteStatusBarCommand4initEP10QStatusBar(
    qdesigner_internal::DeleteStatusBarCommand *self,
    QStatusBar *statusBar) {
  self->init(statusBar);
}

//  void qdesigner_internal::DeleteStatusBarCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22DeleteStatusBarCommand4undoEv(
    qdesigner_internal::DeleteStatusBarCommand *self) {
  self->undo();
}

//  void qdesigner_internal::DeleteStatusBarCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22DeleteStatusBarCommand4redoEv(
    qdesigner_internal::DeleteStatusBarCommand *self) {
  self->redo();
}

//  void qdesigner_internal::DeleteStatusBarCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal22DeleteStatusBarCommand4undoEv(
    qdesigner_internal::DeleteStatusBarCommand *self) {
  self->qdesigner_internal::DeleteStatusBarCommand::undo();
}

//  void qdesigner_internal::DeleteStatusBarCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal22DeleteStatusBarCommand4redoEv(
    qdesigner_internal::DeleteStatusBarCommand *self) {
  self->qdesigner_internal::DeleteStatusBarCommand::redo();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QMainWindow>
//      qdesigner_internal::DeleteStatusBarCommand::m_mainWindow
extern "C" Q_DECL_EXPORT
QMainWindow *ritual_get_18qdesigner_internal22DeleteStatusBarCommand12m_mainWindow(
    qdesigner_internal::DeleteStatusBarCommand *self) {
  return (self->m_mainWindow).data();
}

//  writes the data member QPointer<QMainWindow>
//      qdesigner_internal::DeleteStatusBarCommand::m_mainWindow
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22DeleteStatusBarCommand12m_mainWindow(
    qdesigner_internal::DeleteStatusBarCommand *self,
    QMainWindow *value) {
  self->m_mainWindow = QPointer<QMainWindow>(value);
}

//  reads the data member QPointer<QStatusBar>
//      qdesigner_internal::DeleteStatusBarCommand::m_statusBar
extern "C" Q_DECL_EXPORT
QStatusBar *ritual_get_18qdesigner_internal22DeleteStatusBarCommand11m_statusBar(
    qdesigner_internal::DeleteStatusBarCommand *self) {
  return (self->m_statusBar).data();
}

//  writes the data member QPointer<QStatusBar>
//      qdesigner_internal::DeleteStatusBarCommand::m_statusBar
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22DeleteStatusBarCommand11m_statusBar(
    qdesigner_internal::DeleteStatusBarCommand *self,
    QStatusBar *value) {
  self->m_statusBar = QPointer<QStatusBar>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::DeleteStatusBarCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_DeleteStatusBarCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::DeleteStatusBarCommand>());
}
