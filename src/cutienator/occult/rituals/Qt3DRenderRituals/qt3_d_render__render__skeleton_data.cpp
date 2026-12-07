//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/skeletondata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/skeletondata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/skeletondata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/geometry/skeletondata.cpp, line 11, as _ZN10Qt3DRender6Render12SkeletonDataC1Ev
namespace Qt3DRender::Render {
inline SkeletonData::SkeletonData()
{
}
}  // namespace Qt3DRender::Render

//  from ../qt3d/src/render/geometry/skeletondata.cpp, line 15, as _ZN10Qt3DRender6Render12SkeletonData7reserveEi
namespace Qt3DRender::Render {
inline void SkeletonData::reserve(int size)
{
    joints.reserve(size);
    localPoses.reserve(size);
    jointNames.reserve(size);
}
}  // namespace Qt3DRender::Render
//  -----------------------------------------------------------------------

//  Qt3DRender::Render::SkeletonData::SkeletonData()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonData *ritual_ZN10Qt3DRender6Render12SkeletonDataC1Ev() {
  return new Qt3DRender::Render::SkeletonData();
}

//  void Qt3DRender::Render::SkeletonData::reserve(int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12SkeletonData7reserveEi(
    Qt3DRender::Render::SkeletonData *self,
    int size) {
  self->reserve(size);
}

//  Qt3DRender::Render::SkeletonData::~SkeletonData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12SkeletonDataD1Ev(
    Qt3DRender::Render::SkeletonData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/Qt3DCore>
#include <Qt3DCore/private/sqt_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DRender::Render::SkeletonData::SkeletonData(const
//      Qt3DRender::Render::SkeletonData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::SkeletonData *ritual_ZN10Qt3DRender6Render12SkeletonDataC1ERKS1_(
    const Qt3DRender::Render::SkeletonData *other) {
  return new Qt3DRender::Render::SkeletonData(*other);
}

//  reads the data member QVector<JointInfo>
//      Qt3DRender::Render::SkeletonData::joints
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::JointInfo> *ritual_get_10Qt3DRender6Render12SkeletonData6joints(
    Qt3DRender::Render::SkeletonData *self) {
  return &self->joints;
}

//  writes the data member QVector<JointInfo>
//      Qt3DRender::Render::SkeletonData::joints
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12SkeletonData6joints(
    Qt3DRender::Render::SkeletonData *self,
    const QList<Qt3DRender::Render::JointInfo> *value) {
  self->joints = *value;
}

//  reads the data member QVector<Qt3DCore::Sqt>
//      Qt3DRender::Render::SkeletonData::localPoses
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::Sqt> *ritual_get_10Qt3DRender6Render12SkeletonData10localPoses(
    Qt3DRender::Render::SkeletonData *self) {
  return &self->localPoses;
}

//  writes the data member QVector<Qt3DCore::Sqt>
//      Qt3DRender::Render::SkeletonData::localPoses
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12SkeletonData10localPoses(
    Qt3DRender::Render::SkeletonData *self,
    const QList<Qt3DCore::Sqt> *value) {
  self->localPoses = *value;
}

//  reads the data member QVector<QString>
//      Qt3DRender::Render::SkeletonData::jointNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender6Render12SkeletonData10jointNames(
    Qt3DRender::Render::SkeletonData *self) {
  return &self->jointNames;
}

//  writes the data member QVector<QString>
//      Qt3DRender::Render::SkeletonData::jointNames
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12SkeletonData10jointNames(
    Qt3DRender::Render::SkeletonData *self,
    const QList<QString> *value) {
  self->jointNames = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::SkeletonData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_SkeletonData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::SkeletonData>());
}
