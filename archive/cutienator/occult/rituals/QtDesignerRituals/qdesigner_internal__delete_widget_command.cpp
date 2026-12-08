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

//  A qdesigner_internal::DeleteWidgetCommand that Python can take functions over in. Every qdesigner_internal::DeleteWidgetCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_DeleteWidgetCommandCall0)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_DeleteWidgetCommandCall1)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_DeleteWidgetCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_DeleteWidgetCommandCall3)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_DeleteWidgetCommand : public qdesigner_internal::DeleteWidgetCommand {
public:
  using qdesigner_internal::DeleteWidgetCommand::DeleteWidgetCommand;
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
  //  void qdesigner_internal::DeleteWidgetCommand::redo()
  void redo() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_DeleteWidgetCommandCall0 call = reinterpret_cast<Cuteqdesigner_internal_DeleteWidgetCommandCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::DeleteWidgetCommand::redo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::DeleteWidgetCommand::undo()
  void undo() override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_DeleteWidgetCommandCall1 call = reinterpret_cast<Cuteqdesigner_internal_DeleteWidgetCommandCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::DeleteWidgetCommand::undo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  int QUndoCommand::id() const
  int id() const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_DeleteWidgetCommandCall2 call = reinterpret_cast<Cuteqdesigner_internal_DeleteWidgetCommandCall2>(taken[2]);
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
      Cuteqdesigner_internal_DeleteWidgetCommandCall3 call = reinterpret_cast<Cuteqdesigner_internal_DeleteWidgetCommandCall3>(taken[3]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::DeleteWidgetCommand::DeleteWidgetCommand(QDesignerFor
//      mWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::DeleteWidgetCommand *ritual_ZN18qdesigner_internal19DeleteWidgetCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_DeleteWidgetCommand(formWindow);
}

//  qdesigner_internal::DeleteWidgetCommand::~DeleteWidgetCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19DeleteWidgetCommandD1Ev(
    qdesigner_internal::DeleteWidgetCommand *self) {
  delete self;
}

//  void qdesigner_internal::DeleteWidgetCommand::init(QWidget *widget,
//      unsigned int flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19DeleteWidgetCommand4initEP7QWidgetj(
    qdesigner_internal::DeleteWidgetCommand *self,
    QWidget *widget,
    unsigned int flags) {
  self->init(widget, flags);
}

//  void qdesigner_internal::DeleteWidgetCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19DeleteWidgetCommand4redoEv(
    qdesigner_internal::DeleteWidgetCommand *self) {
  self->redo();
}

//  void qdesigner_internal::DeleteWidgetCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19DeleteWidgetCommand4undoEv(
    qdesigner_internal::DeleteWidgetCommand *self) {
  self->undo();
}

//  a Python function taken by a Cuteqdesigner_internal_DeleteWidgetCommand,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_DeleteWidgetCommand(
    qdesigner_internal::DeleteWidgetCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_DeleteWidgetCommand *>(self)->take(key, call);
}

//  void qdesigner_internal::DeleteWidgetCommand::redo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal19DeleteWidgetCommand4redoEv(
    qdesigner_internal::DeleteWidgetCommand *self) {
  self->qdesigner_internal::DeleteWidgetCommand::redo();
}

//  void qdesigner_internal::DeleteWidgetCommand::undo()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal19DeleteWidgetCommand4undoEv(
    qdesigner_internal::DeleteWidgetCommand *self) {
  self->qdesigner_internal::DeleteWidgetCommand::undo();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  reads the data member QRect
//      qdesigner_internal::DeleteWidgetCommand::m_geometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal19DeleteWidgetCommand10m_geometry(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return &self->m_geometry;
}

//  writes the data member QRect
//      qdesigner_internal::DeleteWidgetCommand::m_geometry
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand10m_geometry(
    qdesigner_internal::DeleteWidgetCommand *self,
    const QRect *value) {
  self->m_geometry = *value;
}

//  reads the data member LayoutInfo::Type
//      qdesigner_internal::DeleteWidgetCommand::m_layoutType
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutInfo::Type ritual_get_18qdesigner_internal19DeleteWidgetCommand12m_layoutType(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_layoutType;
}

//  writes the data member LayoutInfo::Type
//      qdesigner_internal::DeleteWidgetCommand::m_layoutType
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand12m_layoutType(
    qdesigner_internal::DeleteWidgetCommand *self,
    qdesigner_internal::LayoutInfo::Type value) {
  self->m_layoutType = value;
}

//  reads the data member LayoutHelper *
//      qdesigner_internal::DeleteWidgetCommand::m_layoutHelper
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutHelper *ritual_get_18qdesigner_internal19DeleteWidgetCommand14m_layoutHelper(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_layoutHelper;
}

//  writes the data member LayoutHelper *
//      qdesigner_internal::DeleteWidgetCommand::m_layoutHelper
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand14m_layoutHelper(
    qdesigner_internal::DeleteWidgetCommand *self,
    qdesigner_internal::LayoutHelper *value) {
  self->m_layoutHelper = value;
}

//  reads the data member unsigned int
//      qdesigner_internal::DeleteWidgetCommand::m_flags
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_18qdesigner_internal19DeleteWidgetCommand7m_flags(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_flags;
}

//  writes the data member unsigned int
//      qdesigner_internal::DeleteWidgetCommand::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand7m_flags(
    qdesigner_internal::DeleteWidgetCommand *self,
    unsigned int value) {
  self->m_flags = value;
}

//  reads the data member QRect
//      qdesigner_internal::DeleteWidgetCommand::m_layoutPosition
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal19DeleteWidgetCommand16m_layoutPosition(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return &self->m_layoutPosition;
}

//  writes the data member QRect
//      qdesigner_internal::DeleteWidgetCommand::m_layoutPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand16m_layoutPosition(
    qdesigner_internal::DeleteWidgetCommand *self,
    const QRect *value) {
  self->m_layoutPosition = *value;
}

//  reads the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_splitterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal19DeleteWidgetCommand15m_splitterIndex(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_splitterIndex;
}

//  writes the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_splitterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand15m_splitterIndex(
    qdesigner_internal::DeleteWidgetCommand *self,
    int value) {
  self->m_splitterIndex = value;
}

//  reads the data member bool
//      qdesigner_internal::DeleteWidgetCommand::m_layoutSimplified
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal19DeleteWidgetCommand18m_layoutSimplified(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_layoutSimplified;
}

//  writes the data member bool
//      qdesigner_internal::DeleteWidgetCommand::m_layoutSimplified
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand18m_layoutSimplified(
    qdesigner_internal::DeleteWidgetCommand *self,
    bool value) {
  self->m_layoutSimplified = value;
}

//  reads the data member QDesignerMetaDataBaseItemInterface *
//      qdesigner_internal::DeleteWidgetCommand::m_formItem
extern "C" Q_DECL_EXPORT
QDesignerMetaDataBaseItemInterface *ritual_get_18qdesigner_internal19DeleteWidgetCommand10m_formItem(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_formItem;
}

//  writes the data member QDesignerMetaDataBaseItemInterface *
//      qdesigner_internal::DeleteWidgetCommand::m_formItem
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand10m_formItem(
    qdesigner_internal::DeleteWidgetCommand *self,
    QDesignerMetaDataBaseItemInterface *value) {
  self->m_formItem = value;
}

//  reads the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_tabOrderIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal19DeleteWidgetCommand15m_tabOrderIndex(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_tabOrderIndex;
}

//  writes the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_tabOrderIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand15m_tabOrderIndex(
    qdesigner_internal::DeleteWidgetCommand *self,
    int value) {
  self->m_tabOrderIndex = value;
}

//  reads the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_widgetOrderIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal19DeleteWidgetCommand18m_widgetOrderIndex(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_widgetOrderIndex;
}

//  writes the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_widgetOrderIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand18m_widgetOrderIndex(
    qdesigner_internal::DeleteWidgetCommand *self,
    int value) {
  self->m_widgetOrderIndex = value;
}

//  reads the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_zOrderIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal19DeleteWidgetCommand13m_zOrderIndex(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return self->m_zOrderIndex;
}

//  writes the data member int
//      qdesigner_internal::DeleteWidgetCommand::m_zOrderIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand13m_zOrderIndex(
    qdesigner_internal::DeleteWidgetCommand *self,
    int value) {
  self->m_zOrderIndex = value;
}

//  reads the data member ManageWidgetCommandHelper
//      qdesigner_internal::DeleteWidgetCommand::m_manageHelper
extern "C" Q_DECL_EXPORT
qdesigner_internal::ManageWidgetCommandHelper *ritual_get_18qdesigner_internal19DeleteWidgetCommand14m_manageHelper(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return &self->m_manageHelper;
}

//  writes the data member ManageWidgetCommandHelper
//      qdesigner_internal::DeleteWidgetCommand::m_manageHelper
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand14m_manageHelper(
    qdesigner_internal::DeleteWidgetCommand *self,
    const qdesigner_internal::ManageWidgetCommandHelper *value) {
  self->m_manageHelper = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::DeleteWidgetCommand::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal19DeleteWidgetCommand8m_widget(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::DeleteWidgetCommand::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand8m_widget(
    qdesigner_internal::DeleteWidgetCommand *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::DeleteWidgetCommand::m_parentWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal19DeleteWidgetCommand14m_parentWidget(
    qdesigner_internal::DeleteWidgetCommand *self) {
  return (self->m_parentWidget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::DeleteWidgetCommand::m_parentWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19DeleteWidgetCommand14m_parentWidget(
    qdesigner_internal::DeleteWidgetCommand *self,
    QWidget *value) {
  self->m_parentWidget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::DeleteWidgetCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_DeleteWidgetCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::DeleteWidgetCommand>());
}
