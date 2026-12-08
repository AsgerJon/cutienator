//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/gltfimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/gltfimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
#include <QtCore/qstring.h>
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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 108, as local:gltfimporter.cpp:KEY_INPUT
#define KEY_INPUT                   QLatin1String("input")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 109, as local:gltfimporter.cpp:KEY_INTERPOLATION
#define KEY_INTERPOLATION           QLatin1String("interpolation")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 116, as local:gltfimporter.cpp:KEY_OUTPUT
#define KEY_OUTPUT                  QLatin1String("output")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 220, as _ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Sampler::Sampler()
    : inputAccessorIndex(-1)
    , outputAccessorIndex(-1)
    , interpolationMode(Linear)
{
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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 243, as _ZNK13Qt3DAnimation9Animation12GLTFImporter7Sampler23interpolationModeStringEv
namespace Qt3DAnimation::Animation {
inline QString GLTFImporter::Sampler::interpolationModeString() const
{
    switch (interpolationMode) {
    case Linear: return QLatin1String("LINEAR");
    case Step: return QLatin1String("STEP");
    case CatmullRomSpline: return QLatin1String("CATMULLROMSPLINE");
    case CubicSpline: return QLatin1String("CUBICSPLINE");
    }

    return QLatin1String("Unknown");
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Sampler *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::Sampler();
}

//  Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Sampler *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DAnimation::Animation::GLTFImporter::Sampler(*json);
}

//  QString Qt3DAnimation::Animation::GLTFImporter::Sampler::interpolationMod
//      eString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation9Animation12GLTFImporter7Sampler23interpolationModeStringEv(
    const Qt3DAnimation::Animation::GLTFImporter::Sampler *self) {
  return new QString(self->interpolationModeString());
}

//  Qt3DAnimation::Animation::GLTFImporter::Sampler::~Sampler()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::Sampler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::Sampler::Sampler(const
//      Qt3DAnimation::Animation::GLTFImporter::Sampler &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Sampler *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter7SamplerC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::Sampler *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::Sampler(*other);
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Sampler::inputAccessorIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Sampler18inputAccessorIndex(
    Qt3DAnimation::Animation::GLTFImporter::Sampler *self) {
  return self->inputAccessorIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Sampler::inputAccessorIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Sampler18inputAccessorIndex(
    Qt3DAnimation::Animation::GLTFImporter::Sampler *self,
    int value) {
  self->inputAccessorIndex = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Sampler::outputAccessorIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Sampler19outputAccessorIndex(
    Qt3DAnimation::Animation::GLTFImporter::Sampler *self) {
  return self->outputAccessorIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Sampler::outputAccessorIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Sampler19outputAccessorIndex(
    Qt3DAnimation::Animation::GLTFImporter::Sampler *self,
    int value) {
  self->outputAccessorIndex = value;
}

//  reads the data member InterpolationMode
//      Qt3DAnimation::Animation::GLTFImporter::Sampler::interpolationMode
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Sampler::InterpolationMode ritual_get_13Qt3DAnimation9Animation12GLTFImporter7Sampler17interpolationMode(
    Qt3DAnimation::Animation::GLTFImporter::Sampler *self) {
  return self->interpolationMode;
}

//  writes the data member InterpolationMode
//      Qt3DAnimation::Animation::GLTFImporter::Sampler::interpolationMode
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter7Sampler17interpolationMode(
    Qt3DAnimation::Animation::GLTFImporter::Sampler *self,
    Qt3DAnimation::Animation::GLTFImporter::Sampler::InterpolationMode value) {
  self->interpolationMode = value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::Sampler> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Sampler() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>();
}

//  void QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>::append(const
//      Qt3DAnimation::Animation::GLTFImporter::Sampler &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Sampler(
    QList<Qt3DAnimation::Animation::GLTFImporter::Sampler> *self,
    const Qt3DAnimation::Animation::GLTFImporter::Sampler *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Sampler(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Sampler> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::Sampler
//      &QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Sampler *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Sampler(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Sampler> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::Sampler(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Sampler(
    QList<Qt3DAnimation::Animation::GLTFImporter::Sampler> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::Sampler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_Sampler() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::Sampler>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__Sampler() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__Sampler() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::Sampler>>());
}
