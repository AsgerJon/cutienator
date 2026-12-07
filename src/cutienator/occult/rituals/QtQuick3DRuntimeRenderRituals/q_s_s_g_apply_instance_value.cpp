//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGApplyInstanceValue::QSSGApplyInstanceValue(const QByteArray &inName,
//      QSSGRenderShaderValue::Type inValueType, quint32 inValueOffset)
extern "C" Q_DECL_EXPORT
QSSGApplyInstanceValue *ritual_ZN22QSSGApplyInstanceValueC1ERK10QByteArrayN21QSSGRenderShaderValue4TypeEj(
    const QByteArray *inName,
    QSSGRenderShaderValue::Type inValueType,
    quint32 inValueOffset) {
  return new QSSGApplyInstanceValue(*inName, inValueType, inValueOffset);
}

//  QSSGApplyInstanceValue::QSSGApplyInstanceValue()
extern "C" Q_DECL_EXPORT
QSSGApplyInstanceValue *ritual_ZN22QSSGApplyInstanceValueC1Ev() {
  return new QSSGApplyInstanceValue();
}

//  QSSGApplyInstanceValue::QSSGApplyInstanceValue(const
//      QSSGApplyInstanceValue &command)
extern "C" Q_DECL_EXPORT
QSSGApplyInstanceValue *ritual_ZN22QSSGApplyInstanceValueC1ERKS_(
    const QSSGApplyInstanceValue *command) {
  return new QSSGApplyInstanceValue(*command);
}

//  void QSSGApplyInstanceValue::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QSSGApplyInstanceValue8addDebugER6QDebug(
    const QSSGApplyInstanceValue *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGApplyInstanceValue::~QSSGApplyInstanceValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGApplyInstanceValueD1Ev(QSSGApplyInstanceValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGApplyInstanceValue::m_propertyName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_22QSSGApplyInstanceValue14m_propertyName(
    QSSGApplyInstanceValue *self) {
  return &self->m_propertyName;
}

//  writes the data member QByteArray QSSGApplyInstanceValue::m_propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGApplyInstanceValue14m_propertyName(
    QSSGApplyInstanceValue *self,
    const QByteArray *value) {
  self->m_propertyName = *value;
}

//  reads the data member QSSGRenderShaderValue::Type
//      QSSGApplyInstanceValue::m_valueType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderValue::Type ritual_get_22QSSGApplyInstanceValue11m_valueType(
    QSSGApplyInstanceValue *self) {
  return self->m_valueType;
}

//  writes the data member QSSGRenderShaderValue::Type
//      QSSGApplyInstanceValue::m_valueType
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGApplyInstanceValue11m_valueType(
    QSSGApplyInstanceValue *self,
    QSSGRenderShaderValue::Type value) {
  self->m_valueType = value;
}

//  reads the data member quint32 QSSGApplyInstanceValue::m_valueOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QSSGApplyInstanceValue13m_valueOffset(
    QSSGApplyInstanceValue *self) {
  return self->m_valueOffset;
}

//  writes the data member quint32 QSSGApplyInstanceValue::m_valueOffset
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGApplyInstanceValue13m_valueOffset(
    QSSGApplyInstanceValue *self,
    quint32 value) {
  self->m_valueOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGApplyInstanceValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGApplyInstanceValue() {
  return new QMetaType(QMetaType::fromType<QSSGApplyInstanceValue>());
}
