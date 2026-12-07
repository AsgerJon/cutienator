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

//  QV4::Profiling::Profiler::SentMarker::SentMarker()
extern "C" Q_DECL_EXPORT
QV4::Profiling::Profiler::SentMarker *ritual_ZN3QV49Profiling8Profiler10SentMarkerC1Ev() {
  return new QV4::Profiling::Profiler::SentMarker();
}

//  QV4::Profiling::Profiler::SentMarker::SentMarker(const SentMarker &other)
extern "C" Q_DECL_EXPORT
QV4::Profiling::Profiler::SentMarker *ritual_ZN3QV49Profiling8Profiler10SentMarkerC1ERKS2_(
    const QV4::Profiling::Profiler::SentMarker *other) {
  return new QV4::Profiling::Profiler::SentMarker(*other);
}

//  QV4::Profiling::Profiler::SentMarker::~SentMarker()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49Profiling8Profiler10SentMarkerD1Ev(
    QV4::Profiling::Profiler::SentMarker *self) {
  delete self;
}

//  SentMarker &QV4::Profiling::Profiler::SentMarker::operator=(const
//      SentMarker &other)
extern "C" Q_DECL_EXPORT
QV4::Profiling::Profiler::SentMarker *ritual_ZN3QV49Profiling8Profiler10SentMarkeraSERKS2_(
    QV4::Profiling::Profiler::SentMarker *self,
    const QV4::Profiling::Profiler::SentMarker *other) {
  return &(self->operator=(*other));
}

//  void QV4::Profiling::Profiler::SentMarker::setFunction(Function
//      *function)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49Profiling8Profiler10SentMarker11setFunctionEPNS_8FunctionE(
    QV4::Profiling::Profiler::SentMarker *self,
    QV4::Function *function) {
  self->setFunction(function);
}

//  bool QV4::Profiling::Profiler::SentMarker::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV49Profiling8Profiler10SentMarker7isValidEv(
    const QV4::Profiling::Profiler::SentMarker *self) {
  return self->isValid();
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  reads the data member Function *
//      QV4::Profiling::Profiler::SentMarker::m_function
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_get_3QV49Profiling8Profiler10SentMarker10m_function(
    QV4::Profiling::Profiler::SentMarker *self) {
  return self->m_function;
}

//  writes the data member Function *
//      QV4::Profiling::Profiler::SentMarker::m_function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling8Profiler10SentMarker10m_function(
    QV4::Profiling::Profiler::SentMarker *self,
    QV4::Function *value) {
  self->m_function = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QV4::Profiling::Profiler::SentMarker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Profiling_Profiler_SentMarker() {
  return new QMetaType(QMetaType::fromType<QV4::Profiling::Profiler::SentMarker>());
}

#endif  // !(!QT_CONFIG(qml_debug))
