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

//  A qdesigner_internal::ChangeCurrentPageCommand that Python can take functions over in. Every qdesigner_internal::ChangeCurrentPageCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_ChangeCurrentPageCommandCall0)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_ChangeCurrentPageCommandCall1)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_ChangeCurrentPageCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_ChangeCurrentPageCommandCall3)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_ChangeCurrentPageCommand : public qdesigner_internal::ChangeCurrentPageCommand {
public:
  using qdesigner_internal::ChangeCurrentPageCommand::ChangeCurrentPageCommand;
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
  //  void qdesigner_internal::ChangeCurrentPageCommand::redo()
  void redo() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_ChangeCurrentPageCommandCall0 call = reinterpret_cast<Cuteqdesigner_internal_ChangeCurrentPageCommandCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::ChangeCurrentPageCommand::redo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::ChangeCurrentPageCommand::undo()
  void undo() override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_ChangeCurrentPageCommandCall1 call = reinterpret_cast<Cuteqdesigner_internal_ChangeCurrentPageCommandCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::ChangeCurrentPageCommand::undo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  int QUndoCommand::id() const
  int id() const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_ChangeCurrentPageCommandCall2 call = reinterpret_cast<Cuteqdesigner_internal_ChangeCurrentPageCommandCall2>(taken[2]);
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
      Cuteqdesigner_internal_ChangeCurrentPageCommandCall3 call = reinterpret_cast<Cuteqdesigner_internal_ChangeCurrentPageCommandCall3>(taken[3]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::ChangeCurrentPageCommand::ChangeCurrentPageCommand(QD
//      esignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ChangeCurrentPageCommand *ritual_ZN18qdesigner_internal24ChangeCurrentPageCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_ChangeCurrentPageCommand(formWindow);
}

//  qdesigner_internal::ChangeCurrentPageCommand::~ChangeCurrentPageCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeCurrentPageCommandD1Ev(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  delete self;
}

//  QDesignerContainerExtension
//      *qdesigner_internal::ChangeCurrentPageCommand::containerExtension()
//      const
extern "C" Q_DECL_EXPORT
QDesignerContainerExtension *ritual_ZNK18qdesigner_internal24ChangeCurrentPageCommand18containerExtensionEv(
    const qdesigner_internal::ChangeCurrentPageCommand *self) {
  return self->containerExtension();
}

//  void qdesigner_internal::ChangeCurrentPageCommand::init(QWidget
//      *containerWidget, int newIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeCurrentPageCommand4initEP7QWidgeti(
    qdesigner_internal::ChangeCurrentPageCommand *self,
    QWidget *containerWidget,
    int newIndex) {
  self->init(containerWidget, newIndex);
}

//  void qdesigner_internal::ChangeCurrentPageCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeCurrentPageCommand4redoEv(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  self->redo();
}

//  void qdesigner_internal::ChangeCurrentPageCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24ChangeCurrentPageCommand4undoEv(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  self->undo();
}

//  a Python function taken by a
//      Cuteqdesigner_internal_ChangeCurrentPageCommand, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_ChangeCurrentPageCommand(
    qdesigner_internal::ChangeCurrentPageCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_ChangeCurrentPageCommand *>(self)->take(key, call);
}

//  void qdesigner_internal::ChangeCurrentPageCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24ChangeCurrentPageCommand4redoEv(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  self->qdesigner_internal::ChangeCurrentPageCommand::redo();
}

//  void qdesigner_internal::ChangeCurrentPageCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24ChangeCurrentPageCommand4undoEv(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  self->qdesigner_internal::ChangeCurrentPageCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      qdesigner_internal::ChangeCurrentPageCommand::m_oldIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal24ChangeCurrentPageCommand10m_oldIndex(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  return self->m_oldIndex;
}

//  writes the data member int
//      qdesigner_internal::ChangeCurrentPageCommand::m_oldIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24ChangeCurrentPageCommand10m_oldIndex(
    qdesigner_internal::ChangeCurrentPageCommand *self,
    int value) {
  self->m_oldIndex = value;
}

//  reads the data member int
//      qdesigner_internal::ChangeCurrentPageCommand::m_newIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal24ChangeCurrentPageCommand10m_newIndex(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  return self->m_newIndex;
}

//  writes the data member int
//      qdesigner_internal::ChangeCurrentPageCommand::m_newIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24ChangeCurrentPageCommand10m_newIndex(
    qdesigner_internal::ChangeCurrentPageCommand *self,
    int value) {
  self->m_newIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ChangeCurrentPageCommand::m_containerWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal24ChangeCurrentPageCommand17m_containerWidget(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  return (self->m_containerWidget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ChangeCurrentPageCommand::m_containerWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24ChangeCurrentPageCommand17m_containerWidget(
    qdesigner_internal::ChangeCurrentPageCommand *self,
    QWidget *value) {
  self->m_containerWidget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ChangeCurrentPageCommand::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal24ChangeCurrentPageCommand8m_widget(
    qdesigner_internal::ChangeCurrentPageCommand *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ChangeCurrentPageCommand::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24ChangeCurrentPageCommand8m_widget(
    qdesigner_internal::ChangeCurrentPageCommand *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ChangeCurrentPageCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ChangeCurrentPageCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ChangeCurrentPageCommand>());
}
