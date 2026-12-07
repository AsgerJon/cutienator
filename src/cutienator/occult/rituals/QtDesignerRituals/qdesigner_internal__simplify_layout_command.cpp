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

//  A qdesigner_internal::SimplifyLayoutCommand that Python can take functions over in. Every qdesigner_internal::SimplifyLayoutCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_SimplifyLayoutCommandCall0)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_SimplifyLayoutCommandCall1)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_SimplifyLayoutCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_SimplifyLayoutCommandCall3)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_SimplifyLayoutCommand : public qdesigner_internal::SimplifyLayoutCommand {
public:
  using qdesigner_internal::SimplifyLayoutCommand::SimplifyLayoutCommand;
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
  //  void qdesigner_internal::SimplifyLayoutCommand::redo()
  void redo() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_SimplifyLayoutCommandCall0 call = reinterpret_cast<Cuteqdesigner_internal_SimplifyLayoutCommandCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::SimplifyLayoutCommand::redo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::SimplifyLayoutCommand::undo()
  void undo() override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_SimplifyLayoutCommandCall1 call = reinterpret_cast<Cuteqdesigner_internal_SimplifyLayoutCommandCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::SimplifyLayoutCommand::undo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  int QUndoCommand::id() const
  int id() const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_SimplifyLayoutCommandCall2 call = reinterpret_cast<Cuteqdesigner_internal_SimplifyLayoutCommandCall2>(taken[2]);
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
      Cuteqdesigner_internal_SimplifyLayoutCommandCall3 call = reinterpret_cast<Cuteqdesigner_internal_SimplifyLayoutCommandCall3>(taken[3]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::SimplifyLayoutCommand::SimplifyLayoutCommand(QDesigne
//      rFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::SimplifyLayoutCommand *ritual_ZN18qdesigner_internal21SimplifyLayoutCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_SimplifyLayoutCommand(formWindow);
}

//  qdesigner_internal::SimplifyLayoutCommand::~SimplifyLayoutCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal21SimplifyLayoutCommandD1Ev(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  delete self;
}

//  bool qdesigner_internal::SimplifyLayoutCommand::init(QWidget *layoutBase)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal21SimplifyLayoutCommand4initEP7QWidget(
    qdesigner_internal::SimplifyLayoutCommand *self,
    QWidget *layoutBase) {
  return self->init(layoutBase);
}

//  bool qdesigner_internal::SimplifyLayoutCommand::canSimplify(QDesignerForm
//      EditorInterface *core, const QWidget *w, int *layoutType)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal21SimplifyLayoutCommand11canSimplifyEP28QDesignerFormEditorInterfacePK7QWidgetPi(
    QDesignerFormEditorInterface *core,
    const QWidget *w,
    int *layoutType) {
  return qdesigner_internal::SimplifyLayoutCommand::canSimplify(
      core,
      w,
      layoutType);
}

//  void qdesigner_internal::SimplifyLayoutCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal21SimplifyLayoutCommand4redoEv(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  self->redo();
}

//  void qdesigner_internal::SimplifyLayoutCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal21SimplifyLayoutCommand4undoEv(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  self->undo();
}

//  a Python function taken by a
//      Cuteqdesigner_internal_SimplifyLayoutCommand, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_SimplifyLayoutCommand(
    qdesigner_internal::SimplifyLayoutCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_SimplifyLayoutCommand *>(self)->take(key, call);
}

//  void qdesigner_internal::SimplifyLayoutCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal21SimplifyLayoutCommand4redoEv(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  self->qdesigner_internal::SimplifyLayoutCommand::redo();
}

//  void qdesigner_internal::SimplifyLayoutCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal21SimplifyLayoutCommand4undoEv(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  self->qdesigner_internal::SimplifyLayoutCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  reads the data member const QRect
//      qdesigner_internal::SimplifyLayoutCommand::m_area
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal21SimplifyLayoutCommand6m_area(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  return new QRect(self->m_area);
}

//  reads the data member QWidget *
//      qdesigner_internal::SimplifyLayoutCommand::m_layoutBase
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal21SimplifyLayoutCommand12m_layoutBase(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  return self->m_layoutBase;
}

//  writes the data member QWidget *
//      qdesigner_internal::SimplifyLayoutCommand::m_layoutBase
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21SimplifyLayoutCommand12m_layoutBase(
    qdesigner_internal::SimplifyLayoutCommand *self,
    QWidget *value) {
  self->m_layoutBase = value;
}

//  reads the data member LayoutHelper *
//      qdesigner_internal::SimplifyLayoutCommand::m_layoutHelper
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutHelper *ritual_get_18qdesigner_internal21SimplifyLayoutCommand14m_layoutHelper(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  return self->m_layoutHelper;
}

//  writes the data member LayoutHelper *
//      qdesigner_internal::SimplifyLayoutCommand::m_layoutHelper
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21SimplifyLayoutCommand14m_layoutHelper(
    qdesigner_internal::SimplifyLayoutCommand *self,
    qdesigner_internal::LayoutHelper *value) {
  self->m_layoutHelper = value;
}

//  reads the data member bool
//      qdesigner_internal::SimplifyLayoutCommand::m_layoutSimplified
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal21SimplifyLayoutCommand18m_layoutSimplified(
    qdesigner_internal::SimplifyLayoutCommand *self) {
  return self->m_layoutSimplified;
}

//  writes the data member bool
//      qdesigner_internal::SimplifyLayoutCommand::m_layoutSimplified
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal21SimplifyLayoutCommand18m_layoutSimplified(
    qdesigner_internal::SimplifyLayoutCommand *self,
    bool value) {
  self->m_layoutSimplified = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::SimplifyLayoutCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_SimplifyLayoutCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::SimplifyLayoutCommand>());
}
