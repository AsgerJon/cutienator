//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4profiling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Profiling::FunctionCallProfiler::FunctionCallProfiler(ExecutionEngin
//      e *engine, Function *f)
extern "C" Q_DECL_EXPORT
QV4::Profiling::FunctionCallProfiler *ritual_ZN3QV49Profiling20FunctionCallProfilerC1EPNS_15ExecutionEngineEPNS_8FunctionE(
    QV4::ExecutionEngine *engine,
    QV4::Function *f) {
  return new QV4::Profiling::FunctionCallProfiler(engine, f);
}

//  QV4::Profiling::FunctionCallProfiler::~FunctionCallProfiler()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49Profiling20FunctionCallProfilerD1Ev(
    QV4::Profiling::FunctionCallProfiler *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  reads the data member Profiler *
//      QV4::Profiling::FunctionCallProfiler::profiler
extern "C" Q_DECL_EXPORT
QV4::Profiling::Profiler *ritual_get_3QV49Profiling20FunctionCallProfiler8profiler(
    QV4::Profiling::FunctionCallProfiler *self) {
  return self->profiler;
}

//  writes the data member Profiler *
//      QV4::Profiling::FunctionCallProfiler::profiler
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling20FunctionCallProfiler8profiler(
    QV4::Profiling::FunctionCallProfiler *self,
    QV4::Profiling::Profiler *value) {
  self->profiler = value;
}

//  reads the data member Function *
//      QV4::Profiling::FunctionCallProfiler::function
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_get_3QV49Profiling20FunctionCallProfiler8function(
    QV4::Profiling::FunctionCallProfiler *self) {
  return self->function;
}

//  writes the data member Function *
//      QV4::Profiling::FunctionCallProfiler::function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling20FunctionCallProfiler8function(
    QV4::Profiling::FunctionCallProfiler *self,
    QV4::Function *value) {
  self->function = value;
}

//  reads the data member qint64
//      QV4::Profiling::FunctionCallProfiler::startTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV49Profiling20FunctionCallProfiler9startTime(
    QV4::Profiling::FunctionCallProfiler *self) {
  return self->startTime;
}

//  writes the data member qint64
//      QV4::Profiling::FunctionCallProfiler::startTime
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling20FunctionCallProfiler9startTime(
    QV4::Profiling::FunctionCallProfiler *self,
    qint64 value) {
  self->startTime = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QV4::Profiling::FunctionCallProfiler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Profiling_FunctionCallProfiler() {
  return new QMetaType(QMetaType::fromType<QV4::Profiling::FunctionCallProfiler>());
}

#endif  // !(!QT_CONFIG(qml_debug))
