//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/gltfskeletonloader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/gltfskeletonloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/gltfskeletonloader_p.h>
#include <QtGui/qopengl.h>
#include <QtCore/qdir.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qjsonarray.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qversionnumber.h>
#include <Qt3DRender/private/renderlogging_p.h>
#include <Qt3DCore/private/qmath3d_p.h>
#include <Qt3DCore/private/qloadgltf_p.h>
#include <QtGui/qquaternion.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 75, as local:gltfskeletonloader.cpp:KEY_JOINTS
#define KEY_JOINTS                  QLatin1String("joints")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 76, as local:gltfskeletonloader.cpp:KEY_INVERSE_BIND_MATRICES
#define KEY_INVERSE_BIND_MATRICES   QLatin1String("inverseBindMatrices")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 79, as local:gltfskeletonloader.cpp:KEY_NAME
#define KEY_NAME                    QLatin1String("name")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 148, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::Skin::Skin()
    : inverseBindAccessorIndex(-1)
    , jointNodeIndices()
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 154, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::Skin::Skin(const QJsonObject &json)
    : name(json.value(KEY_NAME).toString())
    , inverseBindAccessorIndex(json.value(KEY_INVERSE_BIND_MATRICES).toInt())
{
    QJsonArray jointNodes = json.value(KEY_JOINTS).toArray();
    jointNodeIndices.reserve(jointNodes.size());
    for (const auto jointNodeValue : jointNodes)
        jointNodeIndices.push_back(jointNodeValue.toInt());
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::Skin *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1Ev() {
  return new Qt3DRender::Render::GLTFSkeletonLoader::Skin();
}

//  Qt3DRender::Render::GLTFSkeletonLoader::Skin::Skin(const QJsonObject
//      &json)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::Skin *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DRender::Render::GLTFSkeletonLoader::Skin(*json);
}

//  reads the data member QString
//      Qt3DRender::Render::GLTFSkeletonLoader::Skin::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Skin4name(
    Qt3DRender::Render::GLTFSkeletonLoader::Skin *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      Qt3DRender::Render::GLTFSkeletonLoader::Skin::name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Skin4name(
    Qt3DRender::Render::GLTFSkeletonLoader::Skin *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Skin::inverseBindAccessorInde
//      x
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Skin24inverseBindAccessorIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Skin *self) {
  return self->inverseBindAccessorIndex;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Skin::inverseBindAccessorInde
//      x
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Skin24inverseBindAccessorIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Skin *self,
    int value) {
  self->inverseBindAccessorIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::GLTFSkeletonLoader::Skin::~Skin()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4SkinD1Ev(
    Qt3DRender::Render::GLTFSkeletonLoader::Skin *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GLTFSkeletonLoader::Skin, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GLTFSkeletonLoader_Skin() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GLTFSkeletonLoader::Skin>());
}
