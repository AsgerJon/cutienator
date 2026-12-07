//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/gltfimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/gltfimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/gltfimporter_p.h>
#include <Qt3DCore/private/qloadgltf_p.h>
#include <Qt3DAnimation/private/animationlogging_p.h>
#include <Qt3DAnimation/private/fcurve_p.h>
#include <Qt3DAnimation/private/keyframe_p.h>
#include <QtGui/qopengl.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qvector2d.h>
#include <QtGui/qvector3d.h>
#include <QtGui/qvector4d.h>
#include <QtCore/qdir.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qversionnumber.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 103, as local:gltfimporter.cpp:KEY_CHANNELS
#define KEY_CHANNELS                QLatin1String("channels")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 108, as local:gltfimporter.cpp:KEY_INPUT
#define KEY_INPUT                   QLatin1String("input")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 109, as local:gltfimporter.cpp:KEY_INTERPOLATION
#define KEY_INTERPOLATION           QLatin1String("interpolation")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 113, as local:gltfimporter.cpp:KEY_NAME
#define KEY_NAME                    QLatin1String("name")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 114, as local:gltfimporter.cpp:KEY_NODE
#define KEY_NODE                    QLatin1String("node")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 116, as local:gltfimporter.cpp:KEY_OUTPUT
#define KEY_OUTPUT                  QLatin1String("output")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 117, as local:gltfimporter.cpp:KEY_PATH
#define KEY_PATH                    QLatin1String("path")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 119, as local:gltfimporter.cpp:KEY_SAMPLER
#define KEY_SAMPLER                 QLatin1String("sampler")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 120, as local:gltfimporter.cpp:KEY_SAMPLERS
#define KEY_SAMPLERS                QLatin1String("samplers")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 124, as local:gltfimporter.cpp:KEY_TARGET
#define KEY_TARGET                  QLatin1String("target")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 210, as _ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Channel::Channel(const QJsonObject &json)
    : samplerIndex(json.value(KEY_SAMPLER).toInt())
    , targetNodeIndex(-1)
    , targetProperty()
{
    const auto targetJson = json.value(KEY_TARGET).toObject();
    targetNodeIndex = targetJson.value(KEY_NODE).toInt();
    targetProperty = targetJson.value(KEY_PATH).toString();
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 227, as _ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Sampler::Sampler(const QJsonObject &json)
    : inputAccessorIndex(json.value(KEY_INPUT).toInt())
    , outputAccessorIndex(json.value(KEY_OUTPUT).toInt())
    , interpolationMode(Linear)
{
    const auto interpolation = json.value(KEY_INTERPOLATION).toString();
    if (interpolation == QLatin1String("LINEAR"))
        interpolationMode = Linear;
    else if (interpolation == QLatin1String("STEP"))
        interpolationMode = Step;
    else if (interpolation == QLatin1String("CATMULLROMSPLINE"))
        interpolationMode = CatmullRomSpline;
    else if (interpolation == QLatin1String("CUBICSPLINE"))
        interpolationMode = CubicSpline;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 255, as _ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Animation::Animation()
    : name()
    , channels()
    , samplers()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 262, as _ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Animation::Animation(const QJsonObject &json)
    : name(json.value(KEY_NAME).toString())
{
    QJsonArray channelsArray = json.value(KEY_CHANNELS).toArray();
    channels.reserve(channelsArray.size());
    for (const auto channelValue : channelsArray) {
        Channel channel(channelValue.toObject());
        channels.push_back(channel);
    }

    QJsonArray samplersArray = json.value(KEY_SAMPLERS).toArray();
    samplers.reserve(samplersArray.size());
    for (const auto samplerValue : samplersArray) {
        Sampler sampler(samplerValue.toObject());
        samplers.push_back(sampler);
    }
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::Animation::Animation()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Animation *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::Animation();
}

//  Qt3DAnimation::Animation::GLTFImporter::Animation::Animation(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Animation *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DAnimation::Animation::GLTFImporter::Animation(*json);
}

//  Qt3DAnimation::Animation::GLTFImporter::Animation::~Animation()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::Animation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::Animation::Animation(const
//      Qt3DAnimation::Animation::GLTFImporter::Animation &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Animation *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter9AnimationC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::Animation *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::Animation(*other);
}

//  reads the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Animation::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation12GLTFImporter9Animation4name(
    Qt3DAnimation::Animation::GLTFImporter::Animation *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Animation::name
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter9Animation4name(
    Qt3DAnimation::Animation::GLTFImporter::Animation *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QList<Channel>
//      Qt3DAnimation::Animation::GLTFImporter::Animation::channels
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::Channel> *ritual_get_13Qt3DAnimation9Animation12GLTFImporter9Animation8channels(
    Qt3DAnimation::Animation::GLTFImporter::Animation *self) {
  return &self->channels;
}

//  writes the data member QList<Channel>
//      Qt3DAnimation::Animation::GLTFImporter::Animation::channels
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter9Animation8channels(
    Qt3DAnimation::Animation::GLTFImporter::Animation *self,
    const QList<Qt3DAnimation::Animation::GLTFImporter::Channel> *value) {
  self->channels = *value;
}

//  reads the data member QList<Sampler>
//      Qt3DAnimation::Animation::GLTFImporter::Animation::samplers
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::Sampler> *ritual_get_13Qt3DAnimation9Animation12GLTFImporter9Animation8samplers(
    Qt3DAnimation::Animation::GLTFImporter::Animation *self) {
  return &self->samplers;
}

//  writes the data member QList<Sampler>
//      Qt3DAnimation::Animation::GLTFImporter::Animation::samplers
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter9Animation8samplers(
    Qt3DAnimation::Animation::GLTFImporter::Animation *self,
    const QList<Qt3DAnimation::Animation::GLTFImporter::Sampler> *value) {
  self->samplers = *value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Animation>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::Animation> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Animation() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::Animation>();
}

//  void
//      QList<Qt3DAnimation::Animation::GLTFImporter::Animation>::append(cons
//      t Qt3DAnimation::Animation::GLTFImporter::Animation &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Animation(
    QList<Qt3DAnimation::Animation::GLTFImporter::Animation> *self,
    const Qt3DAnimation::Animation::GLTFImporter::Animation *element) {
  self->append(*element);
}

//  qsizetype
//      QList<Qt3DAnimation::Animation::GLTFImporter::Animation>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Animation(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Animation> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::Animation
//      &QList<Qt3DAnimation::Animation::GLTFImporter::Animation>::at(qsizety
//      pe i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Animation *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Animation(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Animation> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::Animation(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Animation>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Animation(
    QList<Qt3DAnimation::Animation::GLTFImporter::Animation> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::Animation, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_Animation() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::Animation>());
}

//  the QMetaType of
//      QList<Qt3DAnimation::Animation::GLTFImporter::Animation>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__Animation() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::Animation>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::GLTFImporter::Animation>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__Animation() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::Animation>>());
}
