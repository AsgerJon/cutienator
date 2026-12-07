//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>

//  QSSGSceneDesc::TextureData::TextureData(const QByteArray &textureData,
//      QSize size, const QByteArray &format, quint8 flags, QByteArray name)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::TextureData *ritual_ZN13QSSGSceneDesc11TextureDataC1ERK10QByteArray5QSizeS3_hS1_(
    const QByteArray *textureData,
    const QSize *size,
    const QByteArray *format,
    quint8 flags,
    const QByteArray *name) {
  return new QSSGSceneDesc::TextureData(
      *textureData,
      *size,
      *format,
      flags,
      *name);
}

//  QSSGSceneDesc::TextureData::~TextureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc11TextureDataD1Ev(
    QSSGSceneDesc::TextureData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSceneDesc::TextureData::TextureData(const QSSGSceneDesc::TextureData
//      &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::TextureData *ritual_ZN13QSSGSceneDesc11TextureDataC1ERKS0_(
    const QSSGSceneDesc::TextureData *other) {
  return new QSSGSceneDesc::TextureData(*other);
}

//  reads the data member QByteArray QSSGSceneDesc::TextureData::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QSSGSceneDesc11TextureData4data(
    QSSGSceneDesc::TextureData *self) {
  return &self->data;
}

//  writes the data member QByteArray QSSGSceneDesc::TextureData::data
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc11TextureData4data(
    QSSGSceneDesc::TextureData *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QSize QSSGSceneDesc::TextureData::sz
extern "C" Q_DECL_EXPORT
QSize *ritual_get_13QSSGSceneDesc11TextureData2sz(
    QSSGSceneDesc::TextureData *self) {
  return &self->sz;
}

//  writes the data member QSize QSSGSceneDesc::TextureData::sz
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc11TextureData2sz(
    QSSGSceneDesc::TextureData *self,
    const QSize *value) {
  self->sz = *value;
}

//  reads the data member QByteArray QSSGSceneDesc::TextureData::fmt
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QSSGSceneDesc11TextureData3fmt(
    QSSGSceneDesc::TextureData *self) {
  return &self->fmt;
}

//  writes the data member QByteArray QSSGSceneDesc::TextureData::fmt
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc11TextureData3fmt(
    QSSGSceneDesc::TextureData *self,
    const QByteArray *value) {
  self->fmt = *value;
}

//  reads the data member quint8 QSSGSceneDesc::TextureData::flgs
extern "C" Q_DECL_EXPORT
quint8 ritual_get_13QSSGSceneDesc11TextureData4flgs(
    QSSGSceneDesc::TextureData *self) {
  return self->flgs;
}

//  writes the data member quint8 QSSGSceneDesc::TextureData::flgs
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc11TextureData4flgs(
    QSSGSceneDesc::TextureData *self,
    quint8 value) {
  self->flgs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::TextureData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_TextureData() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::TextureData>());
}
