//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/gltfimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/gltfimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 104, as local:gltfimporter.cpp:KEY_CHILDREN
#define KEY_CHILDREN                QLatin1String("children")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 111, as local:gltfimporter.cpp:KEY_MATRIX
#define KEY_MATRIX                  QLatin1String("matrix")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 113, as local:gltfimporter.cpp:KEY_NAME
#define KEY_NAME                    QLatin1String("name")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 118, as local:gltfimporter.cpp:KEY_ROTATION
#define KEY_ROTATION                QLatin1String("rotation")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 121, as local:gltfimporter.cpp:KEY_SCALE
#define KEY_SCALE                   QLatin1String("scale")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 125, as local:gltfimporter.cpp:KEY_TRANSLATION
#define KEY_TRANSLATION             QLatin1String("translation")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 280, as _ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Node::Node()
    : localTransform()
    , childNodeIndices()
    , name()
    , parentNodeIndex(-1)
    , cameraIndex(-1)
    , meshIndex(-1)
    , skinIndex(-1)
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 61, as local:gltfimporter.cpp:jsonArrayToSqt
namespace Qt3DAnimation::Animation {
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 73, as local:gltfimporter.cpp:jsonArrayToVector3D
namespace Qt3DAnimation::Animation {
namespace {
inline void jsonArrayToVector3D(const QJsonArray &jsonArray, QVector3D &v)
{
    Q_ASSERT(jsonArray.size() == 3);
    v.setX(static_cast<float>(jsonArray.at(0).toDouble()));
    v.setY(static_cast<float>(jsonArray.at(1).toDouble()));
    v.setZ(static_cast<float>(jsonArray.at(2).toDouble()));
}
}  // namespace
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 81, as local:gltfimporter.cpp:jsonArrayToQuaternion
namespace Qt3DAnimation::Animation {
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
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 102, as local:gltfimporter.cpp:KEY_CAMERA
#define KEY_CAMERA                  QLatin1String("camera")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 112, as local:gltfimporter.cpp:KEY_MESH
#define KEY_MESH                    QLatin1String("mesh")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 122, as local:gltfimporter.cpp:KEY_SKIN
#define KEY_SKIN                    QLatin1String("skin")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 291, as _ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::Node::Node(const QJsonObject &json)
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
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::Node::Node()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Node *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::Node();
}

//  Qt3DAnimation::Animation::GLTFImporter::Node::~Node()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4NodeD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/Qt3DCore>
#include <Qt3DCore/private/sqt_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::Node::Node(const
//      Qt3DAnimation::Animation::GLTFImporter::Node &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Node *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter4NodeC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::Node *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::Node(*other);
}

//  reads the data member Qt3DCore::Sqt
//      Qt3DAnimation::Animation::GLTFImporter::Node::localTransform
extern "C" Q_DECL_EXPORT
Qt3DCore::Sqt *ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node14localTransform(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  return &self->localTransform;
}

//  writes the data member Qt3DCore::Sqt
//      Qt3DAnimation::Animation::GLTFImporter::Node::localTransform
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node14localTransform(
    Qt3DAnimation::Animation::GLTFImporter::Node *self,
    const Qt3DCore::Sqt *value) {
  self->localTransform = *value;
}

//  reads the data member QList<qsizetype>
//      Qt3DAnimation::Animation::GLTFImporter::Node::childNodeIndices
extern "C" Q_DECL_EXPORT
QList<long long> *ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node16childNodeIndices(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  return &self->childNodeIndices;
}

//  writes the data member QList<qsizetype>
//      Qt3DAnimation::Animation::GLTFImporter::Node::childNodeIndices
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node16childNodeIndices(
    Qt3DAnimation::Animation::GLTFImporter::Node *self,
    const QList<long long> *value) {
  self->childNodeIndices = *value;
}

//  reads the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Node::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node4name(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::Node::name
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node4name(
    Qt3DAnimation::Animation::GLTFImporter::Node *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::parentNodeIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node15parentNodeIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  return self->parentNodeIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::parentNodeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node15parentNodeIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self,
    int value) {
  self->parentNodeIndex = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::cameraIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node11cameraIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  return self->cameraIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::cameraIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node11cameraIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self,
    int value) {
  self->cameraIndex = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::meshIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node9meshIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  return self->meshIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::meshIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node9meshIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self,
    int value) {
  self->meshIndex = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::skinIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter4Node9skinIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self) {
  return self->skinIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::Node::skinIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter4Node9skinIndex(
    Qt3DAnimation::Animation::GLTFImporter::Node *self,
    int value) {
  self->skinIndex = value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Node>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::Node> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__Node() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::Node>();
}

//  void QList<Qt3DAnimation::Animation::GLTFImporter::Node>::append(const
//      Qt3DAnimation::Animation::GLTFImporter::Node &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__Node(
    QList<Qt3DAnimation::Animation::GLTFImporter::Node> *self,
    const Qt3DAnimation::Animation::GLTFImporter::Node *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::GLTFImporter::Node>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__Node(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Node> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::Node
//      &QList<Qt3DAnimation::Animation::GLTFImporter::Node>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::Node *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__Node(
    const QList<Qt3DAnimation::Animation::GLTFImporter::Node> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::Node(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::Node>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__Node(
    QList<Qt3DAnimation::Animation::GLTFImporter::Node> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::Node, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_Node() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::Node>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::GLTFImporter::Node>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__Node() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::Node>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::Animation::GLTFImporter::Node>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__Node() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::Node>>());
}
