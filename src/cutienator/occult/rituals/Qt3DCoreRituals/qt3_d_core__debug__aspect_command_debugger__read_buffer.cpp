//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/aspectcommanddebugger_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/aspectcommanddebugger_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  qsizetype Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::size()
//      const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer4sizeEv(
    const Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self) {
  return self->size();
}

//  void Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::insert(const
//      QByteArray &array)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6insertERK10QByteArray(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self,
    const QByteArray *array) {
  self->insert(*array);
}

//  void Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::trim()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer4trimEv(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self) {
  self->trim();
}

//  Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::~ReadBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBufferD1Ev(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::ReadBuffer()
extern "C" Q_DECL_EXPORT
Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBufferC1Ev() {
  return new Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer();
}

//  Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::ReadBuffer(const
//      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *ritual_ZN8Qt3DCore5Debug21AspectCommandDebugger10ReadBufferC1ERKS2_(
    const Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *other) {
  return new Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer(*other);
}

//  reads the data member QByteArray
//      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::buffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6buffer(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self) {
  return &self->buffer;
}

//  writes the data member QByteArray
//      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6buffer(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self,
    const QByteArray *value) {
  self->buffer = *value;
}

//  reads the data member qsizetype
//      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::startIdx
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer8startIdx(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self) {
  return self->startIdx;
}

//  writes the data member qsizetype
//      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::startIdx
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer8startIdx(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self,
    qsizetype value) {
  self->startIdx = value;
}

//  reads the data member qsizetype
//      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::endIdx
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6endIdx(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self) {
  return self->endIdx;
}

//  writes the data member qsizetype
//      Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer::endIdx
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Debug21AspectCommandDebugger10ReadBuffer6endIdx(
    Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer *self,
    qsizetype value) {
  self->endIdx = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_Debug_AspectCommandDebugger_ReadBuffer() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::Debug::AspectCommandDebugger::ReadBuffer>());
}
