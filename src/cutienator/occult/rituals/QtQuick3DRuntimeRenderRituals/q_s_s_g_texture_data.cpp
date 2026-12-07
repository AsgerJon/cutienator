//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGTextureData::~QSSGTextureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGTextureDataD1Ev(QSSGTextureData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>

//  QSSGTextureData::QSSGTextureData()
extern "C" Q_DECL_EXPORT
QSSGTextureData *ritual_ZN15QSSGTextureDataC1Ev() {
  return new QSSGTextureData();
}

//  QSSGTextureData::QSSGTextureData(const QSSGTextureData &other)
extern "C" Q_DECL_EXPORT
QSSGTextureData *ritual_ZN15QSSGTextureDataC1ERKS_(
    const QSSGTextureData *other) {
  return new QSSGTextureData(*other);
}

//  reads the data member void * QSSGTextureData::data
extern "C" Q_DECL_EXPORT
void *ritual_get_15QSSGTextureData4data(QSSGTextureData *self) {
  return self->data;
}

//  writes the data member void * QSSGTextureData::data
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGTextureData4data(QSSGTextureData *self, void *value) {
  self->data = value;
}

//  reads the data member quint32 QSSGTextureData::dataSizeInBytes
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QSSGTextureData15dataSizeInBytes(
    QSSGTextureData *self) {
  return self->dataSizeInBytes;
}

//  writes the data member quint32 QSSGTextureData::dataSizeInBytes
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGTextureData15dataSizeInBytes(
    QSSGTextureData *self,
    quint32 value) {
  self->dataSizeInBytes = value;
}

//  reads the data member QSSGRenderTextureFormat QSSGTextureData::format
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_get_15QSSGTextureData6format(
    QSSGTextureData *self) {
  return &self->format;
}

//  writes the data member QSSGRenderTextureFormat QSSGTextureData::format
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGTextureData6format(
    QSSGTextureData *self,
    const QSSGRenderTextureFormat *value) {
  self->format = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGTextureData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGTextureData() {
  return new QMetaType(QMetaType::fromType<QSSGTextureData>());
}
