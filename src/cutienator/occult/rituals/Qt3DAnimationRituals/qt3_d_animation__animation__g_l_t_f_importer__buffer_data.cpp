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

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 99, as local:gltfimporter.cpp:KEY_BYTE_LENGTH
#define KEY_BYTE_LENGTH             QLatin1String("byteLength")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 127, as local:gltfimporter.cpp:KEY_URI
#define KEY_URI                     QLatin1String("uri")

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 130, as _ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1Ev
namespace Qt3DAnimation::Animation {
inline GLTFImporter::BufferData::BufferData()
    : byteLength(0)
    , data()
{
}
}  // namespace Qt3DAnimation::Animation

//  from ../qt3d/src/animation/backend/gltfimporter.cpp, line 136, as _ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1ERK11QJsonObject
namespace Qt3DAnimation::Animation {
inline GLTFImporter::BufferData::BufferData(const QJsonObject &json)
    : byteLength(json.value(KEY_BYTE_LENGTH).toInt())
    , path(json.value(KEY_URI).toString())
    , data()
{
}
}  // namespace Qt3DAnimation::Animation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferData *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1Ev() {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferData();
}

//  Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData(const
//      QJsonObject &json)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferData *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1ERK11QJsonObject(
    const QJsonObject *json) {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferData(*json);
}

//  Qt3DAnimation::Animation::GLTFImporter::BufferData::~BufferData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataD1Ev(
    Qt3DAnimation::Animation::GLTFImporter::BufferData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::GLTFImporter::BufferData::BufferData(const
//      Qt3DAnimation::Animation::GLTFImporter::BufferData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferData *ritual_ZN13Qt3DAnimation9Animation12GLTFImporter10BufferDataC1ERKS2_(
    const Qt3DAnimation::Animation::GLTFImporter::BufferData *other) {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferData(*other);
}

//  reads the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::BufferData::byteLength
extern "C" Q_DECL_EXPORT
quint64 ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferData10byteLength(
    Qt3DAnimation::Animation::GLTFImporter::BufferData *self) {
  return self->byteLength;
}

//  writes the data member quint64
//      Qt3DAnimation::Animation::GLTFImporter::BufferData::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferData10byteLength(
    Qt3DAnimation::Animation::GLTFImporter::BufferData *self,
    quint64 value) {
  self->byteLength = value;
}

//  reads the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::BufferData::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferData4path(
    Qt3DAnimation::Animation::GLTFImporter::BufferData *self) {
  return new QString(self->path);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::GLTFImporter::BufferData::path
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferData4path(
    Qt3DAnimation::Animation::GLTFImporter::BufferData *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QByteArray
//      Qt3DAnimation::Animation::GLTFImporter::BufferData::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13Qt3DAnimation9Animation12GLTFImporter10BufferData4data(
    Qt3DAnimation::Animation::GLTFImporter::BufferData *self) {
  return &self->data;
}

//  writes the data member QByteArray
//      Qt3DAnimation::Animation::GLTFImporter::BufferData::data
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation12GLTFImporter10BufferData4data(
    Qt3DAnimation::Animation::GLTFImporter::BufferData *self,
    const QByteArray *value) {
  self->data = *value;
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::GLTFImporter::BufferData> *ritual_list_make_Qt3DAnimation__Animation__GLTFImporter__BufferData() {
  return new QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>();
}

//  void
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>::append(con
//      st Qt3DAnimation::Animation::GLTFImporter::BufferData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__GLTFImporter__BufferData(
    QList<Qt3DAnimation::Animation::GLTFImporter::BufferData> *self,
    const Qt3DAnimation::Animation::GLTFImporter::BufferData *element) {
  self->append(*element);
}

//  qsizetype
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__GLTFImporter__BufferData(
    const QList<Qt3DAnimation::Animation::GLTFImporter::BufferData> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::GLTFImporter::BufferData
//      &QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>::at(qsizet
//      ype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::GLTFImporter::BufferData *ritual_list_at_Qt3DAnimation__Animation__GLTFImporter__BufferData(
    const QList<Qt3DAnimation::Animation::GLTFImporter::BufferData> *self,
    long long index) {
  return new Qt3DAnimation::Animation::GLTFImporter::BufferData(self->at(index));
}

//  QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__GLTFImporter__BufferData(
    QList<Qt3DAnimation::Animation::GLTFImporter::BufferData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::GLTFImporter::BufferData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_GLTFImporter_BufferData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::GLTFImporter::BufferData>());
}

//  the QMetaType of
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__GLTFImporter__BufferData() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__GLTFImporter__BufferData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::GLTFImporter::BufferData>>());
}
