//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldelayedcallqueue_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmldelayedcallqueue_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4persistent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldelayedcallqueue_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmljavascriptexpression_p.h>
#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4jscall_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qv4qmlcontext_p.h>
#include <QtQml/QQmlError>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmldelayedcallqueue.cpp, line 21, as _ZNK20QQmlDelayedCallQueue19DelayedFunctionCall7executeEPN3QV415ExecutionEngineE
inline void QQmlDelayedCallQueue::DelayedFunctionCall::execute(QV4::ExecutionEngine *engine) const
{
    if (!m_guarded ||
            (!m_objectGuard.isNull() &&
             !QQmlData::wasDeleted(m_objectGuard) &&
             QQmlData::get(m_objectGuard) &&
             !QQmlData::get(m_objectGuard)->isQueuedForDeletion)) {

        QV4::Scope scope(engine);

        QV4::ArrayObject *array = m_args.as<QV4::ArrayObject>();
        const QV4::FunctionObject *callback = m_function.as<QV4::FunctionObject>();
        Q_ASSERT(callback);
        const int argCount = array ? array->getLength() : 0;
        QV4::JSCallArguments jsCallData(scope, argCount);
        *jsCallData.thisObject = QV4::Encode::undefined();

        for (int i = 0; i < argCount; i++) {
            jsCallData.args[i] = array->get(i);
        }

        callback->call(jsCallData);

        if (scope.hasException()) {
            QQmlError error = scope.engine->catchExceptionAsQmlError();
            error.setDescription(error.description() + QLatin1String(" (exception occurred during delayed function evaluation)"));
            QQmlEnginePrivate::warning(QQmlEnginePrivate::get(scope.engine->qmlEngine()), error);
        }
    }
}
//  -----------------------------------------------------------------------

//  QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall()
extern "C" Q_DECL_EXPORT
QQmlDelayedCallQueue::DelayedFunctionCall *ritual_ZN20QQmlDelayedCallQueue19DelayedFunctionCallC1Ev() {
  return new QQmlDelayedCallQueue::DelayedFunctionCall();
}

//  QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall(QV4::Persi
//      stentValue function)
extern "C" Q_DECL_EXPORT
QQmlDelayedCallQueue::DelayedFunctionCall *ritual_ZN20QQmlDelayedCallQueue19DelayedFunctionCallC1EN3QV415PersistentValueE(
    const QV4::PersistentValue *function) {
  return new QQmlDelayedCallQueue::DelayedFunctionCall(*function);
}

//  void
//      QQmlDelayedCallQueue::DelayedFunctionCall::execute(QV4::ExecutionEngi
//      ne *engine) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK20QQmlDelayedCallQueue19DelayedFunctionCall7executeEPN3QV415ExecutionEngineE(
    const QQmlDelayedCallQueue::DelayedFunctionCall *self,
    QV4::ExecutionEngine *engine) {
  self->execute(engine);
}

//  reads the data member QV4::PersistentValue
//      QQmlDelayedCallQueue::DelayedFunctionCall::m_function
extern "C" Q_DECL_EXPORT
QV4::PersistentValue *ritual_get_20QQmlDelayedCallQueue19DelayedFunctionCall10m_function(
    QQmlDelayedCallQueue::DelayedFunctionCall *self) {
  return &self->m_function;
}

//  writes the data member QV4::PersistentValue
//      QQmlDelayedCallQueue::DelayedFunctionCall::m_function
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDelayedCallQueue19DelayedFunctionCall10m_function(
    QQmlDelayedCallQueue::DelayedFunctionCall *self,
    const QV4::PersistentValue *value) {
  self->m_function = *value;
}

//  reads the data member QV4::PersistentValue
//      QQmlDelayedCallQueue::DelayedFunctionCall::m_args
extern "C" Q_DECL_EXPORT
QV4::PersistentValue *ritual_get_20QQmlDelayedCallQueue19DelayedFunctionCall6m_args(
    QQmlDelayedCallQueue::DelayedFunctionCall *self) {
  return &self->m_args;
}

//  writes the data member QV4::PersistentValue
//      QQmlDelayedCallQueue::DelayedFunctionCall::m_args
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDelayedCallQueue19DelayedFunctionCall6m_args(
    QQmlDelayedCallQueue::DelayedFunctionCall *self,
    const QV4::PersistentValue *value) {
  self->m_args = *value;
}

//  reads the data member bool
//      QQmlDelayedCallQueue::DelayedFunctionCall::m_guarded
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQmlDelayedCallQueue19DelayedFunctionCall9m_guarded(
    QQmlDelayedCallQueue::DelayedFunctionCall *self) {
  return self->m_guarded;
}

//  writes the data member bool
//      QQmlDelayedCallQueue::DelayedFunctionCall::m_guarded
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlDelayedCallQueue19DelayedFunctionCall9m_guarded(
    QQmlDelayedCallQueue::DelayedFunctionCall *self,
    bool value) {
  self->m_guarded = value;
}
