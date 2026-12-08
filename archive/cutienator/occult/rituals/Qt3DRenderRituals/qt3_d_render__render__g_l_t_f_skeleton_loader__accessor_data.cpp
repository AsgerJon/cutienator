//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/gltfskeletonloader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/gltfskeletonloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonobject.h>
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
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 66, as local:gltfskeletonloader.cpp:KEY_BUFFER_VIEW
#define KEY_BUFFER_VIEW             QLatin1String("bufferView")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 69, as local:gltfskeletonloader.cpp:KEY_BYTE_OFFSET
#define KEY_BYTE_OFFSET             QLatin1String("byteOffset")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 70, as local:gltfskeletonloader.cpp:KEY_BYTE_STRIDE
#define KEY_BYTE_STRIDE             QLatin1String("byteStride")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 73, as local:gltfskeletonloader.cpp:KEY_COMPONENT_TYPE
#define KEY_COMPONENT_TYPE          QLatin1String("componentType")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 74, as local:gltfskeletonloader.cpp:KEY_COUNT
#define KEY_COUNT                   QLatin1String("count")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 87, as local:gltfskeletonloader.cpp:KEY_TYPE
#define KEY_TYPE                    QLatin1String("type")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 223, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader20accessorTypeFromJSONEi
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline QAttribute::VertexBaseType GLTFSkeletonLoader::accessorTypeFromJSON(int componentType)
{
    if (componentType == GL_BYTE)
        return QAttribute::Byte;
    else if (componentType == GL_UNSIGNED_BYTE)
        return QAttribute::UnsignedByte;
    else if (componentType == GL_SHORT)
        return QAttribute::Short;
    else if (componentType == GL_UNSIGNED_SHORT)
        return QAttribute::UnsignedShort;
    else if (componentType == GL_UNSIGNED_INT)
        return QAttribute::UnsignedInt;
    else if (componentType == GL_FLOAT)
        return QAttribute::Float;

    // There shouldn't be an invalid case here
    qCWarning(Jobs, "unsupported accessor type %d", componentType);
    return QAttribute::Float;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 264, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader24accessorDataSizeFromJsonERK7QString
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline uint GLTFSkeletonLoader::accessorDataSizeFromJson(const QString &type)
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
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/renderlogging.cpp, line 15, as _ZN10Qt3DRender6Render4JobsEv
namespace Qt3DRender::Render {
inline const QLoggingCategory &Jobs()
{
    static const QLoggingCategory category("Qt3D.Renderer.Jobs", QtWarningMsg);
    return category;
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 123, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDataC1Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::AccessorData::AccessorData()
    : type(QAttribute::Float)
    , dataSize(0)
    , count(0)
    , byteOffset(0)
    , byteStride(0)
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 132, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDataC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::AccessorData::AccessorData(const QJsonObject &json)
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
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::AccessorData()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDataC1Ev() {
  return new Qt3DRender::Render::GLTFSkeletonLoader::AccessorData();
}

//  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::AccessorData(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDataC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DRender::Render::GLTFSkeletonLoader::AccessorData(*json);
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::bufferViewIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData15bufferViewIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self) {
  return self->bufferViewIndex;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::bufferViewIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData15bufferViewIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self,
    int value) {
  self->bufferViewIndex = value;
}

//  reads the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::type
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::VertexBaseType ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData4type(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self) {
  return self->type;
}

//  writes the data member Qt3DCore::QAttribute::VertexBaseType
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::type
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData4type(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self,
    Qt3DCore::QAttribute::VertexBaseType value) {
  self->type = value;
}

//  reads the data member uint
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::dataSize
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData8dataSize(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self) {
  return self->dataSize;
}

//  writes the data member uint
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::dataSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData8dataSize(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self,
    uint value) {
  self->dataSize = value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::count
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData5count(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self) {
  return self->count;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::count
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData5count(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self,
    int value) {
  self->count = value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData10byteOffset(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self) {
  return self->byteOffset;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData10byteOffset(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self,
    int value) {
  self->byteOffset = value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteStride
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData10byteStride(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self) {
  return self->byteStride;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::byteStride
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader12AccessorData10byteStride(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self,
    int value) {
  self->byteStride = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::GLTFSkeletonLoader::AccessorData::~AccessorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader12AccessorDataD1Ev(
    Qt3DRender::Render::GLTFSkeletonLoader::AccessorData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GLTFSkeletonLoader::AccessorData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GLTFSkeletonLoader_AccessorData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GLTFSkeletonLoader::AccessorData>());
}
