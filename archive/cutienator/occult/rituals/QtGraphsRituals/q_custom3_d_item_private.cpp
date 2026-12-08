//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qcustom3ditem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qcustom3ditem.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qcustom3ditem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qimage.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfileinfo.h>
#include <QtGraphs/private/qcustom3ditem_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 666, as _ZN20QCustom3DItemPrivateD1Ev
inline QCustom3DItemPrivate::~QCustom3DItemPrivate() {}

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 635, as _ZN20QCustom3DItemPrivateC1Ev
inline QCustom3DItemPrivate::QCustom3DItemPrivate()
    : m_textureImage(QImage(1, 1, QImage::Format_ARGB32))
    , m_position(QVector3D(0.0f, 0.0f, 0.0f))
    , m_positionAbsolute(false)
    , m_scaling(QVector3D(0.1f, 0.1f, 0.1f))
    , m_scalingAbsolute(true)
    , m_rotation(QQuaternion())
    , m_visible(true)
    , m_shadowCasting(true)
    , m_isLabelItem(false)
    , m_isVolumeItem(false)
{}

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 648, as _ZN20QCustom3DItemPrivateC1ERK7QString9QVector3DS3_RK11QQuaternion
inline QCustom3DItemPrivate::QCustom3DItemPrivate(const QString &meshFile,
                                           QVector3D position,
                                           QVector3D scaling,
                                           const QQuaternion &rotation)
    : m_textureImage(QImage(1, 1, QImage::Format_ARGB32))
    , m_meshFile(meshFile)
    , m_position(position)
    , m_positionAbsolute(false)
    , m_scaling(scaling)
    , m_scalingAbsolute(true)
    , m_rotation(rotation)
    , m_rotationAbsolute(true)
    , m_visible(true)
    , m_shadowCasting(true)
    , m_isLabelItem(false)
    , m_isVolumeItem(false)
{}

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 668, as _ZN20QCustom3DItemPrivate12textureImageEv
inline QImage QCustom3DItemPrivate::textureImage()
{
    return m_textureImage;
}

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 673, as _ZN20QCustom3DItemPrivate17clearTextureImageEv
inline void QCustom3DItemPrivate::clearTextureImage()
{
    m_textureImage = QImage();
    m_textureFile.clear();
}

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 679, as _ZN20QCustom3DItemPrivate14resetDirtyBitsEv
inline void QCustom3DItemPrivate::resetDirtyBits()
{
    m_dirtyBits.textureDirty = false;
    m_dirtyBits.meshDirty = false;
    m_dirtyBits.positionDirty = false;
    m_dirtyBits.scalingDirty = false;
    m_dirtyBits.rotationDirty = false;
    m_dirtyBits.visibleDirty = false;
    m_dirtyBits.shadowCastingDirty = false;
}
//  -----------------------------------------------------------------------

//  A QCustom3DItemPrivate that Python can take functions over in. Every QCustom3DItemPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCustom3DItemPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCustom3DItemPrivate : public QCustom3DItemPrivate {
public:
  using QCustom3DItemPrivate::QCustom3DItemPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCustom3DItemPrivateCall0 cuteCall = reinterpret_cast<CuteQCustom3DItemPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCustom3DItem *QCustom3DItemPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCustom3DItem *ritual_ZN20QCustom3DItemPrivate6q_funcEv(
    QCustom3DItemPrivate *self) {
  return self->q_func();
}

//  const QCustom3DItem *QCustom3DItemPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCustom3DItem *ritual_ZNK20QCustom3DItemPrivate6q_funcEv(
    const QCustom3DItemPrivate *self) {
  return self->q_func();
}

//  QCustom3DItemPrivate::QCustom3DItemPrivate()
extern "C" Q_DECL_EXPORT
QCustom3DItemPrivate *ritual_ZN20QCustom3DItemPrivateC1Ev() {
  return new CuteQCustom3DItemPrivate();
}

//  QCustom3DItemPrivate::QCustom3DItemPrivate(const QString &meshFile,
//      QVector3D position, QVector3D scaling, const QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
QCustom3DItemPrivate *ritual_ZN20QCustom3DItemPrivateC1ERK7QString9QVector3DS3_RK11QQuaternion(
    const QString *meshFile,
    const QVector3D *position,
    const QVector3D *scaling,
    const QQuaternion *rotation) {
  return new CuteQCustom3DItemPrivate(
      *meshFile,
      *position,
      *scaling,
      *rotation);
}

//  QCustom3DItemPrivate::~QCustom3DItemPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCustom3DItemPrivateD1Ev(QCustom3DItemPrivate *self) {
  delete self;
}

//  QImage QCustom3DItemPrivate::textureImage()
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN20QCustom3DItemPrivate12textureImageEv(
    QCustom3DItemPrivate *self) {
  return new QImage(self->textureImage());
}

//  void QCustom3DItemPrivate::clearTextureImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCustom3DItemPrivate17clearTextureImageEv(
    QCustom3DItemPrivate *self) {
  self->clearTextureImage();
}

//  void QCustom3DItemPrivate::resetDirtyBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCustom3DItemPrivate14resetDirtyBitsEv(
    QCustom3DItemPrivate *self) {
  self->resetDirtyBits();
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  reads the data member QImage QCustom3DItemPrivate::m_textureImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_20QCustom3DItemPrivate14m_textureImage(
    QCustom3DItemPrivate *self) {
  return &self->m_textureImage;
}

//  writes the data member QImage QCustom3DItemPrivate::m_textureImage
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate14m_textureImage(
    QCustom3DItemPrivate *self,
    const QImage *value) {
  self->m_textureImage = *value;
}

//  reads the data member QString QCustom3DItemPrivate::m_textureFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCustom3DItemPrivate13m_textureFile(
    QCustom3DItemPrivate *self) {
  return new QString(self->m_textureFile);
}

//  writes the data member QString QCustom3DItemPrivate::m_textureFile
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate13m_textureFile(
    QCustom3DItemPrivate *self,
    const QString *value) {
  self->m_textureFile = *value;
}

//  reads the data member QString QCustom3DItemPrivate::m_meshFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCustom3DItemPrivate10m_meshFile(
    QCustom3DItemPrivate *self) {
  return new QString(self->m_meshFile);
}

//  writes the data member QString QCustom3DItemPrivate::m_meshFile
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate10m_meshFile(
    QCustom3DItemPrivate *self,
    const QString *value) {
  self->m_meshFile = *value;
}

//  reads the data member QVector3D QCustom3DItemPrivate::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QCustom3DItemPrivate10m_position(
    QCustom3DItemPrivate *self) {
  return &self->m_position;
}

//  writes the data member QVector3D QCustom3DItemPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate10m_position(
    QCustom3DItemPrivate *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member bool QCustom3DItemPrivate::m_positionAbsolute
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCustom3DItemPrivate18m_positionAbsolute(
    QCustom3DItemPrivate *self) {
  return self->m_positionAbsolute;
}

//  writes the data member bool QCustom3DItemPrivate::m_positionAbsolute
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate18m_positionAbsolute(
    QCustom3DItemPrivate *self,
    bool value) {
  self->m_positionAbsolute = value;
}

//  reads the data member QVector3D QCustom3DItemPrivate::m_scaling
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QCustom3DItemPrivate9m_scaling(
    QCustom3DItemPrivate *self) {
  return &self->m_scaling;
}

//  writes the data member QVector3D QCustom3DItemPrivate::m_scaling
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate9m_scaling(
    QCustom3DItemPrivate *self,
    const QVector3D *value) {
  self->m_scaling = *value;
}

//  reads the data member bool QCustom3DItemPrivate::m_scalingAbsolute
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCustom3DItemPrivate17m_scalingAbsolute(
    QCustom3DItemPrivate *self) {
  return self->m_scalingAbsolute;
}

//  writes the data member bool QCustom3DItemPrivate::m_scalingAbsolute
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate17m_scalingAbsolute(
    QCustom3DItemPrivate *self,
    bool value) {
  self->m_scalingAbsolute = value;
}

//  reads the data member QQuaternion QCustom3DItemPrivate::m_rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_20QCustom3DItemPrivate10m_rotation(
    QCustom3DItemPrivate *self) {
  return &self->m_rotation;
}

//  writes the data member QQuaternion QCustom3DItemPrivate::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate10m_rotation(
    QCustom3DItemPrivate *self,
    const QQuaternion *value) {
  self->m_rotation = *value;
}

//  reads the data member bool QCustom3DItemPrivate::m_rotationAbsolute
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCustom3DItemPrivate18m_rotationAbsolute(
    QCustom3DItemPrivate *self) {
  return self->m_rotationAbsolute;
}

//  writes the data member bool QCustom3DItemPrivate::m_rotationAbsolute
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate18m_rotationAbsolute(
    QCustom3DItemPrivate *self,
    bool value) {
  self->m_rotationAbsolute = value;
}

//  reads the data member bool QCustom3DItemPrivate::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCustom3DItemPrivate9m_visible(
    QCustom3DItemPrivate *self) {
  return self->m_visible;
}

//  writes the data member bool QCustom3DItemPrivate::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate9m_visible(
    QCustom3DItemPrivate *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member bool QCustom3DItemPrivate::m_shadowCasting
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCustom3DItemPrivate15m_shadowCasting(
    QCustom3DItemPrivate *self) {
  return self->m_shadowCasting;
}

//  writes the data member bool QCustom3DItemPrivate::m_shadowCasting
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate15m_shadowCasting(
    QCustom3DItemPrivate *self,
    bool value) {
  self->m_shadowCasting = value;
}

//  reads the data member bool QCustom3DItemPrivate::m_isLabelItem
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCustom3DItemPrivate13m_isLabelItem(
    QCustom3DItemPrivate *self) {
  return self->m_isLabelItem;
}

//  writes the data member bool QCustom3DItemPrivate::m_isLabelItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate13m_isLabelItem(
    QCustom3DItemPrivate *self,
    bool value) {
  self->m_isLabelItem = value;
}

//  reads the data member bool QCustom3DItemPrivate::m_isVolumeItem
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCustom3DItemPrivate14m_isVolumeItem(
    QCustom3DItemPrivate *self) {
  return self->m_isVolumeItem;
}

//  writes the data member bool QCustom3DItemPrivate::m_isVolumeItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate14m_isVolumeItem(
    QCustom3DItemPrivate *self,
    bool value) {
  self->m_isVolumeItem = value;
}

//  reads the data member QCustomItemDirtyBitField
//      QCustom3DItemPrivate::m_dirtyBits
extern "C" Q_DECL_EXPORT
QCustomItemDirtyBitField *ritual_get_20QCustom3DItemPrivate11m_dirtyBits(
    QCustom3DItemPrivate *self) {
  return &self->m_dirtyBits;
}

//  writes the data member QCustomItemDirtyBitField
//      QCustom3DItemPrivate::m_dirtyBits
extern "C" Q_DECL_EXPORT
void ritual_set_20QCustom3DItemPrivate11m_dirtyBits(
    QCustom3DItemPrivate *self,
    const QCustomItemDirtyBitField *value) {
  self->m_dirtyBits = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  a Python function taken by a CuteQCustom3DItemPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCustom3DItemPrivate(
    QCustom3DItemPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCustom3DItemPrivate *>(self)->take(key, call);
}

//  the QMetaType of QCustom3DItemPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCustom3DItemPrivate() {
  return new QMetaType(QMetaType::fromType<QCustom3DItemPrivate>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
