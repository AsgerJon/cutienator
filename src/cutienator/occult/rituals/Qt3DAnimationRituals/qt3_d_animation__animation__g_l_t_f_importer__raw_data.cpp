//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/gltfimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/gltfimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::GLTFImporter::RawData::RawData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::RawData *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7RawDataC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::RawData();
}

//  reads the data member const char *
//      Qt3DAnimation::Animation::GLTFImporter::RawData::data
extern "C" Q_DECL_EXPORT
const char *ritual_get_13Qt3DAnimation9Animation12GLTFImporter7RawData4data(
    Qt3DAnimation::Animation::GLTFImporter::RawData *self) {
  return self->data;
}

//  writes the data member const char *
//      Qt3DAnimation::Animation::GLTFImporter::RawData::data
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7RawData4data(
    Qt3DAnimation::Animation::GLTFImporter::RawData *self,
    const char *value) {
  self->data = value;
}

//  reads the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::RawData::byteLength
extern "C" Q_DECL_EXPORT
quint64 ritual_get_13Qt3DAnimation9Animation12GLTFImporter7RawData10byteLength(
    Qt3DAnimation::Animation::GLTFImporter::RawData *self) {
  return self->byteLength;
}

//  writes the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::RawData::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7RawData10byteLength(
    Qt3DAnimation::Animation::GLTFImporter::RawData *self,
    quint64 value) {
  self->byteLength = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DAnimation::Animation::GLTFImporter::RawData::~RawData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7RawDataD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::RawData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::RawData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_RawData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::RawData>());
}
