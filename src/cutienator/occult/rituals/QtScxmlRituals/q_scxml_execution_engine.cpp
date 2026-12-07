//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#include <QtScxml/private/qscxmlcompiler_p.h>
#include <QtScxml/private/qscxmlevent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtscxml/src/scxml/qscxmlexecutablecontent.cpp, line 238, as _ZN21QScxmlExecutionEngineC1EP18QScxmlStateMachine
#if !defined(BUILD_QSCXMLC)
inline QScxmlExecutionEngine::QScxmlExecutionEngine(QScxmlStateMachine *stateMachine)
    : stateMachine(stateMachine)
{
    Q_ASSERT(stateMachine);
}
#endif  // !defined(BUILD_QSCXMLC)
//  -----------------------------------------------------------------------

//  QScxmlExecutionEngine::QScxmlExecutionEngine(QScxmlStateMachine
//      *stateMachine)
extern "C" Q_DECL_EXPORT
QScxmlExecutionEngine *ritual_ZN21QScxmlExecutionEngineC1EP18QScxmlStateMachine(
    QScxmlStateMachine *stateMachine) {
  return new QScxmlExecutionEngine(stateMachine);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  reads the data member QScxmlStateMachine *
//      QScxmlExecutionEngine::stateMachine
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_get_21QScxmlExecutionEngine12stateMachine(
    QScxmlExecutionEngine *self) {
  return self->stateMachine;
}

//  writes the data member QScxmlStateMachine *
//      QScxmlExecutionEngine::stateMachine
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlExecutionEngine12stateMachine(
    QScxmlExecutionEngine *self,
    QScxmlStateMachine *value) {
  self->stateMachine = value;
}

//  reads the data member QVariant QScxmlExecutionEngine::extraData
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_21QScxmlExecutionEngine9extraData(
    QScxmlExecutionEngine *self) {
  return &self->extraData;
}

//  writes the data member QVariant QScxmlExecutionEngine::extraData
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlExecutionEngine9extraData(
    QScxmlExecutionEngine *self,
    const QVariant *value) {
  self->extraData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutionEngine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutionEngine() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutionEngine>());
}
