//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGShaderEffectNode::SyncData::ShaderSyncData::~ShaderSyncData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGShaderEffectNode8SyncData14ShaderSyncDataD1Ev(
    QSGShaderEffectNode::SyncData::ShaderSyncData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGShaderEffectNode::SyncData::ShaderSyncData::ShaderSyncData()
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::SyncData::ShaderSyncData *ritual_ZN19QSGShaderEffectNode8SyncData14ShaderSyncDataC1Ev() {
  return new QSGShaderEffectNode::SyncData::ShaderSyncData();
}

//  QSGShaderEffectNode::SyncData::ShaderSyncData::ShaderSyncData(const
//      QSGShaderEffectNode::SyncData::ShaderSyncData &other)
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::SyncData::ShaderSyncData *ritual_ZN19QSGShaderEffectNode8SyncData14ShaderSyncDataC1ERKS1_(
    const QSGShaderEffectNode::SyncData::ShaderSyncData *other) {
  return new QSGShaderEffectNode::SyncData::ShaderSyncData(*other);
}

//  reads the data member const ShaderData *
//      QSGShaderEffectNode::SyncData::ShaderSyncData::shader
extern "C" Q_DECL_EXPORT
const QSGShaderEffectNode::ShaderData *ritual_get_19QSGShaderEffectNode8SyncData14ShaderSyncData6shader(
    QSGShaderEffectNode::SyncData::ShaderSyncData *self) {
  return self->shader;
}

//  writes the data member const ShaderData *
//      QSGShaderEffectNode::SyncData::ShaderSyncData::shader
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData14ShaderSyncData6shader(
    QSGShaderEffectNode::SyncData::ShaderSyncData *self,
    const QSGShaderEffectNode::ShaderData *value) {
  self->shader = value;
}

//  reads the data member const QSet<int> *
//      QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyConstants
extern "C" Q_DECL_EXPORT
const QSet<int> *ritual_get_19QSGShaderEffectNode8SyncData14ShaderSyncData14dirtyConstants(
    QSGShaderEffectNode::SyncData::ShaderSyncData *self) {
  return self->dirtyConstants;
}

//  writes the data member const QSet<int> *
//      QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyConstants
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData14ShaderSyncData14dirtyConstants(
    QSGShaderEffectNode::SyncData::ShaderSyncData *self,
    const QSet<int> *value) {
  self->dirtyConstants = value;
}

//  reads the data member const QSet<int> *
//      QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyTextures
extern "C" Q_DECL_EXPORT
const QSet<int> *ritual_get_19QSGShaderEffectNode8SyncData14ShaderSyncData13dirtyTextures(
    QSGShaderEffectNode::SyncData::ShaderSyncData *self) {
  return self->dirtyTextures;
}

//  writes the data member const QSet<int> *
//      QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyTextures
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData14ShaderSyncData13dirtyTextures(
    QSGShaderEffectNode::SyncData::ShaderSyncData *self,
    const QSet<int> *value) {
  self->dirtyTextures = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGShaderEffectNode::SyncData::ShaderSyncData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGShaderEffectNode_SyncData_ShaderSyncData() {
  return new QMetaType(QMetaType::fromType<QSGShaderEffectNode::SyncData::ShaderSyncData>());
}
