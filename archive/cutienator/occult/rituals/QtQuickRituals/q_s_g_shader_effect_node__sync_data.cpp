//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGShaderEffectNode::SyncData::~SyncData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGShaderEffectNode8SyncDataD1Ev(
    QSGShaderEffectNode::SyncData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGShaderEffectNode::SyncData::SyncData()
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::SyncData *ritual_ZN19QSGShaderEffectNode8SyncDataC1Ev() {
  return new QSGShaderEffectNode::SyncData();
}

//  QSGShaderEffectNode::SyncData::SyncData(const
//      QSGShaderEffectNode::SyncData &other)
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::SyncData *ritual_ZN19QSGShaderEffectNode8SyncDataC1ERKS0_(
    const QSGShaderEffectNode::SyncData *other) {
  return new QSGShaderEffectNode::SyncData(*other);
}

//  reads the data member DirtyShaderFlags
//      QSGShaderEffectNode::SyncData::dirty
extern "C" Q_DECL_EXPORT
int ritual_get_19QSGShaderEffectNode8SyncData5dirty(
    QSGShaderEffectNode::SyncData *self) {
  return static_cast<int>(self->dirty.toInt());
}

//  writes the data member DirtyShaderFlags
//      QSGShaderEffectNode::SyncData::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData5dirty(
    QSGShaderEffectNode::SyncData *self,
    int value) {
  self->dirty = QFlags<QSGShaderEffectNode::DirtyShaderFlag>::fromInt(value);
}

//  reads the data member CullMode QSGShaderEffectNode::SyncData::cullMode
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::CullMode ritual_get_19QSGShaderEffectNode8SyncData8cullMode(
    QSGShaderEffectNode::SyncData *self) {
  return self->cullMode;
}

//  writes the data member CullMode QSGShaderEffectNode::SyncData::cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData8cullMode(
    QSGShaderEffectNode::SyncData *self,
    QSGShaderEffectNode::CullMode value) {
  self->cullMode = value;
}

//  reads the data member bool QSGShaderEffectNode::SyncData::blending
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSGShaderEffectNode8SyncData8blending(
    QSGShaderEffectNode::SyncData *self) {
  return self->blending;
}

//  writes the data member bool QSGShaderEffectNode::SyncData::blending
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData8blending(
    QSGShaderEffectNode::SyncData *self,
    bool value) {
  self->blending = value;
}

//  reads the data member ShaderSyncData
//      QSGShaderEffectNode::SyncData::vertex
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::SyncData::ShaderSyncData *ritual_get_19QSGShaderEffectNode8SyncData6vertex(
    QSGShaderEffectNode::SyncData *self) {
  return &self->vertex;
}

//  writes the data member ShaderSyncData
//      QSGShaderEffectNode::SyncData::vertex
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData6vertex(
    QSGShaderEffectNode::SyncData *self,
    const QSGShaderEffectNode::SyncData::ShaderSyncData *value) {
  self->vertex = *value;
}

//  reads the data member ShaderSyncData
//      QSGShaderEffectNode::SyncData::fragment
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::SyncData::ShaderSyncData *ritual_get_19QSGShaderEffectNode8SyncData8fragment(
    QSGShaderEffectNode::SyncData *self) {
  return &self->fragment;
}

//  writes the data member ShaderSyncData
//      QSGShaderEffectNode::SyncData::fragment
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData8fragment(
    QSGShaderEffectNode::SyncData *self,
    const QSGShaderEffectNode::SyncData::ShaderSyncData *value) {
  self->fragment = *value;
}

//  reads the data member void *
//      QSGShaderEffectNode::SyncData::materialTypeCacheKey
extern "C" Q_DECL_EXPORT
void *ritual_get_19QSGShaderEffectNode8SyncData20materialTypeCacheKey(
    QSGShaderEffectNode::SyncData *self) {
  return self->materialTypeCacheKey;
}

//  writes the data member void *
//      QSGShaderEffectNode::SyncData::materialTypeCacheKey
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData20materialTypeCacheKey(
    QSGShaderEffectNode::SyncData *self,
    void *value) {
  self->materialTypeCacheKey = value;
}

//  reads the data member qint8 QSGShaderEffectNode::SyncData::viewCount
extern "C" Q_DECL_EXPORT
qint8 ritual_get_19QSGShaderEffectNode8SyncData9viewCount(
    QSGShaderEffectNode::SyncData *self) {
  return self->viewCount;
}

//  writes the data member qint8 QSGShaderEffectNode::SyncData::viewCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode8SyncData9viewCount(
    QSGShaderEffectNode::SyncData *self,
    qint8 value) {
  self->viewCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGShaderEffectNode::SyncData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGShaderEffectNode_SyncData() {
  return new QMetaType(QMetaType::fromType<QSGShaderEffectNode::SyncData>());
}
