//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qcustom3dlabel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qcustom3dlabel.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/qcustom3dlabel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfileinfo.h>
#include <QtGraphs/private/qcustom3ditem_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGraphs/private/qcustom3dlabel_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 635, as _ZN20QCustom3DItemPrivateC2Ev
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

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 666, as _ZN20QCustom3DItemPrivateD2Ev
inline QCustom3DItemPrivate::~QCustom3DItemPrivate() {}

//  from ../qtgraphs/src/graphs3d/data/qcustom3dlabel.cpp, line 385, as _ZN21QCustom3DLabelPrivateD1Ev
inline QCustom3DLabelPrivate::~QCustom3DLabelPrivate() {}

//  from ../qtgraphs/src/graphs3d/data/qcustom3ditem.cpp, line 648, as _ZN20QCustom3DItemPrivateC2ERK7QString9QVector3DS3_RK11QQuaternion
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

//  from ../qtgraphs/src/graphs3d/data/qcustom3dlabel.cpp, line 350, as _ZN21QCustom3DLabelPrivateC1Ev
inline QCustom3DLabelPrivate::QCustom3DLabelPrivate()
    : m_font(QFont(QStringLiteral("Arial"), 20))
    , m_bgrColor(Qt::gray)
    , m_txtColor(Qt::white)
    , m_background(true)
    , m_borders(true)
    , m_facingCamera(false)
    , m_customVisuals(false)
    , m_facingCameraDirty(false)
{
    m_isLabelItem = true;
    m_shadowCasting = false;
    m_meshFile = QStringLiteral(":/defaultMeshes/plane");
}

//  from ../qtgraphs/src/graphs3d/data/qcustom3dlabel.cpp, line 365, as _ZN21QCustom3DLabelPrivateC1ERK7QStringRK5QFont9QVector3DS6_RK11QQuaternion
inline QCustom3DLabelPrivate::QCustom3DLabelPrivate(const QString &text,
                                             const QFont &font,
                                             QVector3D position,
                                             QVector3D scaling,
                                             const QQuaternion &rotation)
    : QCustom3DItemPrivate(QStringLiteral(":/defaultMeshes/plane"), position, scaling, rotation)
    , m_text(text)
    , m_font(font)
    , m_bgrColor(Qt::gray)
    , m_txtColor(Qt::white)
    , m_background(true)
    , m_borders(true)
    , m_facingCamera(false)
    , m_customVisuals(false)
    , m_facingCameraDirty(false)
{
    m_isLabelItem = true;
    m_shadowCasting = false;
}

//  from ../qtgraphs/src/graphs3d/data/qcustom3dlabel.cpp, line 387, as _ZN21QCustom3DLabelPrivate14resetDirtyBitsEv
inline void QCustom3DLabelPrivate::resetDirtyBits()
{
    QCustom3DItemPrivate::resetDirtyBits();
    m_facingCameraDirty = false;
}
//  -----------------------------------------------------------------------

//  QCustom3DLabel *QCustom3DLabelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCustom3DLabel *ritual_ZN21QCustom3DLabelPrivate6q_funcEv(
    QCustom3DLabelPrivate *self) {
  return self->q_func();
}

//  const QCustom3DLabel *QCustom3DLabelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCustom3DLabel *ritual_ZNK21QCustom3DLabelPrivate6q_funcEv(
    const QCustom3DLabelPrivate *self) {
  return self->q_func();
}

//  QCustom3DLabelPrivate::QCustom3DLabelPrivate()
extern "C" Q_DECL_EXPORT
QCustom3DLabelPrivate *ritual_ZN21QCustom3DLabelPrivateC1Ev() {
  return new QCustom3DLabelPrivate();
}

//  QCustom3DLabelPrivate::QCustom3DLabelPrivate(const QString &text, const
//      QFont &font, QVector3D position, QVector3D scaling, const QQuaternion
//      &rotation)
extern "C" Q_DECL_EXPORT
QCustom3DLabelPrivate *ritual_ZN21QCustom3DLabelPrivateC1ERK7QStringRK5QFont9QVector3DS6_RK11QQuaternion(
    const QString *text,
    const QFont *font,
    const QVector3D *position,
    const QVector3D *scaling,
    const QQuaternion *rotation) {
  return new QCustom3DLabelPrivate(
      *text,
      *font,
      *position,
      *scaling,
      *rotation);
}

//  QCustom3DLabelPrivate::~QCustom3DLabelPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCustom3DLabelPrivateD1Ev(QCustom3DLabelPrivate *self) {
  delete self;
}

//  void QCustom3DLabelPrivate::resetDirtyBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCustom3DLabelPrivate14resetDirtyBitsEv(
    QCustom3DLabelPrivate *self) {
  self->resetDirtyBits();
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGui/qcolor.h>

//  reads the data member QString QCustom3DLabelPrivate::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QCustom3DLabelPrivate6m_text(
    QCustom3DLabelPrivate *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QCustom3DLabelPrivate::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate6m_text(
    QCustom3DLabelPrivate *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member QFont QCustom3DLabelPrivate::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QCustom3DLabelPrivate6m_font(
    QCustom3DLabelPrivate *self) {
  return &self->m_font;
}

//  writes the data member QFont QCustom3DLabelPrivate::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate6m_font(
    QCustom3DLabelPrivate *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member QColor QCustom3DLabelPrivate::m_bgrColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QCustom3DLabelPrivate10m_bgrColor(
    QCustom3DLabelPrivate *self) {
  return &self->m_bgrColor;
}

//  writes the data member QColor QCustom3DLabelPrivate::m_bgrColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate10m_bgrColor(
    QCustom3DLabelPrivate *self,
    const QColor *value) {
  self->m_bgrColor = *value;
}

//  reads the data member QColor QCustom3DLabelPrivate::m_txtColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QCustom3DLabelPrivate10m_txtColor(
    QCustom3DLabelPrivate *self) {
  return &self->m_txtColor;
}

//  writes the data member QColor QCustom3DLabelPrivate::m_txtColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate10m_txtColor(
    QCustom3DLabelPrivate *self,
    const QColor *value) {
  self->m_txtColor = *value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_background
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate12m_background(
    QCustom3DLabelPrivate *self) {
  return self->m_background;
}

//  writes the data member bool QCustom3DLabelPrivate::m_background
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate12m_background(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_background = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_borders
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate9m_borders(
    QCustom3DLabelPrivate *self) {
  return self->m_borders;
}

//  writes the data member bool QCustom3DLabelPrivate::m_borders
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate9m_borders(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_borders = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_facingCamera
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate14m_facingCamera(
    QCustom3DLabelPrivate *self) {
  return self->m_facingCamera;
}

//  writes the data member bool QCustom3DLabelPrivate::m_facingCamera
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate14m_facingCamera(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_facingCamera = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_customVisuals
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate15m_customVisuals(
    QCustom3DLabelPrivate *self) {
  return self->m_customVisuals;
}

//  writes the data member bool QCustom3DLabelPrivate::m_customVisuals
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate15m_customVisuals(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_customVisuals = value;
}

//  reads the data member bool QCustom3DLabelPrivate::m_facingCameraDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QCustom3DLabelPrivate19m_facingCameraDirty(
    QCustom3DLabelPrivate *self) {
  return self->m_facingCameraDirty;
}

//  writes the data member bool QCustom3DLabelPrivate::m_facingCameraDirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QCustom3DLabelPrivate19m_facingCameraDirty(
    QCustom3DLabelPrivate *self,
    bool value) {
  self->m_facingCameraDirty = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
