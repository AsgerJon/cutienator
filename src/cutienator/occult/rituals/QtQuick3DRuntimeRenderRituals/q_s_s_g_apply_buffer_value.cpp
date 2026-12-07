//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGApplyBufferValue::QSSGApplyBufferValue(const QByteArray &bufferName,
//      const QByteArray &shaderSampler)
extern "C" Q_DECL_EXPORT
QSSGApplyBufferValue *ritual_ZN20QSSGApplyBufferValueC1ERK10QByteArrayS2_(
    const QByteArray *bufferName,
    const QByteArray *shaderSampler) {
  return new QSSGApplyBufferValue(*bufferName, *shaderSampler);
}

//  void QSSGApplyBufferValue::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK20QSSGApplyBufferValue8addDebugER6QDebug(
    const QSSGApplyBufferValue *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGApplyBufferValue::QSSGApplyBufferValue(const QSSGApplyBufferValue
//      &command)
extern "C" Q_DECL_EXPORT
QSSGApplyBufferValue *ritual_ZN20QSSGApplyBufferValueC1ERKS_(
    const QSSGApplyBufferValue *command) {
  return new QSSGApplyBufferValue(*command);
}

//  QSSGApplyBufferValue::~QSSGApplyBufferValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGApplyBufferValueD1Ev(QSSGApplyBufferValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGApplyBufferValue::m_bufferName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QSSGApplyBufferValue12m_bufferName(
    QSSGApplyBufferValue *self) {
  return &self->m_bufferName;
}

//  writes the data member QByteArray QSSGApplyBufferValue::m_bufferName
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGApplyBufferValue12m_bufferName(
    QSSGApplyBufferValue *self,
    const QByteArray *value) {
  self->m_bufferName = *value;
}

//  reads the data member QByteArray QSSGApplyBufferValue::m_samplerName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QSSGApplyBufferValue13m_samplerName(
    QSSGApplyBufferValue *self) {
  return &self->m_samplerName;
}

//  writes the data member QByteArray QSSGApplyBufferValue::m_samplerName
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGApplyBufferValue13m_samplerName(
    QSSGApplyBufferValue *self,
    const QByteArray *value) {
  self->m_samplerName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGApplyBufferValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGApplyBufferValue() {
  return new QMetaType(QMetaType::fromType<QSSGApplyBufferValue>());
}
