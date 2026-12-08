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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 64, as local:gltfskeletonloader.cpp:KEY_BUFFER
#define KEY_BUFFER                  QLatin1String("buffer")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 68, as local:gltfskeletonloader.cpp:KEY_BYTE_LENGTH
#define KEY_BYTE_LENGTH             QLatin1String("byteLength")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 69, as local:gltfskeletonloader.cpp:KEY_BYTE_OFFSET
#define KEY_BYTE_OFFSET             QLatin1String("byteOffset")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 85, as local:gltfskeletonloader.cpp:KEY_TARGET
#define KEY_TARGET                  QLatin1String("target")

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 104, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferViewC1Ev
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::BufferView::BufferView()
    : bufferIndex(-1)
    , byteOffset(0)
    , byteLength(0)
    , target(0)
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/gltfskeletonloader.cpp, line 112, as _ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferViewC1ERK11QJsonObject
namespace Qt3DRender::Render {
using namespace Qt3DCore;
inline GLTFSkeletonLoader::BufferView::BufferView(const QJsonObject &json)
    : bufferIndex(json.value(KEY_BUFFER).toInt())
    , byteOffset(json.value(KEY_BYTE_OFFSET).toInt())
    , byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , target(0)
{
    const auto targetValue = json.value(KEY_TARGET);
    if (!targetValue.isUndefined())
        target = targetValue.toInt();
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::BufferView *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferViewC1Ev() {
  return new Qt3DRender::Render::GLTFSkeletonLoader::BufferView();
}

//  Qt3DRender::Render::GLTFSkeletonLoader::BufferView::BufferView(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GLTFSkeletonLoader::BufferView *ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferViewC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DRender::Render::GLTFSkeletonLoader::BufferView(*json);
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::bufferIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView11bufferIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self) {
  return self->bufferIndex;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::bufferIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView11bufferIndex(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self,
    int value) {
  self->bufferIndex = value;
}

//  reads the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteOffset
extern "C" Q_DECL_EXPORT
quint64 ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10byteOffset(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self) {
  return self->byteOffset;
}

//  writes the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10byteOffset(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self,
    quint64 value) {
  self->byteOffset = value;
}

//  reads the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteLength
extern "C" Q_DECL_EXPORT
quint64 ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10byteLength(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self) {
  return self->byteLength;
}

//  writes the data member quint64
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView10byteLength(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self,
    quint64 value) {
  self->byteLength = value;
}

//  reads the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::target
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView6target(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self) {
  return self->target;
}

//  writes the data member int
//      Qt3DRender::Render::GLTFSkeletonLoader::BufferView::target
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render18GLTFSkeletonLoader10BufferView6target(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self,
    int value) {
  self->target = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Qt3DRender::Render::GLTFSkeletonLoader::BufferView::~BufferView()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render18GLTFSkeletonLoader10BufferViewD1Ev(
    Qt3DRender::Render::GLTFSkeletonLoader::BufferView *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GLTFSkeletonLoader::BufferView, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GLTFSkeletonLoader_BufferView() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GLTFSkeletonLoader::BufferView>());
}
