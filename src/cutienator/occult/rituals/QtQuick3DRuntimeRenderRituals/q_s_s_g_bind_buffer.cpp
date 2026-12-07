//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGBindBuffer::QSSGBindBuffer(const QByteArray &inBufName)
extern "C" Q_DECL_EXPORT
QSSGBindBuffer *ritual_ZN14QSSGBindBufferC1ERK10QByteArray(
    const QByteArray *inBufName) {
  return new QSSGBindBuffer(*inBufName);
}

//  QSSGBindBuffer::QSSGBindBuffer(const QSSGBindBuffer &command)
extern "C" Q_DECL_EXPORT
QSSGBindBuffer *ritual_ZN14QSSGBindBufferC1ERKS_(
    const QSSGBindBuffer *command) {
  return new QSSGBindBuffer(*command);
}

//  void QSSGBindBuffer::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QSSGBindBuffer8addDebugER6QDebug(
    const QSSGBindBuffer *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGBindBuffer::~QSSGBindBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGBindBufferD1Ev(QSSGBindBuffer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGBindBuffer::m_bufferName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QSSGBindBuffer12m_bufferName(QSSGBindBuffer *self) {
  return &self->m_bufferName;
}

//  writes the data member QByteArray QSSGBindBuffer::m_bufferName
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGBindBuffer12m_bufferName(
    QSSGBindBuffer *self,
    const QByteArray *value) {
  self->m_bufferName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBindBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBindBuffer() {
  return new QMetaType(QMetaType::fromType<QSSGBindBuffer>());
}
