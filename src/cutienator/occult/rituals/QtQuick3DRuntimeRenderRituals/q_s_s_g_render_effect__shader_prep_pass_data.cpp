//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendereffect_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendereffect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderEffect::ShaderPrepPassData::~ShaderPrepPassData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect18ShaderPrepPassDataD1Ev(
    QSSGRenderEffect::ShaderPrepPassData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGRenderEffect::ShaderPrepPassData::ShaderPrepPassData()
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::ShaderPrepPassData *ritual_ZN16QSSGRenderEffect18ShaderPrepPassDataC1Ev() {
  return new QSSGRenderEffect::ShaderPrepPassData();
}

//  QSSGRenderEffect::ShaderPrepPassData::ShaderPrepPassData(const
//      QSSGRenderEffect::ShaderPrepPassData &other)
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::ShaderPrepPassData *ritual_ZN16QSSGRenderEffect18ShaderPrepPassDataC1ERKS0_(
    const QSSGRenderEffect::ShaderPrepPassData *other) {
  return new QSSGRenderEffect::ShaderPrepPassData(*other);
}

//  reads the data member QByteArray
//      QSSGRenderEffect::ShaderPrepPassData::shaderPathKeyPrefix
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QSSGRenderEffect18ShaderPrepPassData19shaderPathKeyPrefix(
    QSSGRenderEffect::ShaderPrepPassData *self) {
  return &self->shaderPathKeyPrefix;
}

//  writes the data member QByteArray
//      QSSGRenderEffect::ShaderPrepPassData::shaderPathKeyPrefix
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect18ShaderPrepPassData19shaderPathKeyPrefix(
    QSSGRenderEffect::ShaderPrepPassData *self,
    const QByteArray *value) {
  self->shaderPathKeyPrefix = *value;
}

//  reads the data member int
//      QSSGRenderEffect::ShaderPrepPassData::bindShaderCmdIndex
extern "C" Q_DECL_EXPORT
int ritual_get_16QSSGRenderEffect18ShaderPrepPassData18bindShaderCmdIndex(
    QSSGRenderEffect::ShaderPrepPassData *self) {
  return self->bindShaderCmdIndex;
}

//  writes the data member int
//      QSSGRenderEffect::ShaderPrepPassData::bindShaderCmdIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect18ShaderPrepPassData18bindShaderCmdIndex(
    QSSGRenderEffect::ShaderPrepPassData *self,
    int value) {
  self->bindShaderCmdIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderEffect::ShaderPrepPassData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderEffect_ShaderPrepPassData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderEffect::ShaderPrepPassData>());
}
