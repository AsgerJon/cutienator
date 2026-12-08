//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4writebarrier_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4writebarrier_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::WriteBarrier::write(EngineBase *engine, Heap::Base *base,
//      ReturnedValue *slot, ReturnedValue value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412WriteBarrier5writeEPNS_10EngineBaseEPNS_4Heap4BaseEPyy(
    QV4::EngineBase *engine,
    QV4::Heap::Base *base,
    QV4::ReturnedValue *slot,
    QV4::ReturnedValue value) {
  QV4::WriteBarrier::write(engine, base, slot, value);
}

//  void QV4::WriteBarrier::write_slowpath(EngineBase *engine, Heap::Base
//      *base, ReturnedValue *slot, ReturnedValue value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412WriteBarrier14write_slowpathEPNS_10EngineBaseEPNS_4Heap4BaseEPyy(
    QV4::EngineBase *engine,
    QV4::Heap::Base *base,
    QV4::ReturnedValue *slot,
    QV4::ReturnedValue value) {
  QV4::WriteBarrier::write_slowpath(engine, base, slot, value);
}

//  void QV4::WriteBarrier::write(EngineBase *engine, Heap::Base *base,
//      Heap::Base **slot, Heap::Base *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412WriteBarrier5writeEPNS_10EngineBaseEPNS_4Heap4BaseEPS5_S5_(
    QV4::EngineBase *engine,
    QV4::Heap::Base *base,
    QV4::Heap::Base **slot,
    QV4::Heap::Base *value) {
  QV4::WriteBarrier::write(engine, base, slot, value);
}

//  void QV4::WriteBarrier::write_slowpath(EngineBase *engine, Heap::Base
//      *base, Heap::Base **slot, Heap::Base *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412WriteBarrier14write_slowpathEPNS_10EngineBaseEPNS_4Heap4BaseEPS5_S5_(
    QV4::EngineBase *engine,
    QV4::Heap::Base *base,
    QV4::Heap::Base **slot,
    QV4::Heap::Base *value) {
  QV4::WriteBarrier::write_slowpath(engine, base, slot, value);
}

//  QV4::WriteBarrier::~WriteBarrier()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412WriteBarrierD1Ev(QV4::WriteBarrier *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::WriteBarrier::WriteBarrier()
extern "C" Q_DECL_EXPORT
QV4::WriteBarrier *ritual_ZN3QV412WriteBarrierC1Ev() {
  return new QV4::WriteBarrier();
}

//  QV4::WriteBarrier::WriteBarrier(const QV4::WriteBarrier &other)
extern "C" Q_DECL_EXPORT
QV4::WriteBarrier *ritual_ZN3QV412WriteBarrierC1ERKS0_(
    const QV4::WriteBarrier *other) {
  return new QV4::WriteBarrier(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::WriteBarrier, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_WriteBarrier() {
  return new QMetaType(QMetaType::fromType<QV4::WriteBarrier>());
}
