//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShadowMapEntry::AtlasEntry::~AtlasEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShadowMapEntry10AtlasEntryD1Ev(
    QSSGShadowMapEntry::AtlasEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShadowMapEntry::AtlasEntry::AtlasEntry()
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry::AtlasEntry *ritual_ZN18QSSGShadowMapEntry10AtlasEntryC1Ev() {
  return new QSSGShadowMapEntry::AtlasEntry();
}

//  QSSGShadowMapEntry::AtlasEntry::AtlasEntry(const
//      QSSGShadowMapEntry::AtlasEntry &other)
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry::AtlasEntry *ritual_ZN18QSSGShadowMapEntry10AtlasEntryC1ERKS0_(
    const QSSGShadowMapEntry::AtlasEntry *other) {
  return new QSSGShadowMapEntry::AtlasEntry(*other);
}

//  reads the data member int QSSGShadowMapEntry::AtlasEntry::layerIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGShadowMapEntry10AtlasEntry10layerIndex(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->layerIndex;
}

//  writes the data member int QSSGShadowMapEntry::AtlasEntry::layerIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry10layerIndex(
    QSSGShadowMapEntry::AtlasEntry *self,
    int value) {
  self->layerIndex = value;
}

//  reads the data member float QSSGShadowMapEntry::AtlasEntry::uOffset
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGShadowMapEntry10AtlasEntry7uOffset(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->uOffset;
}

//  writes the data member float QSSGShadowMapEntry::AtlasEntry::uOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry7uOffset(
    QSSGShadowMapEntry::AtlasEntry *self,
    float value) {
  self->uOffset = value;
}

//  reads the data member float QSSGShadowMapEntry::AtlasEntry::vOffset
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGShadowMapEntry10AtlasEntry7vOffset(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->vOffset;
}

//  writes the data member float QSSGShadowMapEntry::AtlasEntry::vOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry7vOffset(
    QSSGShadowMapEntry::AtlasEntry *self,
    float value) {
  self->vOffset = value;
}

//  reads the data member float QSSGShadowMapEntry::AtlasEntry::uvScale
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGShadowMapEntry10AtlasEntry7uvScale(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->uvScale;
}

//  writes the data member float QSSGShadowMapEntry::AtlasEntry::uvScale
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry7uvScale(
    QSSGShadowMapEntry::AtlasEntry *self,
    float value) {
  self->uvScale = value;
}
