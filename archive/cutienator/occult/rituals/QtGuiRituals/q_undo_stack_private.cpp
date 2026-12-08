//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qundostack_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(undocommand)
#if QT_CONFIG(undostack)
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(undocommand)
#include <QtGui/qundostack.h>
#endif
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qundostack_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtGui/qundostack.h>
#if QT_CONFIG(undogroup)
#include <QtGui/qundogroup.h>
#endif
#include <QtGui/private/qundostack_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/util/qundostack.cpp, line 416, as _ZN17QUndoStackPrivate8setIndexEib
#if QT_CONFIG(undostack)
inline void QUndoStackPrivate::setIndex(int idx, bool clean)
{
    Q_Q(QUndoStack);

    bool was_clean = index == clean_index;

    const bool indexChanged = idx != index;
    if (indexChanged) {
        index = idx;
        emit q->indexChanged(index);
    }

    if (ActionState newUndoState{q->canUndo(), q->undoText()};
        indexChanged || newUndoState != undoActionState) {
        undoActionState = std::move(newUndoState);
        emit q->canUndoChanged(undoActionState.enabled);
        emit q->undoTextChanged(undoActionState.text);
    }

    if (ActionState newRedoState{q->canRedo(), q->redoText()};
        indexChanged || newRedoState != redoActionState) {
        redoActionState = std::move(newRedoState);
        emit q->canRedoChanged(redoActionState.enabled);
        emit q->redoTextChanged(redoActionState.text);
    }

    if (clean)
        clean_index = index;

    bool is_clean = index == clean_index;
    if (is_clean != was_clean)
        emit q->cleanChanged(is_clean);
}
#endif  // QT_CONFIG(undostack)

//  from src/gui/util/qundostack.cpp, line 457, as _ZN17QUndoStackPrivate14checkUndoLimitEv
#if QT_CONFIG(undostack)
inline bool QUndoStackPrivate::checkUndoLimit()
{
    if (undo_limit <= 0 || !macro_stack.isEmpty() || undo_limit >= command_list.size())
        return false;

    int del_count = command_list.size() - undo_limit;

    for (int i = 0; i < del_count; ++i)
        delete command_list.takeFirst();

    index -= del_count;
    if (clean_index != -1) {
        if (clean_index < del_count)
            clean_index = -1; // we've deleted the clean command
        else
            clean_index -= del_count;
    }

    return true;
}
#endif  // QT_CONFIG(undostack)

//  from src/gui/util/qundostack.cpp, line 1020, as _ZN17QUndoStackPrivate15setPrefixedTextEP7QActionRK7QStringS4_S4_
#if QT_CONFIG(undostack)
#if !defined(QT_NO_ACTION)
inline void QUndoStackPrivate::setPrefixedText(QAction *action, const QString &prefix, const QString &defaultText, const QString &text)
{
    if (defaultText.isEmpty()) {
        QString s = prefix;
        if (!prefix.isEmpty() && !text.isEmpty())
            s.append(u' ');
        s.append(text);
        action->setText(s);
    } else {
        if (text.isEmpty())
            action->setText(defaultText);
        else
            action->setText(prefix.arg(text));
    }
}
#endif  // !defined(QT_NO_ACTION)
#endif  // QT_CONFIG(undostack)
//  -----------------------------------------------------------------------

//  A QUndoStackPrivate that Python can take functions over in. Every QUndoStackPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQUndoStackPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQUndoStackPrivate : public QUndoStackPrivate {
public:
  using QUndoStackPrivate::QUndoStackPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQUndoStackPrivateCall0 cuteCall = reinterpret_cast<CuteQUndoStackPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QUndoStack *QUndoStackPrivate::q_func()
extern "C" Q_DECL_EXPORT
QUndoStack *ritual_ZN17QUndoStackPrivate6q_funcEv(QUndoStackPrivate *self) {
  return self->q_func();
}

//  const QUndoStack *QUndoStackPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QUndoStack *ritual_ZNK17QUndoStackPrivate6q_funcEv(
    const QUndoStackPrivate *self) {
  return self->q_func();
}

//  QUndoStackPrivate::QUndoStackPrivate()
extern "C" Q_DECL_EXPORT
QUndoStackPrivate *ritual_ZN17QUndoStackPrivateC1Ev() {
  return new CuteQUndoStackPrivate();
}

#if QT_CONFIG(undostack)
//  void QUndoStackPrivate::setIndex(int idx, bool clean)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QUndoStackPrivate8setIndexEib(
    QUndoStackPrivate *self,
    int idx,
    bool clean) {
  self->setIndex(idx, clean);
}
#endif  // QT_CONFIG(undostack)

#if QT_CONFIG(undostack)
//  bool QUndoStackPrivate::checkUndoLimit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QUndoStackPrivate14checkUndoLimitEv(
    QUndoStackPrivate *self) {
  return self->checkUndoLimit();
}
#endif  // QT_CONFIG(undostack)

#if !defined(QT_NO_ACTION)
#if QT_CONFIG(undostack)
//  void QUndoStackPrivate::setPrefixedText(QAction *action, const QString
//      &prefix, const QString &defaultText, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QUndoStackPrivate15setPrefixedTextEP7QActionRK7QStringS4_S4_(
    QAction *action,
    const QString *prefix,
    const QString *defaultText,
    const QString *text) {
  QUndoStackPrivate::setPrefixedText(action, *prefix, *defaultText, *text);
}
#endif  // QT_CONFIG(undostack)
#endif  // !defined(QT_NO_ACTION)

#endif  // QT_CONFIG(undostack)
#endif  // QT_CONFIG(undocommand)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(undocommand)
#if QT_CONFIG(undostack)
#include <QtCore/qlist.h>

//  reads the data member QList<QUndoCommand *>
//      QUndoStackPrivate::command_list
extern "C" Q_DECL_EXPORT
QList<QUndoCommand *> *ritual_get_17QUndoStackPrivate12command_list(
    QUndoStackPrivate *self) {
  return &self->command_list;
}

//  writes the data member QList<QUndoCommand *>
//      QUndoStackPrivate::command_list
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate12command_list(
    QUndoStackPrivate *self,
    const QList<QUndoCommand *> *value) {
  self->command_list = *value;
}

//  reads the data member QList<QUndoCommand *>
//      QUndoStackPrivate::macro_stack
extern "C" Q_DECL_EXPORT
QList<QUndoCommand *> *ritual_get_17QUndoStackPrivate11macro_stack(
    QUndoStackPrivate *self) {
  return &self->macro_stack;
}

//  writes the data member QList<QUndoCommand *>
//      QUndoStackPrivate::macro_stack
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate11macro_stack(
    QUndoStackPrivate *self,
    const QList<QUndoCommand *> *value) {
  self->macro_stack = *value;
}

//  reads the data member int QUndoStackPrivate::index
extern "C" Q_DECL_EXPORT
int ritual_get_17QUndoStackPrivate5index(QUndoStackPrivate *self) {
  return self->index;
}

//  writes the data member int QUndoStackPrivate::index
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate5index(
    QUndoStackPrivate *self,
    int value) {
  self->index = value;
}

//  reads the data member int QUndoStackPrivate::clean_index
extern "C" Q_DECL_EXPORT
int ritual_get_17QUndoStackPrivate11clean_index(QUndoStackPrivate *self) {
  return self->clean_index;
}

//  writes the data member int QUndoStackPrivate::clean_index
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate11clean_index(
    QUndoStackPrivate *self,
    int value) {
  self->clean_index = value;
}

//  reads the data member QUndoGroup * QUndoStackPrivate::group
extern "C" Q_DECL_EXPORT
QUndoGroup *ritual_get_17QUndoStackPrivate5group(QUndoStackPrivate *self) {
  return self->group;
}

//  writes the data member QUndoGroup * QUndoStackPrivate::group
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate5group(
    QUndoStackPrivate *self,
    QUndoGroup *value) {
  self->group = value;
}

//  reads the data member int QUndoStackPrivate::undo_limit
extern "C" Q_DECL_EXPORT
int ritual_get_17QUndoStackPrivate10undo_limit(QUndoStackPrivate *self) {
  return self->undo_limit;
}

//  writes the data member int QUndoStackPrivate::undo_limit
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate10undo_limit(
    QUndoStackPrivate *self,
    int value) {
  self->undo_limit = value;
}

//  reads the data member ActionState QUndoStackPrivate::undoActionState
extern "C" Q_DECL_EXPORT
QUndoStackPrivate::ActionState *ritual_get_17QUndoStackPrivate15undoActionState(
    QUndoStackPrivate *self) {
  return &self->undoActionState;
}

//  writes the data member ActionState QUndoStackPrivate::undoActionState
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate15undoActionState(
    QUndoStackPrivate *self,
    const QUndoStackPrivate::ActionState *value) {
  self->undoActionState = *value;
}

//  reads the data member ActionState QUndoStackPrivate::redoActionState
extern "C" Q_DECL_EXPORT
QUndoStackPrivate::ActionState *ritual_get_17QUndoStackPrivate15redoActionState(
    QUndoStackPrivate *self) {
  return &self->redoActionState;
}

//  writes the data member ActionState QUndoStackPrivate::redoActionState
extern "C" Q_DECL_EXPORT
void ritual_set_17QUndoStackPrivate15redoActionState(
    QUndoStackPrivate *self,
    const QUndoStackPrivate::ActionState *value) {
  self->redoActionState = *value;
}

#endif  // QT_CONFIG(undostack)
#endif  // QT_CONFIG(undocommand)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(undocommand)
#if QT_CONFIG(undostack)

//  a Python function taken by a CuteQUndoStackPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QUndoStackPrivate(
    QUndoStackPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQUndoStackPrivate *>(self)->take(key, call);
}

//  the QMetaType of QUndoStackPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUndoStackPrivate() {
  return new QMetaType(QMetaType::fromType<QUndoStackPrivate>());
}

#endif  // QT_CONFIG(undostack)
#endif  // QT_CONFIG(undocommand)
