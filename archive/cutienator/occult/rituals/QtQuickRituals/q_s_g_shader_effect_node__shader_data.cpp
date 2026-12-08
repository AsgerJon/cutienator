//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGShaderEffectNode::ShaderData::ShaderData()
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::ShaderData *ritual_ZN19QSGShaderEffectNode10ShaderDataC1Ev() {
  return new QSGShaderEffectNode::ShaderData();
}

//  QSGShaderEffectNode::ShaderData::~ShaderData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGShaderEffectNode10ShaderDataD1Ev(
    QSGShaderEffectNode::ShaderData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSGShaderEffectNode::ShaderData::ShaderData(const
//      QSGShaderEffectNode::ShaderData &other)
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::ShaderData *ritual_ZN19QSGShaderEffectNode10ShaderDataC1ERKS0_(
    const QSGShaderEffectNode::ShaderData *other) {
  return new QSGShaderEffectNode::ShaderData(*other);
}

//  reads the data member bool QSGShaderEffectNode::ShaderData::hasShaderCode
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSGShaderEffectNode10ShaderData13hasShaderCode(
    QSGShaderEffectNode::ShaderData *self) {
  return self->hasShaderCode;
}

//  writes the data member bool
//      QSGShaderEffectNode::ShaderData::hasShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode10ShaderData13hasShaderCode(
    QSGShaderEffectNode::ShaderData *self,
    bool value) {
  self->hasShaderCode = value;
}

//  reads the data member QSGGuiThreadShaderEffectManager::ShaderInfo
//      QSGShaderEffectNode::ShaderData::shaderInfo
extern "C" Q_DECL_EXPORT
QSGGuiThreadShaderEffectManager::ShaderInfo *ritual_get_19QSGShaderEffectNode10ShaderData10shaderInfo(
    QSGShaderEffectNode::ShaderData *self) {
  return &self->shaderInfo;
}

//  writes the data member QSGGuiThreadShaderEffectManager::ShaderInfo
//      QSGShaderEffectNode::ShaderData::shaderInfo
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode10ShaderData10shaderInfo(
    QSGShaderEffectNode::ShaderData *self,
    const QSGGuiThreadShaderEffectManager::ShaderInfo *value) {
  self->shaderInfo = *value;
}

//  reads the data member QList<VariableData>
//      QSGShaderEffectNode::ShaderData::varData
extern "C" Q_DECL_EXPORT
QList<QSGShaderEffectNode::VariableData> *ritual_get_19QSGShaderEffectNode10ShaderData7varData(
    QSGShaderEffectNode::ShaderData *self) {
  return &self->varData;
}

//  writes the data member QList<VariableData>
//      QSGShaderEffectNode::ShaderData::varData
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode10ShaderData7varData(
    QSGShaderEffectNode::ShaderData *self,
    const QList<QSGShaderEffectNode::VariableData> *value) {
  self->varData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGShaderEffectNode::ShaderData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGShaderEffectNode_ShaderData() {
  return new QMetaType(QMetaType::fromType<QSGShaderEffectNode::ShaderData>());
}
