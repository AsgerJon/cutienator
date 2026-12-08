//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/qssgrendershadowmap.cpp, line 547, as _ZN18QSSGShadowMapEntryC1Ev
inline QSSGShadowMapEntry::QSSGShadowMapEntry()
    : m_lightIndex(std::numeric_limits<quint32>::max())
{
}

//  from ../qtquick3d/src/runtimerender/qssgrendershadowmap.cpp, line 552, as _ZN18QSSGShadowMapEntry9withAtlasEj
inline QSSGShadowMapEntry QSSGShadowMapEntry::withAtlas(quint32 lightIdx)
{
    QSSGShadowMapEntry e;
    e.m_lightIndex = lightIdx;
    return e;
}

//  from ../qtquick3d/src/runtimerender/qssgrendershadowmap.cpp, line 559, as _ZN18QSSGShadowMapEntry19destroyRhiResourcesEv
inline void QSSGShadowMapEntry::destroyRhiResources()
{
    delete m_rhiDepthCube;
    m_rhiDepthCube = nullptr;
    delete m_rhiDepthStencilCube;
    m_rhiDepthStencilCube = nullptr;
    qDeleteAll(m_rhiRenderTargetCube);
    m_rhiRenderTargetCube.fill(nullptr);
    delete m_rhiRenderPassDescCube;
    m_rhiRenderPassDescCube = nullptr;
    delete m_cubeToAtlasFrontSrb;
    m_cubeToAtlasFrontSrb = nullptr;
    delete m_cubeToAtlasBackSrb;
    m_cubeToAtlasBackSrb = nullptr;

    // un-owned references
    m_rhiRenderTargets.fill(nullptr);
    m_rhiRenderPassDesc.fill(nullptr);
}
//  -----------------------------------------------------------------------

//  QSSGShadowMapEntry::QSSGShadowMapEntry()
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry *ritual_ZN18QSSGShadowMapEntryC1Ev() {
  return new QSSGShadowMapEntry();
}

//  QSSGShadowMapEntry QSSGShadowMapEntry::withAtlas(quint32 lightIdx)
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry *ritual_ZN18QSSGShadowMapEntry9withAtlasEj(
    quint32 lightIdx) {
  return new QSSGShadowMapEntry(QSSGShadowMapEntry::withAtlas(lightIdx));
}

//  void QSSGShadowMapEntry::destroyRhiResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShadowMapEntry19destroyRhiResourcesEv(
    QSSGShadowMapEntry *self) {
  self->destroyRhiResources();
}

//  QSSGShadowMapEntry::~QSSGShadowMapEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShadowMapEntryD1Ev(QSSGShadowMapEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  QSSGShadowMapEntry::QSSGShadowMapEntry(const QSSGShadowMapEntry &other)
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry *ritual_ZN18QSSGShadowMapEntryC1ERKS_(
    const QSSGShadowMapEntry *other) {
  return new QSSGShadowMapEntry(*other);
}

//  reads the data member quint32 QSSGShadowMapEntry::m_lightIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18QSSGShadowMapEntry12m_lightIndex(
    QSSGShadowMapEntry *self) {
  return self->m_lightIndex;
}

//  writes the data member quint32 QSSGShadowMapEntry::m_lightIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry12m_lightIndex(
    QSSGShadowMapEntry *self,
    quint32 value) {
  self->m_lightIndex = value;
}

//  reads the data member quint32 QSSGShadowMapEntry::m_depthArrayIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18QSSGShadowMapEntry17m_depthArrayIndex(
    QSSGShadowMapEntry *self) {
  return self->m_depthArrayIndex;
}

//  writes the data member quint32 QSSGShadowMapEntry::m_depthArrayIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry17m_depthArrayIndex(
    QSSGShadowMapEntry *self,
    quint32 value) {
  self->m_depthArrayIndex = value;
}

//  reads the data member QRhiTexture * QSSGShadowMapEntry::m_rhiDepthCube
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_18QSSGShadowMapEntry14m_rhiDepthCube(
    QSSGShadowMapEntry *self) {
  return self->m_rhiDepthCube;
}

//  writes the data member QRhiTexture * QSSGShadowMapEntry::m_rhiDepthCube
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry14m_rhiDepthCube(
    QSSGShadowMapEntry *self,
    QRhiTexture *value) {
  self->m_rhiDepthCube = value;
}

//  reads the data member QRhiRenderBuffer *
//      QSSGShadowMapEntry::m_rhiDepthStencilCube
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_18QSSGShadowMapEntry21m_rhiDepthStencilCube(
    QSSGShadowMapEntry *self) {
  return self->m_rhiDepthStencilCube;
}

//  writes the data member QRhiRenderBuffer *
//      QSSGShadowMapEntry::m_rhiDepthStencilCube
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry21m_rhiDepthStencilCube(
    QSSGShadowMapEntry *self,
    QRhiRenderBuffer *value) {
  self->m_rhiDepthStencilCube = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGShadowMapEntry::m_rhiRenderPassDescCube
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_18QSSGShadowMapEntry23m_rhiRenderPassDescCube(
    QSSGShadowMapEntry *self) {
  return self->m_rhiRenderPassDescCube;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGShadowMapEntry::m_rhiRenderPassDescCube
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry23m_rhiRenderPassDescCube(
    QSSGShadowMapEntry *self,
    QRhiRenderPassDescriptor *value) {
  self->m_rhiRenderPassDescCube = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGShadowMapEntry::m_cubeToAtlasFrontSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_18QSSGShadowMapEntry21m_cubeToAtlasFrontSrb(
    QSSGShadowMapEntry *self) {
  return self->m_cubeToAtlasFrontSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGShadowMapEntry::m_cubeToAtlasFrontSrb
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry21m_cubeToAtlasFrontSrb(
    QSSGShadowMapEntry *self,
    QRhiShaderResourceBindings *value) {
  self->m_cubeToAtlasFrontSrb = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGShadowMapEntry::m_cubeToAtlasBackSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_18QSSGShadowMapEntry20m_cubeToAtlasBackSrb(
    QSSGShadowMapEntry *self) {
  return self->m_cubeToAtlasBackSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGShadowMapEntry::m_cubeToAtlasBackSrb
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry20m_cubeToAtlasBackSrb(
    QSSGShadowMapEntry *self,
    QRhiShaderResourceBindings *value) {
  self->m_cubeToAtlasBackSrb = value;
}

//  reads the data member QMatrix4x4 QSSGShadowMapEntry::m_lightView
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_18QSSGShadowMapEntry11m_lightView(
    QSSGShadowMapEntry *self) {
  return &self->m_lightView;
}

//  writes the data member QMatrix4x4 QSSGShadowMapEntry::m_lightView
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry11m_lightView(
    QSSGShadowMapEntry *self,
    const QMatrix4x4 *value) {
  self->m_lightView = *value;
}

//  reads the data member quint32 QSSGShadowMapEntry::m_csmNumSplits
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18QSSGShadowMapEntry14m_csmNumSplits(
    QSSGShadowMapEntry *self) {
  return self->m_csmNumSplits;
}

//  writes the data member quint32 QSSGShadowMapEntry::m_csmNumSplits
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry14m_csmNumSplits(
    QSSGShadowMapEntry *self,
    quint32 value) {
  self->m_csmNumSplits = value;
}

//  reads the data member float QSSGShadowMapEntry::m_shadowMapFar
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGShadowMapEntry14m_shadowMapFar(
    QSSGShadowMapEntry *self) {
  return self->m_shadowMapFar;
}

//  writes the data member float QSSGShadowMapEntry::m_shadowMapFar
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry14m_shadowMapFar(
    QSSGShadowMapEntry *self,
    float value) {
  self->m_shadowMapFar = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGShadowMapEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGShadowMapEntry> *ritual_list_make_QSSGShadowMapEntry() {
  return new QList<QSSGShadowMapEntry>();
}

//  void QList<QSSGShadowMapEntry>::append(const QSSGShadowMapEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGShadowMapEntry(
    QList<QSSGShadowMapEntry> *self,
    const QSSGShadowMapEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGShadowMapEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGShadowMapEntry(
    const QList<QSSGShadowMapEntry> *self) {
  return self->size();
}

//  const QSSGShadowMapEntry &QList<QSSGShadowMapEntry>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry *ritual_list_at_QSSGShadowMapEntry(
    const QList<QSSGShadowMapEntry> *self,
    long long index) {
  return new QSSGShadowMapEntry(self->at(index));
}

//  QList<QSSGShadowMapEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGShadowMapEntry(QList<QSSGShadowMapEntry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShadowMapEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShadowMapEntry() {
  return new QMetaType(QMetaType::fromType<QSSGShadowMapEntry>());
}

//  the QMetaType of QList<QSSGShadowMapEntry>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGShadowMapEntry() {
  return new QMetaType(QMetaType::fromType<QList<QSSGShadowMapEntry>>());
}

//  the QMetaSequence of QList<QSSGShadowMapEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGShadowMapEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGShadowMapEntry>>());
}
