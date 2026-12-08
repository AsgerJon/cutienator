//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qwidget.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A qdesigner_internal::LayoutCommand that Python can take functions over in. Every qdesigner_internal::LayoutCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_LayoutCommandCall0)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_LayoutCommandCall1)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_LayoutCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_LayoutCommandCall3)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_LayoutCommand : public qdesigner_internal::LayoutCommand {
public:
  using qdesigner_internal::LayoutCommand::LayoutCommand;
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
  //  void qdesigner_internal::LayoutCommand::redo()
  void redo() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCommandCall0 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCommandCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::LayoutCommand::redo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::LayoutCommand::undo()
  void undo() override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCommandCall1 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCommandCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::LayoutCommand::undo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  int QUndoCommand::id() const
  int id() const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCommandCall2 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCommandCall2>(taken[2]);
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
      Cuteqdesigner_internal_LayoutCommandCall3 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCommandCall3>(taken[3]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::LayoutCommand::LayoutCommand(QDesignerFormWindowInter
//      face *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutCommand *ritual_ZN18qdesigner_internal13LayoutCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_LayoutCommand(formWindow);
}

//  qdesigner_internal::LayoutCommand::~LayoutCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13LayoutCommandD1Ev(
    qdesigner_internal::LayoutCommand *self) {
  delete self;
}

//  QWidgetList qdesigner_internal::LayoutCommand::widgets() const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal13LayoutCommand7widgetsEv(
    const qdesigner_internal::LayoutCommand *self) {
  return new QList<QWidget *>(self->widgets());
}

//  void qdesigner_internal::LayoutCommand::init(QWidget *parentWidget, const
//      QWidgetList &widgets, LayoutInfo::Type layoutType, QWidget
//      *layoutBase, bool reparentLayoutWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13LayoutCommand4initEP7QWidgetRK5QListIS2_ENS_10LayoutInfo4TypeES2_b(
    qdesigner_internal::LayoutCommand *self,
    QWidget *parentWidget,
    const QList<QWidget *> *widgets,
    qdesigner_internal::LayoutInfo::Type layoutType,
    QWidget *layoutBase,
    bool reparentLayoutWidget) {
  self->init(
      parentWidget,
      *widgets,
      layoutType,
      layoutBase,
      reparentLayoutWidget);
}

//  void qdesigner_internal::LayoutCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13LayoutCommand4redoEv(
    qdesigner_internal::LayoutCommand *self) {
  self->redo();
}

//  void qdesigner_internal::LayoutCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13LayoutCommand4undoEv(
    qdesigner_internal::LayoutCommand *self) {
  self->undo();
}

//  a Python function taken by a Cuteqdesigner_internal_LayoutCommand, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_LayoutCommand(
    qdesigner_internal::LayoutCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_LayoutCommand *>(self)->take(key, call);
}

//  void qdesigner_internal::LayoutCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal13LayoutCommand4redoEv(
    qdesigner_internal::LayoutCommand *self) {
  self->qdesigner_internal::LayoutCommand::redo();
}

//  void qdesigner_internal::LayoutCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal13LayoutCommand4undoEv(
    qdesigner_internal::LayoutCommand *self) {
  self->qdesigner_internal::LayoutCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWidgetList
//      qdesigner_internal::LayoutCommand::m_widgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal13LayoutCommand9m_widgets(
    qdesigner_internal::LayoutCommand *self) {
  return &self->m_widgets;
}

//  writes the data member QWidgetList
//      qdesigner_internal::LayoutCommand::m_widgets
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13LayoutCommand9m_widgets(
    qdesigner_internal::LayoutCommand *self,
    const QList<QWidget *> *value) {
  self->m_widgets = *value;
}

//  reads the data member bool qdesigner_internal::LayoutCommand::m_setup
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal13LayoutCommand7m_setup(
    qdesigner_internal::LayoutCommand *self) {
  return self->m_setup;
}

//  writes the data member bool qdesigner_internal::LayoutCommand::m_setup
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13LayoutCommand7m_setup(
    qdesigner_internal::LayoutCommand *self,
    bool value) {
  self->m_setup = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtDesigner/private/layout_p.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::LayoutCommand::m_parentWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal13LayoutCommand14m_parentWidget(
    qdesigner_internal::LayoutCommand *self) {
  return (self->m_parentWidget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::LayoutCommand::m_parentWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13LayoutCommand14m_parentWidget(
    qdesigner_internal::LayoutCommand *self,
    QWidget *value) {
  self->m_parentWidget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::LayoutCommand::m_layoutBase
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal13LayoutCommand12m_layoutBase(
    qdesigner_internal::LayoutCommand *self) {
  return (self->m_layoutBase).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::LayoutCommand::m_layoutBase
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13LayoutCommand12m_layoutBase(
    qdesigner_internal::LayoutCommand *self,
    QWidget *value) {
  self->m_layoutBase = QPointer<QWidget>(value);
}

//  reads the data member QPointer<Layout>
//      qdesigner_internal::LayoutCommand::m_layout
extern "C" Q_DECL_EXPORT
qdesigner_internal::Layout *ritual_get_18qdesigner_internal13LayoutCommand8m_layout(
    qdesigner_internal::LayoutCommand *self) {
  return (self->m_layout).data();
}

//  writes the data member QPointer<Layout>
//      qdesigner_internal::LayoutCommand::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13LayoutCommand8m_layout(
    qdesigner_internal::LayoutCommand *self,
    qdesigner_internal::Layout *value) {
  self->m_layout = QPointer<qdesigner_internal::Layout>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::LayoutCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_LayoutCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::LayoutCommand>());
}
