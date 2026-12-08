//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiSamplerDescription::~QSSGRhiSamplerDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGRhiSamplerDescriptionD1Ev(
    QSSGRhiSamplerDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiSamplerDescription::QSSGRhiSamplerDescription()
extern "C" Q_DECL_EXPORT
QSSGRhiSamplerDescription *ritual_ZN25QSSGRhiSamplerDescriptionC1Ev() {
  return new QSSGRhiSamplerDescription();
}

//  QSSGRhiSamplerDescription::QSSGRhiSamplerDescription(const
//      QSSGRhiSamplerDescription &other)
extern "C" Q_DECL_EXPORT
QSSGRhiSamplerDescription *ritual_ZN25QSSGRhiSamplerDescriptionC1ERKS_(
    const QSSGRhiSamplerDescription *other) {
  return new QSSGRhiSamplerDescription(*other);
}

//  reads the data member QRhiSampler::Filter
//      QSSGRhiSamplerDescription::minFilter
extern "C" Q_DECL_EXPORT
QRhiSampler::Filter ritual_get_25QSSGRhiSamplerDescription9minFilter(
    QSSGRhiSamplerDescription *self) {
  return self->minFilter;
}

//  writes the data member QRhiSampler::Filter
//      QSSGRhiSamplerDescription::minFilter
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiSamplerDescription9minFilter(
    QSSGRhiSamplerDescription *self,
    QRhiSampler::Filter value) {
  self->minFilter = value;
}

//  reads the data member QRhiSampler::Filter
//      QSSGRhiSamplerDescription::magFilter
extern "C" Q_DECL_EXPORT
QRhiSampler::Filter ritual_get_25QSSGRhiSamplerDescription9magFilter(
    QSSGRhiSamplerDescription *self) {
  return self->magFilter;
}

//  writes the data member QRhiSampler::Filter
//      QSSGRhiSamplerDescription::magFilter
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiSamplerDescription9magFilter(
    QSSGRhiSamplerDescription *self,
    QRhiSampler::Filter value) {
  self->magFilter = value;
}

//  reads the data member QRhiSampler::Filter
//      QSSGRhiSamplerDescription::mipmap
extern "C" Q_DECL_EXPORT
QRhiSampler::Filter ritual_get_25QSSGRhiSamplerDescription6mipmap(
    QSSGRhiSamplerDescription *self) {
  return self->mipmap;
}

//  writes the data member QRhiSampler::Filter
//      QSSGRhiSamplerDescription::mipmap
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiSamplerDescription6mipmap(
    QSSGRhiSamplerDescription *self,
    QRhiSampler::Filter value) {
  self->mipmap = value;
}

//  reads the data member QRhiSampler::AddressMode
//      QSSGRhiSamplerDescription::hTiling
extern "C" Q_DECL_EXPORT
QRhiSampler::AddressMode ritual_get_25QSSGRhiSamplerDescription7hTiling(
    QSSGRhiSamplerDescription *self) {
  return self->hTiling;
}

//  writes the data member QRhiSampler::AddressMode
//      QSSGRhiSamplerDescription::hTiling
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiSamplerDescription7hTiling(
    QSSGRhiSamplerDescription *self,
    QRhiSampler::AddressMode value) {
  self->hTiling = value;
}

//  reads the data member QRhiSampler::AddressMode
//      QSSGRhiSamplerDescription::vTiling
extern "C" Q_DECL_EXPORT
QRhiSampler::AddressMode ritual_get_25QSSGRhiSamplerDescription7vTiling(
    QSSGRhiSamplerDescription *self) {
  return self->vTiling;
}

//  writes the data member QRhiSampler::AddressMode
//      QSSGRhiSamplerDescription::vTiling
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiSamplerDescription7vTiling(
    QSSGRhiSamplerDescription *self,
    QRhiSampler::AddressMode value) {
  self->vTiling = value;
}

//  reads the data member QRhiSampler::AddressMode
//      QSSGRhiSamplerDescription::zTiling
extern "C" Q_DECL_EXPORT
QRhiSampler::AddressMode ritual_get_25QSSGRhiSamplerDescription7zTiling(
    QSSGRhiSamplerDescription *self) {
  return self->zTiling;
}

//  writes the data member QRhiSampler::AddressMode
//      QSSGRhiSamplerDescription::zTiling
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRhiSamplerDescription7zTiling(
    QSSGRhiSamplerDescription *self,
    QRhiSampler::AddressMode value) {
  self->zTiling = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiSamplerDescription, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiSamplerDescription() {
  return new QMetaType(QMetaType::fromType<QSSGRhiSamplerDescription>());
}
