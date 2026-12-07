//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/gltfskeletonloader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/gltfskeletonloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/sqt_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 28, as local:gltfskeletonloader.cpp:jsonArrayToSqt
namespace {
inline void jsonArrayToSqt(const QJsonArray &jsonArray, Qt3DCore::Sqt &sqt)
{
    Q_ASSERT(jsonArray.size() == 16);
    QMatrix4x4 m;
    float *data = m.data();
    int i = 0;
    for (const auto element : jsonArray)
        *(data + i++) = static_cast<float>(element.toDouble());

    decomposeQMatrix4x4(m, sqt);
}
}  // namespace

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 40, as local:gltfskeletonloader.cpp:jsonArrayToVector3D
namespace {
inline void jsonArrayToVector3D(const QJsonArray &jsonArray, QVector3D &v)
{
    Q_ASSERT(jsonArray.size() == 3);
    v.setX(static_cast<float>(jsonArray.at(0).toDouble()));
    v.setY(static_cast<float>(jsonArray.at(1).toDouble()));
    v.setZ(static_cast<float>(jsonArray.at(2).toDouble()));
}
}  // namespace

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 48, as local:gltfskeletonloader.cpp:jsonArrayToQuaternion
namespace {
inline void jsonArrayToQuaternion(const QJsonArray &jsonArray, QQuaternion &q)
{
    Q_ASSERT(jsonArray.size() == 4);
    q.setX(static_cast<float>(jsonArray.at(0).toDouble()));
    q.setY(static_cast<float>(jsonArray.at(1).toDouble()));
    q.setZ(static_cast<float>(jsonArray.at(2).toDouble()));
    q.setScalar(static_cast<float>(jsonArray.at(3).toDouble()));
}
}  // namespace

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 71, as local:gltfskeletonloader.cpp:KEY_CAMERA
#define KEY_CAMERA                  QLatin1String("camera")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 72, as local:gltfskeletonloader.cpp:KEY_CHILDREN
#define KEY_CHILDREN                QLatin1String("children")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 77, as local:gltfskeletonloader.cpp:KEY_MATRIX
#define KEY_MATRIX                  QLatin1String("matrix")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 78, as local:gltfskeletonloader.cpp:KEY_MESH
#define KEY_MESH                    QLatin1String("mesh")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 79, as local:gltfskeletonloader.cpp:KEY_NAME
#define KEY_NAME                    QLatin1String("name")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 81, as local:gltfskeletonloader.cpp:KEY_ROTATION
#define KEY_ROTATION                QLatin1String("rotation")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 82, as local:gltfskeletonloader.cpp:KEY_SCALE
#define KEY_SCALE                   QLatin1String("scale")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 83, as local:gltfskeletonloader.cpp:KEY_SKIN
#define KEY_SKIN                    QLatin1String("skin")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 86, as local:gltfskeletonloader.cpp:KEY_TRANSLATION
#define KEY_TRANSLATION             QLatin1String("translation")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 164, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::Node::Node()
    : localTransform()
    , childNodeIndices()
    , name()
    , parentNodeIndex(-1)
    , cameraIndex(-1)
    , meshIndex(-1)
    , skinIndex(-1)
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 175, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::Node::Node(const QJsonObject &json)
    : localTransform()
    , childNodeIndices()
    , name(json.value(KEY_NAME).toString())
    , parentNodeIndex(-1)
    , cameraIndex(-1)
    , meshIndex(-1)
    , skinIndex(-1)
{
    // Child nodes - we setup the parent links in a later pass
    QJsonArray childNodes = json.value(KEY_CHILDREN).toArray();
    childNodeIndices.reserve(childNodes.size());
    for (const auto childNodeValue : childNodes)
        childNodeIndices.push_back(childNodeValue.toInt());

    // Local transform - matrix or scale, rotation, translation
    const auto matrixValue = json.value(KEY_MATRIX);
    if (!matrixValue.isUndefined()) {
        jsonArrayToSqt(matrixValue.toArray(), localTransform);
    } else {
        const auto scaleValue = json.value(KEY_SCALE);
        const auto rotationValue = json.value(KEY_ROTATION);
        const auto translationValue = json.value(KEY_TRANSLATION);

        if (!scaleValue.isUndefined())
            jsonArrayToVector3D(scaleValue.toArray(), localTransform.scale);

        if (!rotationValue.isUndefined())
            jsonArrayToQuaternion(json.value(KEY_ROTATION).toArray(), localTransform.rotation);

        if (!translationValue.isUndefined())
            jsonArrayToVector3D(json.value(KEY_TRANSLATION).toArray(), localTransform.translation);
    }

    // Referenced objects
    const auto cameraValue = json.value(KEY_CAMERA);
    if (!cameraValue.isUndefined())
        cameraIndex = cameraValue.toInt();

    const auto meshValue = json.value(KEY_MESH);
    if (!meshValue.isUndefined())
        meshIndex = meshValue.toInt();

    const auto skinValue = json.value(KEY_SKIN);
    if (!skinValue.isUndefined())
        skinIndex = skinValue.toInt();
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::GLTFSkeletonLoader::Node::Node()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::Node *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1Ev() {
  return new Qt3DRender::Render::GLTFSkeletonLoader::Node();
}

//  Qt3DRender::Render::GLTFSkeletonLoader::Node::Node(const QJsonObject
//      &json)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::Node *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DRender::Render::GLTFSkeletonLoader::Node(*json);
}

//  reads the data member Qt3DCore::Sqt
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::localTransform
extern "C" Q_DECL_EXPORT
Qt3DCore::Sqt *ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node14localTransform(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self) {
  return &self->localTransform;
}

//  writes the data member Qt3DCore::Sqt
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::localTransform
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node14localTransform(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self,
    const Qt3DCore::Sqt *value) {
  self->localTransform = *value;
}

//  reads the data member QString
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node4name(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node4name(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::parentNodeIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node15parentNodeIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self) {
  return self->parentNodeIndex;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::parentNodeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node15parentNodeIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self,
    int value) {
  self->parentNodeIndex = value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::cameraIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node11cameraIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self) {
  return self->cameraIndex;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::cameraIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node11cameraIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self,
    int value) {
  self->cameraIndex = value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::meshIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node9meshIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self) {
  return self->meshIndex;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::meshIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node9meshIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self,
    int value) {
  self->meshIndex = value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::skinIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader4Node9skinIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self) {
  return self->skinIndex;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::Node::skinIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader4Node9skinIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self,
    int value) {
  self->skinIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::GLTFSkeletonLoader::Node::~Node()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader4NodeD1Ev(
    Qt3DRender::Render::GLTFSkeletonLoader::Node *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GLTFSkeletonLoader::Node, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GLTFSkeletonLoader_Node() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GLTFSkeletonLoader::Node>());
}
