//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiIndirectDrawCommand::~QRhiIndirectDrawCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiIndirectDrawCommandD1Ev(QRhiIndirectDrawCommand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiIndirectDrawCommand::QRhiIndirectDrawCommand()
extern "C" Q_DECL_EXPORT
QRhiIndirectDrawCommand *ritual_ZN23QRhiIndirectDrawCommandC1Ev() {
  return new QRhiIndirectDrawCommand();
}

//  QRhiIndirectDrawCommand::QRhiIndirectDrawCommand(const
//      QRhiIndirectDrawCommand &other)
extern "C" Q_DECL_EXPORT
QRhiIndirectDrawCommand *ritual_ZN23QRhiIndirectDrawCommandC1ERKS_(
    const QRhiIndirectDrawCommand *other) {
  return new QRhiIndirectDrawCommand(*other);
}

//  reads the data member quint32 QRhiIndirectDrawCommand::vertexCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QRhiIndirectDrawCommand11vertexCount(
    QRhiIndirectDrawCommand *self) {
  return self->vertexCount;
}

//  writes the data member quint32 QRhiIndirectDrawCommand::vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiIndirectDrawCommand11vertexCount(
    QRhiIndirectDrawCommand *self,
    quint32 value) {
  self->vertexCount = value;
}

//  reads the data member quint32 QRhiIndirectDrawCommand::instanceCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QRhiIndirectDrawCommand13instanceCount(
    QRhiIndirectDrawCommand *self) {
  return self->instanceCount;
}

//  writes the data member quint32 QRhiIndirectDrawCommand::instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiIndirectDrawCommand13instanceCount(
    QRhiIndirectDrawCommand *self,
    quint32 value) {
  self->instanceCount = value;
}

//  reads the data member quint32 QRhiIndirectDrawCommand::firstVertex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QRhiIndirectDrawCommand11firstVertex(
    QRhiIndirectDrawCommand *self) {
  return self->firstVertex;
}

//  writes the data member quint32 QRhiIndirectDrawCommand::firstVertex
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiIndirectDrawCommand11firstVertex(
    QRhiIndirectDrawCommand *self,
    quint32 value) {
  self->firstVertex = value;
}

//  reads the data member quint32 QRhiIndirectDrawCommand::firstInstance
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QRhiIndirectDrawCommand13firstInstance(
    QRhiIndirectDrawCommand *self) {
  return self->firstInstance;
}

//  writes the data member quint32 QRhiIndirectDrawCommand::firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiIndirectDrawCommand13firstInstance(
    QRhiIndirectDrawCommand *self,
    quint32 value) {
  self->firstInstance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiIndirectDrawCommand, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiIndirectDrawCommand() {
  return new QMetaType(QMetaType::fromType<QRhiIndirectDrawCommand>());
}
