//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p.h>
#include <QtQuick/private/qquickstate_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p_p.h>
#include <QtQuick/private/qquickstate_p.h>
#include <QtQuick/private/qquickstategroup_p.h>
#include <QtQuick/private/qquickstatechangescript_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtCore/qdebug.h>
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

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 287, as _ZNK18QQuickStatePrivate18generateActionListEv
inline QQuickStateOperation::ActionList
QQuickStatePrivate::generateActionList() const
{
    QQuickStateOperation::ActionList applyList;
    if (inState)
        return applyList;

    // Prevent "extends" recursion
    inState = true;

    if (!extends.isEmpty()) {
        QList<QQuickState *> states = group ? group->states() : QList<QQuickState *>();
        for (int ii = 0; ii < states.size(); ++ii)
            if (states.at(ii)->name() == extends) {
                qmlExecuteDeferred(states.at(ii));
                applyList = static_cast<QQuickStatePrivate*>(states.at(ii)->d_func())->generateActionList();
            }
    }

    for (QQuickStateOperation *op : operations)
        applyList << op->actions();

    inState = false;
    return applyList;
}

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 263, as _ZN18QQuickStatePrivate8completeEv
inline void QQuickStatePrivate::complete()
{
    Q_Q(QQuickState);

    for (int ii = 0; ii < reverting.size(); ++ii) {
        for (int jj = 0; jj < revertList.size(); ++jj) {
            const QQuickRevertAction &revert = reverting.at(ii);
            const QQuickSimpleAction &simple = revertList.at(jj);
            if ((revert.event && simple.event() == revert.event) ||
                simple.property() == revert.property) {
                revertList.removeAt(jj);
                break;
            }
        }
    }
    reverting.clear();

    if (group)
        group->stateAboutToComplete();
    emit q->completed();
}
//  -----------------------------------------------------------------------

//  A QQuickStatePrivate that Python can take functions over in. Every QQuickStatePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickStatePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickStatePrivate : public QQuickStatePrivate {
public:
  using QQuickStatePrivate::QQuickStatePrivate;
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
      CuteQQuickStatePrivateCall0 cuteCall = reinterpret_cast<CuteQQuickStatePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickState *QQuickStatePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickState *ritual_ZN18QQuickStatePrivate6q_funcEv(
    QQuickStatePrivate *self) {
  return self->q_func();
}

//  const QQuickState *QQuickStatePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickState *ritual_ZNK18QQuickStatePrivate6q_funcEv(
    const QQuickStatePrivate *self) {
  return self->q_func();
}

//  QQuickStatePrivate::QQuickStatePrivate()
extern "C" Q_DECL_EXPORT
QQuickStatePrivate *ritual_ZN18QQuickStatePrivateC1Ev() {
  return new CuteQQuickStatePrivate();
}

//  void QQuickStatePrivate::operations_append(QQmlListProperty<QQuickStateOp
//      eration> *prop, QQuickStateOperation *op)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickStatePrivate17operations_appendEP16QQmlListPropertyI20QQuickStateOperationEPS1_(
    QQmlListProperty<QQuickStateOperation> *prop,
    QQuickStateOperation *op) {
  QQuickStatePrivate::operations_append(prop, op);
}

//  void QQuickStatePrivate::operations_clear(QQmlListProperty<QQuickStateOpe
//      ration> *prop)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickStatePrivate16operations_clearEP16QQmlListPropertyI20QQuickStateOperationE(
    QQmlListProperty<QQuickStateOperation> *prop) {
  QQuickStatePrivate::operations_clear(prop);
}

//  qsizetype QQuickStatePrivate::operations_count(QQmlListProperty<QQuickSta
//      teOperation> *prop)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN18QQuickStatePrivate16operations_countEP16QQmlListPropertyI20QQuickStateOperationE(
    QQmlListProperty<QQuickStateOperation> *prop) {
  return QQuickStatePrivate::operations_count(prop);
}

//  QQuickStateOperation
//      *QQuickStatePrivate::operations_at(QQmlListProperty<QQuickStateOperat
//      ion> *prop, qsizetype index)
extern "C" Q_DECL_EXPORT
QQuickStateOperation *ritual_ZN18QQuickStatePrivate13operations_atEP16QQmlListPropertyI20QQuickStateOperationEx(
    QQmlListProperty<QQuickStateOperation> *prop,
    qsizetype index) {
  return QQuickStatePrivate::operations_at(prop, index);
}

//  void QQuickStatePrivate::operations_replace(QQmlListProperty<QQuickStateO
//      peration> *prop, qsizetype index, QQuickStateOperation *op)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickStatePrivate18operations_replaceEP16QQmlListPropertyI20QQuickStateOperationExPS1_(
    QQmlListProperty<QQuickStateOperation> *prop,
    qsizetype index,
    QQuickStateOperation *op) {
  QQuickStatePrivate::operations_replace(prop, index, op);
}

//  void QQuickStatePrivate::operations_removeLast(QQmlListProperty<QQuickSta
//      teOperation> *prop)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickStatePrivate21operations_removeLastEP16QQmlListPropertyI20QQuickStateOperationE(
    QQmlListProperty<QQuickStateOperation> *prop) {
  QQuickStatePrivate::operations_removeLast(prop);
}

//  QQuickStateOperation::ActionList QQuickStatePrivate::generateActionList()
//      const
extern "C" Q_DECL_EXPORT
QList<QQuickStateAction> *ritual_ZNK18QQuickStatePrivate18generateActionListEv(
    const QQuickStatePrivate *self) {
  return new QList<QQuickStateAction>(self->generateActionList());
}

//  void QQuickStatePrivate::complete()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickStatePrivate8completeEv(QQuickStatePrivate *self) {
  self->complete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString QQuickStatePrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQuickStatePrivate4name(QQuickStatePrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QQuickStatePrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate4name(
    QQuickStatePrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member bool QQuickStatePrivate::when
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickStatePrivate4when(QQuickStatePrivate *self) {
  return self->when;
}

//  writes the data member bool QQuickStatePrivate::when
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate4when(
    QQuickStatePrivate *self,
    bool value) {
  self->when = value;
}

//  reads the data member bool QQuickStatePrivate::whenKnown
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickStatePrivate9whenKnown(QQuickStatePrivate *self) {
  return self->whenKnown;
}

//  writes the data member bool QQuickStatePrivate::whenKnown
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate9whenKnown(
    QQuickStatePrivate *self,
    bool value) {
  self->whenKnown = value;
}

//  reads the data member bool QQuickStatePrivate::named
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickStatePrivate5named(QQuickStatePrivate *self) {
  return self->named;
}

//  writes the data member bool QQuickStatePrivate::named
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate5named(
    QQuickStatePrivate *self,
    bool value) {
  self->named = value;
}

//  reads the data member QList<OperationGuard>
//      QQuickStatePrivate::operations
extern "C" Q_DECL_EXPORT
QList<QQuickStatePrivate::OperationGuard> *ritual_get_18QQuickStatePrivate10operations(
    QQuickStatePrivate *self) {
  return &self->operations;
}

//  writes the data member QList<OperationGuard>
//      QQuickStatePrivate::operations
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate10operations(
    QQuickStatePrivate *self,
    const QList<QQuickStatePrivate::OperationGuard> *value) {
  self->operations = *value;
}

//  reads the data member SimpleActionList QQuickStatePrivate::revertList
extern "C" Q_DECL_EXPORT
QList<QQuickSimpleAction> *ritual_get_18QQuickStatePrivate10revertList(
    QQuickStatePrivate *self) {
  return &self->revertList;
}

//  writes the data member SimpleActionList QQuickStatePrivate::revertList
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate10revertList(
    QQuickStatePrivate *self,
    const QList<QQuickSimpleAction> *value) {
  self->revertList = *value;
}

//  reads the data member QList<QQuickRevertAction>
//      QQuickStatePrivate::reverting
extern "C" Q_DECL_EXPORT
QList<QQuickRevertAction> *ritual_get_18QQuickStatePrivate9reverting(
    QQuickStatePrivate *self) {
  return &self->reverting;
}

//  writes the data member QList<QQuickRevertAction>
//      QQuickStatePrivate::reverting
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate9reverting(
    QQuickStatePrivate *self,
    const QList<QQuickRevertAction> *value) {
  self->reverting = *value;
}

//  reads the data member QString QQuickStatePrivate::extends
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQuickStatePrivate7extends(QQuickStatePrivate *self) {
  return new QString(self->extends);
}

//  writes the data member QString QQuickStatePrivate::extends
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate7extends(
    QQuickStatePrivate *self,
    const QString *value) {
  self->extends = *value;
}

//  reads the data member bool QQuickStatePrivate::inState
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickStatePrivate7inState(QQuickStatePrivate *self) {
  return self->inState;
}

//  writes the data member bool QQuickStatePrivate::inState
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate7inState(
    QQuickStatePrivate *self,
    bool value) {
  self->inState = value;
}

//  reads the data member QQuickStateGroup * QQuickStatePrivate::group
extern "C" Q_DECL_EXPORT
QQuickStateGroup *ritual_get_18QQuickStatePrivate5group(
    QQuickStatePrivate *self) {
  return self->group;
}

//  writes the data member QQuickStateGroup * QQuickStatePrivate::group
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickStatePrivate5group(
    QQuickStatePrivate *self,
    QQuickStateGroup *value) {
  self->group = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickStatePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickStatePrivate(
    QQuickStatePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickStatePrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickStatePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStatePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickStatePrivate>());
}
