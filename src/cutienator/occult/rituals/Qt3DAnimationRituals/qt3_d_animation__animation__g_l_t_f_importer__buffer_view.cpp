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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 95, as local:gltfimporter.cpp:KEY_BUFFER
#define KEY_BUFFER                  QLatin1String("buffer")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 99, as local:gltfimporter.cpp:KEY_BYTE_LENGTH
#define KEY_BYTE_LENGTH             QLatin1String("byteLength")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 100, as local:gltfimporter.cpp:KEY_BYTE_OFFSET
#define KEY_BYTE_OFFSET             QLatin1String("byteOffset")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 124, as local:gltfimporter.cpp:KEY_TARGET
#define KEY_TARGET                  QLatin1String("target")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 143, as _ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::BufferView::BufferView()
    : byteOffset(0)
    , byteLength(0)
    , bufferIndex(-1)
    , target(0)
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 151, as _ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::BufferView::BufferView(const QJsonObject &json)
    : byteOffset(json.value(KEY_BYTE_OFFSET).toInt())
    , byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , bufferIndex(json.value(KEY_BUFFER).toInt())
    , target(0)
{
    const auto targetValue = json.value(KEY_TARGET);
    if (!targetValue.isUndefined())
        target = targetValue.toInt();
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferView *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferView();
}

//  Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferView *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferView(*json);
}

//  Qt3DAnimation::Animation::GLTFImporter::BufferView::~BufferView()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::BufferView::BufferView(const
//      Qt3DAnimation::Animation::GLTFImporter::BufferView &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferView *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferViewC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::BufferView *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferView(*other);
}

//  reads the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteOffset
extern "C" Q_DECL_EXPORT
quint64 ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView10byteOffset(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self) {
  return self->byteOffset;
}

//  writes the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView10byteOffset(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self,
    quint64 value) {
  self->byteOffset = value;
}

//  reads the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteLength
extern "C" Q_DECL_EXPORT
quint64 ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView10byteLength(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self) {
  return self->byteLength;
}

//  writes the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView10byteLength(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self,
    quint64 value) {
  self->byteLength = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::bufferIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView11bufferIndex(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self) {
  return self->bufferIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::bufferIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView11bufferIndex(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self,
    int value) {
  self->bufferIndex = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::target
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferView6target(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self) {
  return self->target;
}

//  writes the data member int
//      Qt3DAnimation::Animation::GLTFImporter::BufferView::target
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferView6target(
    Qt3DAnimation::Animation::GLTFImporter::BufferView *self,
    int value) {
  self->target = value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::BufferView> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__BufferView() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>();
}

//  void
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>::append(con
//      st Qt3DAnimation::Animation::GLTFImporter::BufferView &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__BufferView(
    QList<Qt3DAnimation::Animation::GLTFImporter::BufferView> *self,
    const Qt3DAnimation::Animation::GLTFImporter::BufferView *element) {
  self->append(*element);
}

//  qsizetype
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__BufferView(
    const QList<Qt3DAnimation::Animation::GLTFImporter::BufferView> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::BufferView
//      &QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>::at(qsizet
//      ype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferView *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__BufferView(
    const QList<Qt3DAnimation::Animation::GLTFImporter::BufferView> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferView(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__BufferView(
    QList<Qt3DAnimation::Animation::GLTFImporter::BufferView> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::BufferView, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_BufferView() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::BufferView>());
}

//  the QMetaType of
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__BufferView() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__BufferView() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::BufferView>>());
}
