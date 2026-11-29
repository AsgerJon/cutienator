//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderlibraryman
//  ager_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderlibrarymanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGCustomShaderMetaData::~QSSGCustomShaderMetaData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGCustomShaderMetaDataD1Ev(
    QSSGCustomShaderMetaData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>

//  QSSGCustomShaderMetaData::QSSGCustomShaderMetaData()
extern "C" Q_DECL_EXPORT
QSSGCustomShaderMetaData *ritual_ZN24QSSGCustomShaderMetaDataC1Ev() {
  return new QSSGCustomShaderMetaData();
}

//  QSSGCustomShaderMetaData::QSSGCustomShaderMetaData(const
//      QSSGCustomShaderMetaData &other)
extern "C" Q_DECL_EXPORT
QSSGCustomShaderMetaData *ritual_ZN24QSSGCustomShaderMetaDataC1ERKS_(
    const QSSGCustomShaderMetaData *other) {
  return new QSSGCustomShaderMetaData(*other);
}

//  reads the data member Flags QSSGCustomShaderMetaData::flags
extern "C" Q_DECL_EXPORT
int ritual_get_24QSSGCustomShaderMetaData5flags(
    QSSGCustomShaderMetaData *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Flags QSSGCustomShaderMetaData::flags
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGCustomShaderMetaData5flags(
    QSSGCustomShaderMetaData *self,
    int value) {
  self->flags = QFlags<QSSGCustomShaderMetaData::Flag>::fromInt(value);
}

//  reads the data member QSSGShaderFeatures
//      QSSGCustomShaderMetaData::features
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_get_24QSSGCustomShaderMetaData8features(
    QSSGCustomShaderMetaData *self) {
  return &self->features;
}

//  writes the data member QSSGShaderFeatures
//      QSSGCustomShaderMetaData::features
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGCustomShaderMetaData8features(
    QSSGCustomShaderMetaData *self,
    const QSSGShaderFeatures *value) {
  self->features = *value;
}
