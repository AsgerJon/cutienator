//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiIndexedIndirectDrawCommand::~QRhiIndexedIndirectDrawCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiIndexedIndirectDrawCommandD1Ev(
    QRhiIndexedIndirectDrawCommand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiIndexedIndirectDrawCommand::QRhiIndexedIndirectDrawCommand()
extern "C" Q_DECL_EXPORT
QRhiIndexedIndirectDrawCommand *ritual_ZN30QRhiIndexedIndirectDrawCommandC1Ev() {
  return new QRhiIndexedIndirectDrawCommand();
}

//  QRhiIndexedIndirectDrawCommand::QRhiIndexedIndirectDrawCommand(const
//      QRhiIndexedIndirectDrawCommand &other)
extern "C" Q_DECL_EXPORT
QRhiIndexedIndirectDrawCommand *ritual_ZN30QRhiIndexedIndirectDrawCommandC1ERKS_(
    const QRhiIndexedIndirectDrawCommand *other) {
  return new QRhiIndexedIndirectDrawCommand(*other);
}

//  reads the data member quint32 QRhiIndexedIndirectDrawCommand::indexCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QRhiIndexedIndirectDrawCommand10indexCount(
    QRhiIndexedIndirectDrawCommand *self) {
  return self->indexCount;
}

//  writes the data member quint32 QRhiIndexedIndirectDrawCommand::indexCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiIndexedIndirectDrawCommand10indexCount(
    QRhiIndexedIndirectDrawCommand *self,
    quint32 value) {
  self->indexCount = value;
}

//  reads the data member quint32
//      QRhiIndexedIndirectDrawCommand::instanceCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QRhiIndexedIndirectDrawCommand13instanceCount(
    QRhiIndexedIndirectDrawCommand *self) {
  return self->instanceCount;
}

//  writes the data member quint32
//      QRhiIndexedIndirectDrawCommand::instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiIndexedIndirectDrawCommand13instanceCount(
    QRhiIndexedIndirectDrawCommand *self,
    quint32 value) {
  self->instanceCount = value;
}

//  reads the data member quint32 QRhiIndexedIndirectDrawCommand::firstIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QRhiIndexedIndirectDrawCommand10firstIndex(
    QRhiIndexedIndirectDrawCommand *self) {
  return self->firstIndex;
}

//  writes the data member quint32 QRhiIndexedIndirectDrawCommand::firstIndex
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiIndexedIndirectDrawCommand10firstIndex(
    QRhiIndexedIndirectDrawCommand *self,
    quint32 value) {
  self->firstIndex = value;
}

//  reads the data member qint32 QRhiIndexedIndirectDrawCommand::vertexOffset
extern "C" Q_DECL_EXPORT
qint32 ritual_get_30QRhiIndexedIndirectDrawCommand12vertexOffset(
    QRhiIndexedIndirectDrawCommand *self) {
  return self->vertexOffset;
}

//  writes the data member qint32
//      QRhiIndexedIndirectDrawCommand::vertexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiIndexedIndirectDrawCommand12vertexOffset(
    QRhiIndexedIndirectDrawCommand *self,
    qint32 value) {
  self->vertexOffset = value;
}

//  reads the data member quint32
//      QRhiIndexedIndirectDrawCommand::firstInstance
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QRhiIndexedIndirectDrawCommand13firstInstance(
    QRhiIndexedIndirectDrawCommand *self) {
  return self->firstInstance;
}

//  writes the data member quint32
//      QRhiIndexedIndirectDrawCommand::firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiIndexedIndirectDrawCommand13firstInstance(
    QRhiIndexedIndirectDrawCommand *self,
    quint32 value) {
  self->firstInstance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiIndexedIndirectDrawCommand, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiIndexedIndirectDrawCommand() {
  return new QMetaType(QMetaType::fromType<QRhiIndexedIndirectDrawCommand>());
}
