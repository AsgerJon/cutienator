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

//  Only a class built on qdesigner_internal::LowerWidgetCommand may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct Ownqdesigner_internal_LowerWidgetCommand : qdesigner_internal::LowerWidgetCommand {
  using qdesigner_internal::LowerWidgetCommand::reorderWidget;
  using qdesigner_internal::LowerWidgetCommand::reorder;
};

//  A qdesigner_internal::LowerWidgetCommand that Python can take functions over in. Every qdesigner_internal::LowerWidgetCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QWidget *> * (*Cuteqdesigner_internal_LowerWidgetCommandCall0)(const void *, const QList<QWidget *> *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_LowerWidgetCommandCall1)(const void *, QWidget *, int *);
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_LowerWidgetCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_LowerWidgetCommandCall3)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_LowerWidgetCommandCall4)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_LowerWidgetCommandCall5)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_LowerWidgetCommand : public qdesigner_internal::LowerWidgetCommand {
public:
  using qdesigner_internal::LowerWidgetCommand::LowerWidgetCommand;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK18qdesigner_internal19ChangeZOrderCommand13reorderWidgetERK5QListIP7QWidgetES3_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18qdesigner_internal19ChangeZOrderCommand7reorderEP7QWidget")) {
      taken[1] = call;
      return true;
    }
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand4redoEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand4undoEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZNK12QUndoCommand2idEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand9mergeWithEPKS_")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
    return false;
  }

  //  QWidgetList
  //      qdesigner_internal::LowerWidgetCommand::reorderWidget(const
  //      QWidgetList &list, QWidget *widget) const
  QWidgetList reorderWidget(
      const QWidgetList &list,
      QWidget *widget) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_LowerWidgetCommandCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_LowerWidgetCommandCall0>(taken[0]);
      const QList<QWidget *> * cuteGiven = cuteCall(this, &list, widget, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::LowerWidgetCommand::reorderWidget(list, widget);
  }

  //  void qdesigner_internal::LowerWidgetCommand::reorder(QWidget *widget)
  //      const
  void reorder(QWidget *widget) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_LowerWidgetCommandCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_LowerWidgetCommandCall1>(taken[1]);
      cuteCall(this, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::LowerWidgetCommand::reorder(widget);
  }

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::ChangeZOrderCommand::redo()
  void redo() override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_LowerWidgetCommandCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_LowerWidgetCommandCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ChangeZOrderCommand::redo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::ChangeZOrderCommand::undo()
  void undo() override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_LowerWidgetCommandCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_LowerWidgetCommandCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ChangeZOrderCommand::undo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  int QUndoCommand::id() const
  int id() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_LowerWidgetCommandCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_LowerWidgetCommandCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QUndoCommand::id();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  bool QUndoCommand::mergeWith(const QUndoCommand *other)
  bool mergeWith(const QUndoCommand *other) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_LowerWidgetCommandCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_LowerWidgetCommandCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, other, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::LowerWidgetCommand::LowerWidgetCommand(QDesignerFormW
//      indowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::LowerWidgetCommand *ritual_ZN18qdesigner_internal18LowerWidgetCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_LowerWidgetCommand(formWindow);
}

//  void qdesigner_internal::LowerWidgetCommand::init(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18LowerWidgetCommand4initEP7QWidget(
    qdesigner_internal::LowerWidgetCommand *self,
    QWidget *widget) {
  self->init(widget);
}

//  QWidgetList qdesigner_internal::LowerWidgetCommand::reorderWidget(const
//      QWidgetList &list, QWidget *widget) const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal18LowerWidgetCommand13reorderWidgetERK5QListIP7QWidgetES3_(
    const qdesigner_internal::LowerWidgetCommand *self,
    const QList<QWidget *> *list,
    QWidget *widget) {
  return new QList<QWidget *>(self->reorderWidget(*list, widget));
}

//  void qdesigner_internal::LowerWidgetCommand::reorder(QWidget *widget)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal18LowerWidgetCommand7reorderEP7QWidget(
    const qdesigner_internal::LowerWidgetCommand *self,
    QWidget *widget) {
  self->reorder(widget);
}

//  a Python function taken by a Cuteqdesigner_internal_LowerWidgetCommand,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_LowerWidgetCommand(
    qdesigner_internal::LowerWidgetCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_LowerWidgetCommand *>(self)->take(key, call);
}

//  void qdesigner_internal::LowerWidgetCommand::reorder(QWidget *widget)
//      const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18qdesigner_internal18LowerWidgetCommand7reorderEP7QWidget(
    const qdesigner_internal::LowerWidgetCommand *self,
    QWidget *widget) {
  static_cast<const Ownqdesigner_internal_LowerWidgetCommand *>(self)->Ownqdesigner_internal_LowerWidgetCommand::reorder(
      widget);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QWidgetList qdesigner_internal::LowerWidgetCommand::reorderWidget(const
//      QWidgetList &list, QWidget *widget) const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_own_ZNK18qdesigner_internal18LowerWidgetCommand13reorderWidgetERK5QListIP7QWidgetES3_(
    const qdesigner_internal::LowerWidgetCommand *self,
    const QList<QWidget *> *list,
    QWidget *widget) {
  return new QList<QWidget *>(
      static_cast<const Ownqdesigner_internal_LowerWidgetCommand *>(self)->Ownqdesigner_internal_LowerWidgetCommand::reorderWidget(
          *list,
          widget));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::LowerWidgetCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_LowerWidgetCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::LowerWidgetCommand>());
}
