//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4function_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4function_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::FunctionData::FunctionData(EngineBase *engine,
//      ExecutableCompilationUnit *compilationUnit_)
extern "C" Q_DECL_EXPORT
QV4::FunctionData *ritual_ZN3QV412FunctionDataC1EPNS_10EngineBaseEPNS_25ExecutableCompilationUnitE(
    QV4::EngineBase *engine,
    QV4::ExecutableCompilationUnit *compilationUnit_) {
  return new QV4::FunctionData(engine, compilationUnit_);
}

//  QV4::FunctionData::~FunctionData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412FunctionDataD1Ev(QV4::FunctionData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::FunctionData::FunctionData(const QV4::FunctionData &other)
extern "C" Q_DECL_EXPORT
QV4::FunctionData *ritual_ZN3QV412FunctionDataC1ERKS0_(
    const QV4::FunctionData *other) {
  return new QV4::FunctionData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::FunctionData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_FunctionData() {
  return new QMetaType(QMetaType::fromType<QV4::FunctionData>());
}
