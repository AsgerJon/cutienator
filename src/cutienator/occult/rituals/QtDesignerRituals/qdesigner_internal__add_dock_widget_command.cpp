//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::AddDockWidgetCommand::AddDockWidgetCommand(QDesignerF
//      ormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::AddDockWidgetCommand *ritual_ZN18qdesigner_internal20AddDockWidgetCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::AddDockWidgetCommand(formWindow);
}

//  void qdesigner_internal::AddDockWidgetCommand::init(QMainWindow
//      *mainWindow, QDockWidget *dockWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20AddDockWidgetCommand4initEP11QMainWindowP11QDockWidget(
    qdesigner_internal::AddDockWidgetCommand *self,
    QMainWindow *mainWindow,
    QDockWidget *dockWidget) {
  self->init(mainWindow, dockWidget);
}

//  void qdesigner_internal::AddDockWidgetCommand::init(QMainWindow
//      *mainWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20AddDockWidgetCommand4initEP11QMainWindow(
    qdesigner_internal::AddDockWidgetCommand *self,
    QMainWindow *mainWindow) {
  self->init(mainWindow);
}

//  void qdesigner_internal::AddDockWidgetCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20AddDockWidgetCommand4undoEv(
    qdesigner_internal::AddDockWidgetCommand *self) {
  self->undo();
}

//  void qdesigner_internal::AddDockWidgetCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20AddDockWidgetCommand4redoEv(
    qdesigner_internal::AddDockWidgetCommand *self) {
  self->redo();
}

//  void qdesigner_internal::AddDockWidgetCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal20AddDockWidgetCommand4undoEv(
    qdesigner_internal::AddDockWidgetCommand *self) {
  self->qdesigner_internal::AddDockWidgetCommand::undo();
}

//  void qdesigner_internal::AddDockWidgetCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal20AddDockWidgetCommand4redoEv(
    qdesigner_internal::AddDockWidgetCommand *self) {
  self->qdesigner_internal::AddDockWidgetCommand::redo();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QMainWindow>
//      qdesigner_internal::AddDockWidgetCommand::m_mainWindow
extern "C" Q_DECL_EXPORT
QMainWindow *ritual_get_18qdesigner_internal20AddDockWidgetCommand12m_mainWindow(
    qdesigner_internal::AddDockWidgetCommand *self) {
  return (self->m_mainWindow).data();
}

//  writes the data member QPointer<QMainWindow>
//      qdesigner_internal::AddDockWidgetCommand::m_mainWindow
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20AddDockWidgetCommand12m_mainWindow(
    qdesigner_internal::AddDockWidgetCommand *self,
    QMainWindow *value) {
  self->m_mainWindow = QPointer<QMainWindow>(value);
}

//  reads the data member QPointer<QDockWidget>
//      qdesigner_internal::AddDockWidgetCommand::m_dockWidget
extern "C" Q_DECL_EXPORT
QDockWidget *ritual_get_18qdesigner_internal20AddDockWidgetCommand12m_dockWidget(
    qdesigner_internal::AddDockWidgetCommand *self) {
  return (self->m_dockWidget).data();
}

//  writes the data member QPointer<QDockWidget>
//      qdesigner_internal::AddDockWidgetCommand::m_dockWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20AddDockWidgetCommand12m_dockWidget(
    qdesigner_internal::AddDockWidgetCommand *self,
    QDockWidget *value) {
  self->m_dockWidget = QPointer<QDockWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::AddDockWidgetCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_AddDockWidgetCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::AddDockWidgetCommand>());
}
