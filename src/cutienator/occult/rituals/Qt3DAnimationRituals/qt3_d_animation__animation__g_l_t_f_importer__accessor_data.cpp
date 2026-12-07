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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 97, as local:gltfimporter.cpp:KEY_BUFFER_VIEW
#define KEY_BUFFER_VIEW             QLatin1String("bufferView")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 100, as local:gltfimporter.cpp:KEY_BYTE_OFFSET
#define KEY_BYTE_OFFSET             QLatin1String("byteOffset")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 101, as local:gltfimporter.cpp:KEY_BYTE_STRIDE
#define KEY_BYTE_STRIDE             QLatin1String("byteStride")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 105, as local:gltfimporter.cpp:KEY_COMPONENT_TYPE
#define KEY_COMPONENT_TYPE          QLatin1String("componentType")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 106, as local:gltfimporter.cpp:KEY_COUNT
#define KEY_COUNT                   QLatin1String("count")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 126, as local:gltfimporter.cpp:KEY_TYPE
#define KEY_TYPE                    QLatin1String("type")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 339, as _ZN13Qt3DAnimation9Animation12GLTFImporter20accessorTypeFromJSONEi
namespace Qt3DAnimation::Animation {
inline Qt3DCore::QAttribute::VertexBaseType GLTFImporter::accessorTypeFromJSON(int componentType)
{
    if (componentType == GL_BYTE)
        return Qt3DCore::QAttribute::Byte;
    else if (componentType == GL_UNSIGNED_BYTE)
        return Qt3DCore::QAttribute::UnsignedByte;
    else if (componentType == GL_SHORT)
        return Qt3DCore::QAttribute::Short;
    else if (componentType == GL_UNSIGNED_SHORT)
        return Qt3DCore::QAttribute::UnsignedShort;
    else if (componentType == GL_UNSIGNED_INT)
        return Qt3DCore::QAttribute::UnsignedInt;
    else if (componentType == GL_FLOAT)
        return Qt3DCore::QAttribute::Float;

    // There shouldn't be an invalid case here
    qWarning("unsupported accessor type %d", componentType);
    return Qt3DCore::QAttribute::Float;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 380, as _ZN13Qt3DAnimation9Animation12GLTFImporter24accessorDataSizeFromJsonERK7QString
namespace Qt3DAnimation::Animation {
inline uint GLTFImporter::accessorDataSizeFromJson(const QString &type)
{
    QString typeName = type.toUpper();
    if (typeName == QLatin1String("SCALAR"))
        return 1;
    if (typeName == QLatin1String("VEC2"))
        return 2;
    if (typeName == QLatin1String("VEC3"))
        return 3;
    if (typeName == QLatin1String("VEC4"))
        return 4;
    if (typeName == QLatin1String("MAT2"))
        return 4;
    if (typeName == QLatin1String("MAT3"))
        return 9;
    if (typeName == QLatin1String("MAT4"))
        return 16;

    return 0;
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 162, as _ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::AccessorData::AccessorData()
    : type(Qt3DCore::QAttribute::Float)
    , dataSize(0)
    , count(0)
    , byteOffset(0)
    , byteStride(0)
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 171, as _ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::AccessorData::AccessorData(const QJsonObject &json)
    : bufferViewIndex(json.value(KEY_BUFFER_VIEW).toInt(-1))
    , type(accessorTypeFromJSON(json.value(KEY_COMPONENT_TYPE).toInt()))
    , dataSize(accessorDataSizeFromJson(json.value(KEY_TYPE).toString()))
    , count(json.value(KEY_COUNT).toInt())
    , byteOffset(0)
    , byteStride(0)
{
    const auto byteOffsetValue = json.value(KEY_BYTE_OFFSET);
    if (!byteOffsetValue.isUndefined())
        byteOffset = byteOffsetValue.toInt();
    const auto byteStrideValue = json.value(KEY_BYTE_STRIDE);
    if (!byteStrideValue.isUndefined())
        byteStride = byteStrideValue.toInt();
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::AccessorData::AccessorData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::AccessorData *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::AccessorData();
}

//  Qt3DAnimation::Animation::GLTFImporter::AccessorData::AccessorData(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::AccessorData *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DAnimation::Animation::GLTFImporter::AccessorData(*json);
}

//  Qt3DAnimation::Animation::GLTFImporter::AccessorData::~AccessorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::AccessorData::AccessorData(const
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::AccessorData *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter12AccessorDataC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::AccessorData *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::AccessorData(*other);
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::bufferViewIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData15bufferViewIndex(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self) {
  return self->bufferViewIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::bufferViewIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData15bufferViewIndex(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self,
    int value) {
  self->bufferViewIndex = value;
}

//  reads the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::type
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::VertexBaseType ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData4type(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self) {
  return self->type;
}

//  writes the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::type
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData4type(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self,
    Qt3DCore::QAttribute::VertexBaseType value) {
  self->type = value;
}

//  reads the data member uint
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::dataSize
extern "C" Q_DECL_EXPORT
uint ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData8dataSize(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self) {
  return self->dataSize;
}

//  writes the data member uint
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::dataSize
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData8dataSize(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self,
    uint value) {
  self->dataSize = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::count
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData5count(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self) {
  return self->count;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::count
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData5count(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self,
    int value) {
  self->count = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteOffset
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData10byteOffset(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self) {
  return self->byteOffset;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData10byteOffset(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self,
    int value) {
  self->byteOffset = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteStride
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter12AccessorData10byteStride(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self) {
  return self->byteStride;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::AccessorData::byteStride
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter12AccessorData10byteStride(
    Qt3DAnimation::Animation::GLTFImporter::AccessorData *self,
    int value) {
  self->byteStride = value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__AccessorData() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>();
}

//  void
//      QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>::append(c
//      onst Qt3DAnimation::Animation::GLTFImporter::AccessorData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__AccessorData(
    QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData> *self,
    const Qt3DAnimation::Animation::GLTFImporter::AccessorData *element) {
  self->append(*element);
}

//  qsizetype
//      QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__AccessorData(
    const QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::AccessorData &QList<Qt3DAni
//      mation::Animation::GLTFImporter::AccessorData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::AccessorData *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__AccessorData(
    const QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::AccessorData(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__AccessorData(
    QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::AccessorData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_AccessorData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::AccessorData>());
}

//  the QMetaType of
//      QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__AccessorData() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__AccessorData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::AccessorData>>());
}
