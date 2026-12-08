//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/qquick3dobject.h>
#include <QtQuick3D/private/qquick3dobject_p.h>
#include <QtQuick3D/private/qquick3dscenemanager_p.h>
#include <QtQuick3D/private/qquick3ditem2d_p.h>
#include <QtQuick3D/private/qquick3dmodel_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendergraphobject_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQuick/private/qquickstategroup_p.h>
#include <QtQuick/private/qquickstate_p.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/quick3d/qquick3dobject.cpp, line 1130, as _ZN21QQuick3DObjectPrivate9ExtraDataC1Ev
inline QQuick3DObjectPrivate::ExtraData::ExtraData() : hideRefCount(0) {}
//  -----------------------------------------------------------------------

//  QQuick3DObjectPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::ExtraData *ritual_ZN21QQuick3DObjectPrivate9ExtraDataC1Ev() {
  return new QQuick3DObjectPrivate::ExtraData();
}

//  QQuick3DObjectPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate9ExtraDataD1Ev(
    QQuick3DObjectPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  QQuick3DObjectPrivate::ExtraData::ExtraData(const
//      QQuick3DObjectPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::ExtraData *ritual_ZN21QQuick3DObjectPrivate9ExtraDataC1ERKS0_(
    const QQuick3DObjectPrivate::ExtraData *other) {
  return new QQuick3DObjectPrivate::ExtraData(*other);
}

//  reads the data member int QQuick3DObjectPrivate::ExtraData::hideRefCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DObjectPrivate9ExtraData12hideRefCount(
    QQuick3DObjectPrivate::ExtraData *self) {
  return self->hideRefCount;
}

//  writes the data member int QQuick3DObjectPrivate::ExtraData::hideRefCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate9ExtraData12hideRefCount(
    QQuick3DObjectPrivate::ExtraData *self,
    int value) {
  self->hideRefCount = value;
}

//  reads the data member QObjectList
//      QQuick3DObjectPrivate::ExtraData::resourcesList
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_21QQuick3DObjectPrivate9ExtraData13resourcesList(
    QQuick3DObjectPrivate::ExtraData *self) {
  return &self->resourcesList;
}

//  writes the data member QObjectList
//      QQuick3DObjectPrivate::ExtraData::resourcesList
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate9ExtraData13resourcesList(
    QQuick3DObjectPrivate::ExtraData *self,
    const QList<QObject *> *value) {
  self->resourcesList = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DObjectPrivate::ExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DObjectPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuick3DObjectPrivate::ExtraData>());
}
