//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/gltfimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/gltfimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::~Animat
//      ionNameAndChannels()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannelsD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <Qt3DAnimation/private/fcurve_p.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::Animati
//      onNameAndChannels()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannelsC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels();
}

//  Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::Animati
//      onNameAndChannels(const
//      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannelsC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels(
      *other);
}

//  reads the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::nam
//      e
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannels4name(
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels::nam
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannels4name(
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QVector<Qt3DAnimation::Animation::Channel> Qt3DAnim
//      ation::Animation::GLTFImporter::AnimationNameAndChannels::channels
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::Channel> *ritual_get_13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannels8channels(
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *self) {
  return &self->channels;
}

//  writes the data member QVector<Qt3DAnimation::Animation::Channel> Qt3DAni
//      mation::Animation::GLTFImporter::AnimationNameAndChannels::channels
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter24AnimationNameAndChannels8channels(
    Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels *self,
    const QList<Qt3DAnimation::Animation::Channel> *value) {
  self->channels = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_AnimationNameAndChannels() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::AnimationNameAndChannels>());
}
