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
#include <QtCore/qbytearray.h>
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

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 68, as local:gltfskeletonloader.cpp:KEY_BYTE_LENGTH
#define KEY_BYTE_LENGTH             QLatin1String("byteLength")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 88, as local:gltfskeletonloader.cpp:KEY_URI
#define KEY_URI                     QLatin1String("uri")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 91, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferDataC1Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::BufferData::BufferData()
    : byteLength(0)
    , data()
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 97, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferDataC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::BufferData::BufferData(const QJsonObject &json)
    : byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , path(json.value(KEY_URI).toString())
    , data()
{
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::BufferData *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferDataC1Ev() {
  return new Qt3DRender::Render::GLTFSkeletonLoader::BufferData();
}

//  Qt3DRender::Render::GLTFSkeletonLoader::BufferData::BufferData(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::BufferData *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferDataC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DRender::Render::GLTFSkeletonLoader::BufferData(*json);
}

//  reads the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::byteLength
extern "C" Q_DECL_EXPORT
quint64 ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData10byteLength(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData *self) {
  return self->byteLength;
}

//  writes the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData10byteLength(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData *self,
    quint64 value) {
  self->byteLength = value;
}

//  reads the data member QString
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4path(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData *self) {
  return new QString(self->path);
}

//  writes the data member QString
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::path
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4path(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4data(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData *self) {
  return &self->data;
}

//  writes the data member QByteArray
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferData::data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferData4data(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData *self,
    const QByteArray *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::GLTFSkeletonLoader::BufferData::~BufferData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferDataD1Ev(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GLTFSkeletonLoader::BufferData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GLTFSkeletonLoader_BufferData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GLTFSkeletonLoader::BufferData>());
}
