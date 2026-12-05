//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4argumentsobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4argumentsobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4argumentsobject_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/private/qv4arrayobject_p.h>
#include <QtQml/private/qv4function_p.h>
#include <QtQml/private/qv4jscall_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qv4stackframe_p.h>
#include <QtQml/private/qv4string_p.h>
#include <QtQml/private/qv4symbol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4argumentsobject.cpp, line 21, as _ZN3QV44Heap21StrictArgumentsObject4initEPNS_17JSTypesStackFrameE
namespace QV4 {
inline void Heap::StrictArgumentsObject::init(QV4::JSTypesStackFrame *frame)

{
    Q_ASSERT(vtable() == QV4::StrictArgumentsObject::staticVTable());
    ExecutionEngine *v4 = internalClass->engine;

    Object::init();

    Q_ASSERT(internalClass->verifyIndex(v4->id_callee()->propertyKey(), CalleePropertyIndex));
    Q_ASSERT(internalClass->findValueOrSetter(v4->id_callee()->propertyKey()).index == CalleeSetterPropertyIndex);
    Q_ASSERT(internalClass->verifyIndex(v4->symbol_iterator()->propertyKey(), SymbolIteratorPropertyIndex));
    setProperty(v4, SymbolIteratorPropertyIndex, *v4->arrayProtoValues());
    setProperty(v4, CalleePropertyIndex, *v4->thrower());
    setProperty(v4, CalleeSetterPropertyIndex, *v4->thrower());

    Scope scope(v4);
    Scoped<QV4::StrictArgumentsObject> args(scope, this);
    args->arrayReserve(frame->argc());
    args->arrayPut(0, frame->argv(), frame->argc());

    Q_ASSERT(args->internalClass()->verifyIndex(v4->id_length()->propertyKey(), LengthPropertyIndex));
    setProperty(v4, LengthPropertyIndex, Value::fromInt32(frame->argc()));
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  QV4::Heap::StrictArgumentsObject as the
//      QV4::Heap::StrictArgumentsObjectData it is built on
extern "C" Q_DECL_EXPORT
QV4::Heap::StrictArgumentsObjectData *ritual_cast_QV4_Heap_StrictArgumentsObject_QV4_Heap_StrictArgumentsObjectData(
    QV4::Heap::StrictArgumentsObject *self) {
  return static_cast<QV4::Heap::StrictArgumentsObjectData *>(self);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QV4::Heap::StrictArgumentsObject::init(JSTypesStackFrame *frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap21StrictArgumentsObject4initEPNS_17JSTypesStackFrameE(
    QV4::Heap::StrictArgumentsObject *self,
    QV4::JSTypesStackFrame *frame) {
  self->init(frame);
}
