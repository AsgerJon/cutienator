//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A qdesigner_internal::AddContainerWidgetPageCommand that Python can take functions over in. Every qdesigner_internal::AddContainerWidgetPageCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_AddContainerWidgetPageCommandCall0)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_AddContainerWidgetPageCommandCall1)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_AddContainerWidgetPageCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_AddContainerWidgetPageCommandCall3)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_AddContainerWidgetPageCommand : public qdesigner_internal::AddContainerWidgetPageCommand {
public:
  using qdesigner_internal::AddContainerWidgetPageCommand::AddContainerWidgetPageCommand;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand4redoEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand4undoEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZNK12QUndoCommand2idEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand9mergeWithEPKS_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
    return false;
  }

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::AddContainerWidgetPageCommand::redo()
  void redo() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_AddContainerWidgetPageCommandCall0 call = reinterpret_cast<Cuteqdesigner_internal_AddContainerWidgetPageCommandCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::AddContainerWidgetPageCommand::redo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::AddContainerWidgetPageCommand::undo()
  void undo() override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_AddContainerWidgetPageCommandCall1 call = reinterpret_cast<Cuteqdesigner_internal_AddContainerWidgetPageCommandCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::AddContainerWidgetPageCommand::undo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  int QUndoCommand::id() const
  int id() const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_AddContainerWidgetPageCommandCall2 call = reinterpret_cast<Cuteqdesigner_internal_AddContainerWidgetPageCommandCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QUndoCommand::id();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  bool QUndoCommand::mergeWith(const QUndoCommand *other)
  bool mergeWith(const QUndoCommand *other) override {
    if (taken[3]) {
      int handled = 0;
      Cuteqdesigner_internal_AddContainerWidgetPageCommandCall3 call = reinterpret_cast<Cuteqdesigner_internal_AddContainerWidgetPageCommandCall3>(taken[3]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::AddContainerWidgetPageCommand::AddContainerWidgetPage
//      Command(QDesignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::AddContainerWidgetPageCommand *ritual_ZN18qdesigner_internal29AddContainerWidgetPageCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_AddContainerWidgetPageCommand(
      formWindow);
}

//  qdesigner_internal::AddContainerWidgetPageCommand::~AddContainerWidgetPag
//      eCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29AddContainerWidgetPageCommandD1Ev(
    qdesigner_internal::AddContainerWidgetPageCommand *self) {
  delete self;
}

//  void qdesigner_internal::AddContainerWidgetPageCommand::init(QWidget
//      *containerWidget, ContainerType ct, InsertionMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29AddContainerWidgetPageCommand4initEP7QWidgetNS_13ContainerTypeENS0_13InsertionModeE(
    qdesigner_internal::AddContainerWidgetPageCommand *self,
    QWidget *containerWidget,
    qdesigner_internal::ContainerType ct,
    qdesigner_internal::AddContainerWidgetPageCommand::InsertionMode mode) {
  self->init(containerWidget, ct, mode);
}

//  void qdesigner_internal::AddContainerWidgetPageCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29AddContainerWidgetPageCommand4redoEv(
    qdesigner_internal::AddContainerWidgetPageCommand *self) {
  self->redo();
}

//  void qdesigner_internal::AddContainerWidgetPageCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29AddContainerWidgetPageCommand4undoEv(
    qdesigner_internal::AddContainerWidgetPageCommand *self) {
  self->undo();
}

//  a Python function taken by a
//      Cuteqdesigner_internal_AddContainerWidgetPageCommand, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_AddContainerWidgetPageCommand(
    qdesigner_internal::AddContainerWidgetPageCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_AddContainerWidgetPageCommand *>(self)->take(key, call);
}

//  void qdesigner_internal::AddContainerWidgetPageCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal29AddContainerWidgetPageCommand4redoEv(
    qdesigner_internal::AddContainerWidgetPageCommand *self) {
  self->qdesigner_internal::AddContainerWidgetPageCommand::redo();
}

//  void qdesigner_internal::AddContainerWidgetPageCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal29AddContainerWidgetPageCommand4undoEv(
    qdesigner_internal::AddContainerWidgetPageCommand *self) {
  self->qdesigner_internal::AddContainerWidgetPageCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::AddContainerWidgetPageCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_AddContainerWidgetPageCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::AddContainerWidgetPageCommand>());
}
