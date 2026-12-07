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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 114, as local:gltfimporter.cpp:KEY_NODE
#define KEY_NODE                    QLatin1String("node")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 117, as local:gltfimporter.cpp:KEY_PATH
#define KEY_PATH                    QLatin1String("path")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 119, as local:gltfimporter.cpp:KEY_SAMPLER
#define KEY_SAMPLER                 QLatin1String("sampler")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 124, as local:gltfimporter.cpp:KEY_TARGET
#define KEY_TARGET                  QLatin1String("target")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 203, as _ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Channel::Channel()
    : samplerIndex(-1)
    , targetNodeIndex(-1)
    , targetProperty()
{
}
}  // namespace Qt3DAnimation::Animation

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
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::Channel::Channel()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Channel *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::Channel();
}

//  Qt3DAnimation::Animation::GLTFImporter::Channel::Channel(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Channel *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DAnimation::Animation::GLTFImporter::Channel(*json);
}

//  Qt3DAnimation::Animation::GLTFImporter::Channel::~Channel()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::Channel *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::Channel::Channel(const
//      Qt3DAnimation::Animation::GLTFImporter::Channel &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Channel *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7ChannelC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::Channel *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::Channel(*other);
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Channel::samplerIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Channel12samplerIndex(
    Qt3DAnimation::Animation::GLTFImporter::Channel *self) {
  return self->samplerIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Channel::samplerIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Channel12samplerIndex(
    Qt3DAnimation::Animation::GLTFImporter::Channel *self,
    int value) {
  self->samplerIndex = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Channel::targetNodeIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Channel15targetNodeIndex(
    Qt3DAnimation::Animation::GLTFImporter::Channel *self) {
  return self->targetNodeIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Channel::targetNodeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Channel15targetNodeIndex(
    Qt3DAnimation::Animation::GLTFImporter::Channel *self,
    int value) {
  self->targetNodeIndex = value;
}

//  reads the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Channel::targetProperty
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Channel14targetProperty(
    Qt3DAnimation::Animation::GLTFImporter::Channel *self) {
  return new QString(self->targetProperty);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Channel::targetProperty
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Channel14targetProperty(
    Qt3DAnimation::Animation::GLTFImporter::Channel *self,
    const QString *value) {
  self->targetProperty = *value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Channel>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::Channel> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Channel() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::Channel>();
}

//  void QList<Qt3DAnimation::Animation::GLTFImporter::Channel>::append(const
//      Qt3DAnimation::Animation::GLTFImporter::Channel &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Channel(
    QList<Qt3DAnimation::Animation::GLTFImporter::Channel> *self,
    const Qt3DAnimation::Animation::GLTFImporter::Channel *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::GLTFImporter::Channel>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Channel(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Channel> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::Channel
//      &QList<Qt3DAnimation::Animation::GLTFImporter::Channel>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Channel *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Channel(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Channel> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::Channel(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Channel>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Channel(
    QList<Qt3DAnimation::Animation::GLTFImporter::Channel> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::Channel, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_Channel() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::Channel>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::GLTFImporter::Channel>,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__Channel() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::Channel>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::GLTFImporter::Channel>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__Channel() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::Channel>>());
}
