//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Operator::~Operator()
extern "C" Q_DECL_EXPORT
void ritual_ZN8OperatorD1Ev(Operator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Operator::Operator()
extern "C" Q_DECL_EXPORT
Operator *ritual_ZN8OperatorC1Ev() {
  return new Operator();
}

//  Operator::Operator(const Operator &other)
extern "C" Q_DECL_EXPORT
Operator *ritual_ZN8OperatorC1ERKS_(const Operator *other) {
  return new Operator(*other);
}

//  reads the data member QPainter::CompositionMode Operator::mode
extern "C" Q_DECL_EXPORT
QPainter::CompositionMode ritual_get_8Operator4mode(Operator *self) {
  return self->mode;
}

//  writes the data member QPainter::CompositionMode Operator::mode
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator4mode(
    Operator *self,
    QPainter::CompositionMode value) {
  self->mode = value;
}

//  reads the data member DestFetchProc Operator::destFetch
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator9destFetch(Operator *self) {
  return reinterpret_cast<void *>(self->destFetch);
}

//  writes the data member DestFetchProc Operator::destFetch
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator9destFetch(Operator *self, void *value) {
  self->destFetch = reinterpret_cast<DestFetchProc>(value);
}

//  reads the data member DestStoreProc Operator::destStore
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator9destStore(Operator *self) {
  return reinterpret_cast<void *>(self->destStore);
}

//  writes the data member DestStoreProc Operator::destStore
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator9destStore(Operator *self, void *value) {
  self->destStore = reinterpret_cast<DestStoreProc>(value);
}

//  reads the data member SourceFetchProc Operator::srcFetch
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator8srcFetch(Operator *self) {
  return reinterpret_cast<void *>(self->srcFetch);
}

//  writes the data member SourceFetchProc Operator::srcFetch
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator8srcFetch(Operator *self, void *value) {
  self->srcFetch = reinterpret_cast<SourceFetchProc>(value);
}

//  reads the data member CompositionFunctionSolid Operator::funcSolid
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator9funcSolid(Operator *self) {
  return reinterpret_cast<void *>(self->funcSolid);
}

//  writes the data member CompositionFunctionSolid Operator::funcSolid
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator9funcSolid(Operator *self, void *value) {
  self->funcSolid = reinterpret_cast<CompositionFunctionSolid>(value);
}

//  reads the data member CompositionFunction Operator::func
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator4func(Operator *self) {
  return reinterpret_cast<void *>(self->func);
}

//  writes the data member CompositionFunction Operator::func
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator4func(Operator *self, void *value) {
  self->func = reinterpret_cast<CompositionFunction>(value);
}

//  reads the data member DestFetchProc64 Operator::destFetch64
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator11destFetch64(Operator *self) {
  return reinterpret_cast<void *>(self->destFetch64);
}

//  writes the data member DestFetchProc64 Operator::destFetch64
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator11destFetch64(Operator *self, void *value) {
  self->destFetch64 = reinterpret_cast<DestFetchProc64>(value);
}

//  reads the data member DestStoreProc64 Operator::destStore64
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator11destStore64(Operator *self) {
  return reinterpret_cast<void *>(self->destStore64);
}

//  writes the data member DestStoreProc64 Operator::destStore64
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator11destStore64(Operator *self, void *value) {
  self->destStore64 = reinterpret_cast<DestStoreProc64>(value);
}

//  reads the data member SourceFetchProc64 Operator::srcFetch64
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator10srcFetch64(Operator *self) {
  return reinterpret_cast<void *>(self->srcFetch64);
}

//  writes the data member SourceFetchProc64 Operator::srcFetch64
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator10srcFetch64(Operator *self, void *value) {
  self->srcFetch64 = reinterpret_cast<SourceFetchProc64>(value);
}

//  reads the data member CompositionFunctionSolid64 Operator::funcSolid64
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator11funcSolid64(Operator *self) {
  return reinterpret_cast<void *>(self->funcSolid64);
}

//  writes the data member CompositionFunctionSolid64 Operator::funcSolid64
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator11funcSolid64(Operator *self, void *value) {
  self->funcSolid64 = reinterpret_cast<CompositionFunctionSolid64>(value);
}

//  reads the data member CompositionFunction64 Operator::func64
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator6func64(Operator *self) {
  return reinterpret_cast<void *>(self->func64);
}

//  writes the data member CompositionFunction64 Operator::func64
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator6func64(Operator *self, void *value) {
  self->func64 = reinterpret_cast<CompositionFunction64>(value);
}

//  reads the data member DestFetchProcFP Operator::destFetchFP
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator11destFetchFP(Operator *self) {
  return reinterpret_cast<void *>(self->destFetchFP);
}

//  writes the data member DestFetchProcFP Operator::destFetchFP
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator11destFetchFP(Operator *self, void *value) {
  self->destFetchFP = reinterpret_cast<DestFetchProcFP>(value);
}

//  reads the data member DestStoreProcFP Operator::destStoreFP
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator11destStoreFP(Operator *self) {
  return reinterpret_cast<void *>(self->destStoreFP);
}

//  writes the data member DestStoreProcFP Operator::destStoreFP
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator11destStoreFP(Operator *self, void *value) {
  self->destStoreFP = reinterpret_cast<DestStoreProcFP>(value);
}

//  reads the data member SourceFetchProcFP Operator::srcFetchFP
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator10srcFetchFP(Operator *self) {
  return reinterpret_cast<void *>(self->srcFetchFP);
}

//  writes the data member SourceFetchProcFP Operator::srcFetchFP
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator10srcFetchFP(Operator *self, void *value) {
  self->srcFetchFP = reinterpret_cast<SourceFetchProcFP>(value);
}

//  reads the data member CompositionFunctionSolidFP Operator::funcSolidFP
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator11funcSolidFP(Operator *self) {
  return reinterpret_cast<void *>(self->funcSolidFP);
}

//  writes the data member CompositionFunctionSolidFP Operator::funcSolidFP
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator11funcSolidFP(Operator *self, void *value) {
  self->funcSolidFP = reinterpret_cast<CompositionFunctionSolidFP>(value);
}

//  reads the data member CompositionFunctionFP Operator::funcFP
extern "C" Q_DECL_EXPORT
void *ritual_get_8Operator6funcFP(Operator *self) {
  return reinterpret_cast<void *>(self->funcFP);
}

//  writes the data member CompositionFunctionFP Operator::funcFP
extern "C" Q_DECL_EXPORT
void ritual_set_8Operator6funcFP(Operator *self, void *value) {
  self->funcFP = reinterpret_cast<CompositionFunctionFP>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Operator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Operator() {
  return new QMetaType(QMetaType::fromType<Operator>());
}
