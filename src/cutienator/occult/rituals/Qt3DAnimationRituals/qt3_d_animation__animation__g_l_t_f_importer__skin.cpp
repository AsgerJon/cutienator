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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 107, as local:gltfimporter.cpp:KEY_JOINTS
#define KEY_JOINTS                  QLatin1String("joints")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 110, as local:gltfimporter.cpp:KEY_INVERSE_BIND_MATRICES
#define KEY_INVERSE_BIND_MATRICES   QLatin1String("inverseBindMatrices")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 113, as local:gltfimporter.cpp:KEY_NAME
#define KEY_NAME                    QLatin1String("name")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 187, as _ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Skin::Skin()
    : inverseBindAccessorIndex(-1)
    , jointNodeIndices()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 193, as _ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Skin::Skin(const QJsonObject &json)
    : name(json.value(KEY_NAME).toString())
    , inverseBindAccessorIndex(json.value(KEY_INVERSE_BIND_MATRICES).toInt())
{
    QJsonArray jointNodes = json.value(KEY_JOINTS).toArray();
    jointNodeIndices.reserve(jointNodes.size());
    for (const auto jointNodeValue : jointNodes)
        jointNodeIndices.push_back(jointNodeValue.toInt());
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::Skin::Skin()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Skin *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::Skin();
}

//  Qt3DAnimation::Animation::GLTFImporter::Skin::Skin(const QJsonObject
//      &json)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Skin *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DAnimation::Animation::GLTFImporter::Skin(*json);
}

//  Qt3DAnimation::Animation::GLTFImporter::Skin::~Skin()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::Skin *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::Skin::Skin(const
//      Qt3DAnimation::Animation::GLTFImporter::Skin &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Skin *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4SkinC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::Skin *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::Skin(*other);
}

//  reads the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Skin::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Skin4name(
    Qt3DAnimation::Animation::GLTFImporter::Skin *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Skin::name
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Skin4name(
    Qt3DAnimation::Animation::GLTFImporter::Skin *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Skin::inverseBindAccessorInde
//      x
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Skin24inverseBindAccessorIndex(
    Qt3DAnimation::Animation::GLTFImporter::Skin *self) {
  return self->inverseBindAccessorIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Skin::inverseBindAccessorInde
//      x
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Skin24inverseBindAccessorIndex(
    Qt3DAnimation::Animation::GLTFImporter::Skin *self,
    int value) {
  self->inverseBindAccessorIndex = value;
}

//  reads the data member QList<qsizetype>
//      Qt3DAnimation::Animation::GLTFImporter::Skin::jointNodeIndices
extern "C" Q_DECL_EXPORT
QList<long long> *ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Skin16jointNodeIndices(
    Qt3DAnimation::Animation::GLTFImporter::Skin *self) {
  return &self->jointNodeIndices;
}

//  writes the data member QList<qsizetype>
//      Qt3DAnimation::Animation::GLTFImporter::Skin::jointNodeIndices
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Skin16jointNodeIndices(
    Qt3DAnimation::Animation::GLTFImporter::Skin *self,
    const QList<long long> *value) {
  self->jointNodeIndices = *value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Skin>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::Skin> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Skin() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::Skin>();
}

//  void QList<Qt3DAnimation::Animation::GLTFImporter::Skin>::append(const
//      Qt3DAnimation::Animation::GLTFImporter::Skin &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Skin(
    QList<Qt3DAnimation::Animation::GLTFImporter::Skin> *self,
    const Qt3DAnimation::Animation::GLTFImporter::Skin *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::GLTFImporter::Skin>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Skin(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Skin> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::Skin
//      &QList<Qt3DAnimation::Animation::GLTFImporter::Skin>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Skin *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Skin(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Skin> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::Skin(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Skin>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Skin(
    QList<Qt3DAnimation::Animation::GLTFImporter::Skin> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::Skin, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_Skin() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::Skin>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::GLTFImporter::Skin>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__Skin() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::Skin>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::Animation::GLTFImporter::Skin>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__Skin() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::Skin>>());
}
