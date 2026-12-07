//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4enginebase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4enginebase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Heap::InternalClass *QV4::EngineBase::internalClasses(InternalClassType
//      icType)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV410EngineBase15internalClassesENS0_17InternalClassTypeE(
    QV4::EngineBase *self,
    QV4::EngineBase::InternalClassType icType) {
  return self->internalClasses(icType);
}

//  QV4::EngineBase::~EngineBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410EngineBaseD1Ev(QV4::EngineBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::EngineBase::EngineBase()
extern "C" Q_DECL_EXPORT
QV4::EngineBase *ritual_ZN3QV410EngineBaseC1Ev() {
  return new QV4::EngineBase();
}

//  QV4::EngineBase::EngineBase(const QV4::EngineBase &other)
extern "C" Q_DECL_EXPORT
QV4::EngineBase *ritual_ZN3QV410EngineBaseC1ERKS0_(
    const QV4::EngineBase *other) {
  return new QV4::EngineBase(*other);
}

//  reads the data member CppStackFrame * QV4::EngineBase::currentStackFrame
extern "C" Q_DECL_EXPORT
QV4::CppStackFrame *ritual_get_3QV410EngineBase17currentStackFrame(
    QV4::EngineBase *self) {
  return self->currentStackFrame;
}

//  writes the data member CppStackFrame * QV4::EngineBase::currentStackFrame
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase17currentStackFrame(
    QV4::EngineBase *self,
    QV4::CppStackFrame *value) {
  self->currentStackFrame = value;
}

//  reads the data member Value * QV4::EngineBase::jsStackTop
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV410EngineBase10jsStackTop(QV4::EngineBase *self) {
  return self->jsStackTop;
}

//  writes the data member Value * QV4::EngineBase::jsStackTop
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase10jsStackTop(
    QV4::EngineBase *self,
    QV4::Value *value) {
  self->jsStackTop = value;
}

//  reads the data member quint8 QV4::EngineBase::hasException
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV410EngineBase12hasException(QV4::EngineBase *self) {
  return self->hasException;
}

//  writes the data member quint8 QV4::EngineBase::hasException
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase12hasException(
    QV4::EngineBase *self,
    quint8 value) {
  self->hasException = value;
}

#if defined(Q_ATOMIC_INT8_IS_SUPPORTED)
//  reads the data member quint16 QV4::EngineBase::unused
extern "C" Q_DECL_EXPORT
quint16 ritual_get_3QV410EngineBase6unused(QV4::EngineBase *self) {
  return self->unused;
}
#endif  // defined(Q_ATOMIC_INT8_IS_SUPPORTED)

#if defined(Q_ATOMIC_INT8_IS_SUPPORTED)
//  writes the data member quint16 QV4::EngineBase::unused
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase6unused(
    QV4::EngineBase *self,
    quint16 value) {
  self->unused = value;
}
#endif  // defined(Q_ATOMIC_INT8_IS_SUPPORTED)

//  reads the data member quint8 QV4::EngineBase::isExecutingInRegExpJIT
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV410EngineBase22isExecutingInRegExpJIT(
    QV4::EngineBase *self) {
  return self->isExecutingInRegExpJIT;
}

//  writes the data member quint8 QV4::EngineBase::isExecutingInRegExpJIT
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase22isExecutingInRegExpJIT(
    QV4::EngineBase *self,
    quint8 value) {
  self->isExecutingInRegExpJIT = value;
}

//  reads the data member quint8 QV4::EngineBase::isInitialized
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV410EngineBase13isInitialized(QV4::EngineBase *self) {
  return self->isInitialized;
}

//  writes the data member quint8 QV4::EngineBase::isInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase13isInitialized(
    QV4::EngineBase *self,
    quint8 value) {
  self->isInitialized = value;
}

//  reads the data member quint8 QV4::EngineBase::inShutdown
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV410EngineBase10inShutdown(QV4::EngineBase *self) {
  return self->inShutdown;
}

//  writes the data member quint8 QV4::EngineBase::inShutdown
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase10inShutdown(
    QV4::EngineBase *self,
    quint8 value) {
  self->inShutdown = value;
}

//  reads the data member quint8 QV4::EngineBase::isGCOngoing
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV410EngineBase11isGCOngoing(QV4::EngineBase *self) {
  return self->isGCOngoing;
}

//  writes the data member quint8 QV4::EngineBase::isGCOngoing
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase11isGCOngoing(
    QV4::EngineBase *self,
    quint8 value) {
  self->isGCOngoing = value;
}

//  reads the data member MemoryManager * QV4::EngineBase::memoryManager
extern "C" Q_DECL_EXPORT
QV4::MemoryManager *ritual_get_3QV410EngineBase13memoryManager(
    QV4::EngineBase *self) {
  return self->memoryManager;
}

//  writes the data member MemoryManager * QV4::EngineBase::memoryManager
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase13memoryManager(
    QV4::EngineBase *self,
    QV4::MemoryManager *value) {
  self->memoryManager = value;
}

//  reads the data member const void * QV4::EngineBase::cppStackLimit
extern "C" Q_DECL_EXPORT
const void *ritual_get_3QV410EngineBase13cppStackLimit(
    QV4::EngineBase *self) {
  return self->cppStackLimit;
}

//  writes the data member const void * QV4::EngineBase::cppStackLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase13cppStackLimit(
    QV4::EngineBase *self,
    const void *value) {
  self->cppStackLimit = value;
}

//  reads the data member Object * QV4::EngineBase::globalObject
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_get_3QV410EngineBase12globalObject(
    QV4::EngineBase *self) {
  return self->globalObject;
}

//  writes the data member Object * QV4::EngineBase::globalObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase12globalObject(
    QV4::EngineBase *self,
    QV4::Object *value) {
  self->globalObject = value;
}

//  reads the data member Value * QV4::EngineBase::jsStackLimit
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV410EngineBase12jsStackLimit(
    QV4::EngineBase *self) {
  return self->jsStackLimit;
}

//  writes the data member Value * QV4::EngineBase::jsStackLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase12jsStackLimit(
    QV4::EngineBase *self,
    QV4::Value *value) {
  self->jsStackLimit = value;
}

//  reads the data member Value * QV4::EngineBase::jsStackBase
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV410EngineBase11jsStackBase(QV4::EngineBase *self) {
  return self->jsStackBase;
}

//  writes the data member Value * QV4::EngineBase::jsStackBase
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase11jsStackBase(
    QV4::EngineBase *self,
    QV4::Value *value) {
  self->jsStackBase = value;
}

//  reads the data member IdentifierTable * QV4::EngineBase::identifierTable
extern "C" Q_DECL_EXPORT
QV4::IdentifierTable *ritual_get_3QV410EngineBase15identifierTable(
    QV4::EngineBase *self) {
  return self->identifierTable;
}

//  writes the data member IdentifierTable * QV4::EngineBase::identifierTable
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase15identifierTable(
    QV4::EngineBase *self,
    QV4::IdentifierTable *value) {
  self->identifierTable = value;
}

//  reads the data member Value * QV4::EngineBase::exceptionValue
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_get_3QV410EngineBase14exceptionValue(
    QV4::EngineBase *self) {
  return self->exceptionValue;
}

//  writes the data member Value * QV4::EngineBase::exceptionValue
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410EngineBase14exceptionValue(
    QV4::EngineBase *self,
    QV4::Value *value) {
  self->exceptionValue = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::EngineBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_EngineBase() {
  return new QMetaType(QMetaType::fromType<QV4::EngineBase>());
}
