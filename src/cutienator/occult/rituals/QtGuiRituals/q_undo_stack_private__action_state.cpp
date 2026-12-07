//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qundostack_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(undocommand)
#if QT_CONFIG(undostack)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qundostack_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(const ActionState &lhs, const ActionState &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN17QUndoStackPrivate11ActionStateES2_(
    const QUndoStackPrivate::ActionState *lhs,
    const QUndoStackPrivate::ActionState *rhs) {
  return operator==(*lhs, *rhs);
}

#if !(defined(__cpp_impl_three_way_comparison))
//  bool operator!=(const ActionState &lhs, const ActionState &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN17QUndoStackPrivate11ActionStateES2_(
    const QUndoStackPrivate::ActionState *lhs,
    const QUndoStackPrivate::ActionState *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !(defined(__cpp_impl_three_way_comparison))

//  QUndoStackPrivate::ActionState::~ActionState()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QUndoStackPrivate11ActionStateD1Ev(
    QUndoStackPrivate::ActionState *self) {
  delete self;
}

#endif  // QT_CONFIG(undostack)
#endif  // QT_CONFIG(undocommand)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(undocommand)
#if QT_CONFIG(undostack)
#include <QtCore/qstring.h>

//  QUndoStackPrivate::ActionState::ActionState()
extern "C" Q_DECL_EXPORT
QUndoStackPrivate::ActionState *ritual_ZN17QUndoStackPrivate11ActionStateC1Ev() {
  return new QUndoStackPrivate::ActionState();
}

//  QUndoStackPrivate::ActionState::ActionState(const
//      QUndoStackPrivate::ActionState &other)
extern "C" Q_DECL_EXPORT
QUndoStackPrivate::ActionState *ritual_ZN17QUndoStackPrivate11ActionStateC1ERKS0_(
    const QUndoStackPrivate::ActionState *other) {
  return new QUndoStackPrivate::ActionState(*other);
}

//  reads the data member bool QUndoStackPrivate::ActionState::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_17QUndoStackPrivate11ActionState7enabled(
    QUndoStackPrivate::ActionState *self) {
  return self->enabled;
}

//  writes the data member bool QUndoStackPrivate::ActionState::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate11ActionState7enabled(
    QUndoStackPrivate::ActionState *self,
    bool value) {
  self->enabled = value;
}

//  reads the data member QString QUndoStackPrivate::ActionState::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QUndoStackPrivate11ActionState4text(
    QUndoStackPrivate::ActionState *self) {
  return new QString(self->text);
}

//  writes the data member QString QUndoStackPrivate::ActionState::text
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate11ActionState4text(
    QUndoStackPrivate::ActionState *self,
    const QString *value) {
  self->text = *value;
}

#endif  // QT_CONFIG(undostack)
#endif  // QT_CONFIG(undocommand)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(undocommand)
#if QT_CONFIG(undostack)

//  the QMetaType of QUndoStackPrivate::ActionState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUndoStackPrivate_ActionState() {
  return new QMetaType(QMetaType::fromType<QUndoStackPrivate::ActionState>());
}

#endif  // QT_CONFIG(undostack)
#endif  // QT_CONFIG(undocommand)
