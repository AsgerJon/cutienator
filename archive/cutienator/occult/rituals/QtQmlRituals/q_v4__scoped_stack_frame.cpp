//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4stackframe_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4stackframe_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ScopedStackFrame::ScopedStackFrame(const Scope &scope,
//      ExecutionContext *context)
extern "C" Q_DECL_EXPORT
QV4::ScopedStackFrame *ritual_ZN3QV416ScopedStackFrameC1ERKNS_5ScopeEPNS_16ExecutionContextE(
    const QV4::Scope *scope,
    QV4::ExecutionContext *context) {
  return new QV4::ScopedStackFrame(*scope, context);
}

//  QV4::ScopedStackFrame::~ScopedStackFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV416ScopedStackFrameD1Ev(QV4::ScopedStackFrame *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::ScopedStackFrame::ScopedStackFrame(const QV4::ScopedStackFrame
//      &other)
extern "C" Q_DECL_EXPORT
QV4::ScopedStackFrame *ritual_ZN3QV416ScopedStackFrameC1ERKS0_(
    const QV4::ScopedStackFrame *other) {
  return new QV4::ScopedStackFrame(*other);
}

//  reads the data member ExecutionEngine * QV4::ScopedStackFrame::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV416ScopedStackFrame6engine(
    QV4::ScopedStackFrame *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine * QV4::ScopedStackFrame::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV416ScopedStackFrame6engine(
    QV4::ScopedStackFrame *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  reads the data member MetaTypesStackFrame QV4::ScopedStackFrame::frame
extern "C" Q_DECL_EXPORT
QV4::MetaTypesStackFrame *ritual_get_3QV416ScopedStackFrame5frame(
    QV4::ScopedStackFrame *self) {
  return &self->frame;
}

//  writes the data member MetaTypesStackFrame QV4::ScopedStackFrame::frame
extern "C" Q_DECL_EXPORT
void ritual_set_3QV416ScopedStackFrame5frame(
    QV4::ScopedStackFrame *self,
    const QV4::MetaTypesStackFrame *value) {
  self->frame = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ScopedStackFrame, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ScopedStackFrame() {
  return new QMetaType(QMetaType::fromType<QV4::ScopedStackFrame>());
}
