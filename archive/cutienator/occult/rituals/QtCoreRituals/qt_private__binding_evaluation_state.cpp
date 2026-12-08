//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qproperty.h>
#include <QtCore/private/qproperty_p.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/QScopeGuard>
#include <QtCore/qalloc.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/private/qthread_p.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmutex.h>
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/kernel/qproperty.cpp, line 603, as _ZN9QtPrivate22BindingEvaluationStateC1EP23QPropertyBindingPrivateP14QBindingStatus
namespace QtPrivate {
inline BindingEvaluationState::BindingEvaluationState(QPropertyBindingPrivate *binding, QBindingStatus *status)
    : binding(binding)
{
    Q_ASSERT(status);
    QBindingStatus *s = status;
    // store a pointer to the currentBindingEvaluationState to avoid a TLS lookup in
    // the destructor (as these come with a non zero cost)
    currentState = &s->currentlyEvaluatingBinding;
    previousState = *currentState;
    *currentState = this;
    binding->clearDependencyObservers();
}
}  // namespace QtPrivate
//  -----------------------------------------------------------------------

//  QtPrivate::BindingEvaluationState::BindingEvaluationState(QPropertyBindin
//      gPrivate *binding, QBindingStatus *status)
extern "C" Q_DECL_EXPORT
QtPrivate::BindingEvaluationState *ritual_ZN9QtPrivate22BindingEvaluationStateC1EP23QPropertyBindingPrivateP14QBindingStatus(
    QPropertyBindingPrivate *binding,
    QBindingStatus *status) {
  return new QtPrivate::BindingEvaluationState(binding, status);
}

//  QtPrivate::BindingEvaluationState::~BindingEvaluationState()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate22BindingEvaluationStateD1Ev(
    QtPrivate::BindingEvaluationState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::BindingEvaluationState::BindingEvaluationState(const
//      QtPrivate::BindingEvaluationState &other)
extern "C" Q_DECL_EXPORT
QtPrivate::BindingEvaluationState *ritual_ZN9QtPrivate22BindingEvaluationStateC1ERKS0_(
    const QtPrivate::BindingEvaluationState *other) {
  return new QtPrivate::BindingEvaluationState(*other);
}

//  reads the data member QPropertyBindingPrivate *
//      QtPrivate::BindingEvaluationState::binding
extern "C" Q_DECL_EXPORT
QPropertyBindingPrivate *ritual_get_9QtPrivate22BindingEvaluationState7binding(
    QtPrivate::BindingEvaluationState *self) {
  return self->binding;
}

//  writes the data member QPropertyBindingPrivate *
//      QtPrivate::BindingEvaluationState::binding
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate22BindingEvaluationState7binding(
    QtPrivate::BindingEvaluationState *self,
    QPropertyBindingPrivate *value) {
  self->binding = value;
}

//  reads the data member BindingEvaluationState *
//      QtPrivate::BindingEvaluationState::previousState
extern "C" Q_DECL_EXPORT
QtPrivate::BindingEvaluationState *ritual_get_9QtPrivate22BindingEvaluationState13previousState(
    QtPrivate::BindingEvaluationState *self) {
  return self->previousState;
}

//  writes the data member BindingEvaluationState *
//      QtPrivate::BindingEvaluationState::previousState
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate22BindingEvaluationState13previousState(
    QtPrivate::BindingEvaluationState *self,
    QtPrivate::BindingEvaluationState *value) {
  self->previousState = value;
}

//  reads the data member BindingEvaluationState **
//      QtPrivate::BindingEvaluationState::currentState
extern "C" Q_DECL_EXPORT
QtPrivate::BindingEvaluationState **ritual_get_9QtPrivate22BindingEvaluationState12currentState(
    QtPrivate::BindingEvaluationState *self) {
  return self->currentState;
}

//  writes the data member BindingEvaluationState **
//      QtPrivate::BindingEvaluationState::currentState
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate22BindingEvaluationState12currentState(
    QtPrivate::BindingEvaluationState *self,
    QtPrivate::BindingEvaluationState **value) {
  self->currentState = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::BindingEvaluationState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_BindingEvaluationState() {
  return new QMetaType(QMetaType::fromType<QtPrivate::BindingEvaluationState>());
}
