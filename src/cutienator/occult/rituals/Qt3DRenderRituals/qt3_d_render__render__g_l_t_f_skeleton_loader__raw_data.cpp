//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/gltfskeletonloader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/gltfskeletonloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::GLTFSkeletonLoader::RawData::RawData()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::RawData *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader7RawDataC1Ev() {
  return new Qt3DRender::Render::GLTFSkeletonLoader::RawData();
}

//  reads the data member const char *
//      Qt3DRender::Render::GLTFSkeletonLoader::RawData::data
extern "C" Q_DECL_EXPORT
const char *ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader7RawData4data(
    Qt3DRender::Render::GLTFSkeletonLoader::RawData *self) {
  return self->data;
}

//  writes the data member const char *
//      Qt3DRender::Render::GLTFSkeletonLoader::RawData::data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader7RawData4data(
    Qt3DRender::Render::GLTFSkeletonLoader::RawData *self,
    const char *value) {
  self->data = value;
}

//  reads the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::RawData::byteLength
extern "C" Q_DECL_EXPORT
quint64 ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader7RawData10byteLength(
    Qt3DRender::Render::GLTFSkeletonLoader::RawData *self) {
  return self->byteLength;
}

//  writes the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::RawData::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader7RawData10byteLength(
    Qt3DRender::Render::GLTFSkeletonLoader::RawData *self,
    quint64 value) {
  self->byteLength = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::GLTFSkeletonLoader::RawData::~RawData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader7RawDataD1Ev(
    Qt3DRender::Render::GLTFSkeletonLoader::RawData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GLTFSkeletonLoader::RawData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GLTFSkeletonLoader_RawData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GLTFSkeletonLoader::RawData>());
}
