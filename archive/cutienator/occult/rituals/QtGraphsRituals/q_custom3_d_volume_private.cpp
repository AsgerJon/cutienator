//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qcustom3dvolume_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qcustom3dvolume.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qcustom3dvolume_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfileinfo.h>
#include <QtGraphs/private/qcustom3ditem_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGraphs/private/qcustom3dvolume_p.h>
#include <QtGraphs/private/qgraphs3dlogging_p.h>
#include <QtGui/qquaternion.h>
#include <cstring>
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

//  from ../qtgraphs/src/graphs3d/data/qcustom3dvolume.cpp, line 1418, as _ZN22QCustom3DVolumePrivateD1Ev
inline QCustom3DVolumePrivate::~QCustom3DVolumePrivate()
{
    delete m_textureData;
}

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

//  from ../qtgraphs/src/graphs3d/data/qcustom3dvolume.cpp, line 1349, as _ZN22QCustom3DVolumePrivateC1Ev
inline QCustom3DVolumePrivate::QCustom3DVolumePrivate()
    : m_textureWidth(0)
    , m_textureHeight(0)
    , m_textureDepth(0)
    , m_sliceIndexX(-1)
    , m_sliceIndexY(-1)
    , m_sliceIndexZ(-1)
    , m_textureFormat(QImage::Format_ARGB32)
    , m_textureData(0)
    , m_alphaMultiplier(1.0f)
    , m_preserveOpacity(true)
    , m_useHighDefShader(true)
    , m_drawSlices(false)
    , m_drawSliceFrames(false)
    , m_sliceFrameColor(Qt::black)
    , m_sliceFrameWidths(QVector3D(0.01f, 0.01f, 0.01f))
    , m_sliceFrameGaps(QVector3D(0.01f, 0.01f, 0.01f))
    , m_sliceFrameThicknesses(QVector3D(0.01f, 0.01f, 0.01f))
{
    m_isVolumeItem = true;
    m_meshFile = QStringLiteral(":/defaultMeshes/barMeshFull");
}

//  from ../qtgraphs/src/graphs3d/data/qcustom3dvolume.cpp, line 1372, as _ZN22QCustom3DVolumePrivateC1E9QVector3DS0_RK11QQuaternioniiiP5QListIhEN6QImage6FormatERKS4_IjE
inline QCustom3DVolumePrivate::QCustom3DVolumePrivate(QVector3D position,
                                               QVector3D scaling,
                                               const QQuaternion &rotation,
                                               int textureWidth,
                                               int textureHeight,
                                               int textureDepth,
                                               QList<uchar> *textureData,
                                               QImage::Format textureFormat,
                                               const QList<QRgb> &colorTable)
    : QCustom3DItemPrivate(QStringLiteral(":/defaultMeshes/barMeshFull"),
                           position,
                           scaling,
                           rotation)
    , m_textureWidth(textureWidth)
    , m_textureHeight(textureHeight)
    , m_textureDepth(textureDepth)
    , m_sliceIndexX(-1)
    , m_sliceIndexY(-1)
    , m_sliceIndexZ(-1)
    , m_textureFormat(textureFormat)
    , m_colorTable(colorTable)
    , m_textureData(textureData)
    , m_alphaMultiplier(1.0f)
    , m_preserveOpacity(true)
    , m_useHighDefShader(true)
    , m_drawSlices(false)
    , m_drawSliceFrames(false)
    , m_sliceFrameColor(Qt::black)
    , m_sliceFrameWidths(QVector3D(0.01f, 0.01f, 0.01f))
    , m_sliceFrameGaps(QVector3D(0.01f, 0.01f, 0.01f))
    , m_sliceFrameThicknesses(QVector3D(0.01f, 0.01f, 0.01f))
{
    m_isVolumeItem = true;
    m_shadowCasting = false;

    if (m_textureWidth < 0)
        m_textureWidth = 0;
    if (m_textureHeight < 0)
        m_textureHeight = 0;
    if (m_textureDepth < 0)
        m_textureDepth = 0;

    if (m_textureFormat != QImage::Format_Indexed8)
        m_textureFormat = QImage::Format_ARGB32;
}

//  from ../qtgraphs/src/graphs3d/data/qcustom3dvolume.cpp, line 1423, as _ZN22QCustom3DVolumePrivate14resetDirtyBitsEv
inline void QCustom3DVolumePrivate::resetDirtyBits()
{
    QCustom3DItemPrivate::resetDirtyBits();

    m_dirtyBitsVolume.textureDimensionsDirty = false;
    m_dirtyBitsVolume.slicesDirty = false;
    m_dirtyBitsVolume.colorTableDirty = false;
    m_dirtyBitsVolume.textureDataDirty = false;
    m_dirtyBitsVolume.textureFormatDirty = false;
    m_dirtyBitsVolume.alphaDirty = false;
    m_dirtyBitsVolume.shaderDirty = false;
}

//  from ../qtgraphs/src/graphs3d/data/qcustom3dvolume.cpp, line 1523, as _ZN22QCustom3DVolumePrivate20multipliedAlphaValueEi
inline int QCustom3DVolumePrivate::multipliedAlphaValue(int alpha)
{
    int modifiedAlpha = alpha;
    if (!m_preserveOpacity || alpha != 255) {
        modifiedAlpha = int(m_alphaMultiplier * float(alpha));
        modifiedAlpha = qMin(modifiedAlpha, 255);
    }
    return modifiedAlpha;
}
//  -----------------------------------------------------------------------

//  A QCustom3DVolumePrivate that Python can take functions over in. Every QCustom3DVolumePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQCustom3DVolumePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQCustom3DVolumePrivate : public QCustom3DVolumePrivate {
public:
  using QCustom3DVolumePrivate::QCustom3DVolumePrivate;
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
      CuteQCustom3DVolumePrivateCall0 cuteCall = reinterpret_cast<CuteQCustom3DVolumePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QCustom3DVolume *QCustom3DVolumePrivate::q_func()
extern "C" Q_DECL_EXPORT
QCustom3DVolume *ritual_ZN22QCustom3DVolumePrivate6q_funcEv(
    QCustom3DVolumePrivate *self) {
  return self->q_func();
}

//  const QCustom3DVolume *QCustom3DVolumePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCustom3DVolume *ritual_ZNK22QCustom3DVolumePrivate6q_funcEv(
    const QCustom3DVolumePrivate *self) {
  return self->q_func();
}

//  QCustom3DVolumePrivate::QCustom3DVolumePrivate()
extern "C" Q_DECL_EXPORT
QCustom3DVolumePrivate *ritual_ZN22QCustom3DVolumePrivateC1Ev() {
  return new CuteQCustom3DVolumePrivate();
}

//  QCustom3DVolumePrivate::QCustom3DVolumePrivate(QVector3D position,
//      QVector3D scaling, const QQuaternion &rotation, int textureWidth, int
//      textureHeight, int textureDepth, QList<uchar> *textureData,
//      QImage::Format textureFormat, const QList<QRgb> &colorTable)
extern "C" Q_DECL_EXPORT
QCustom3DVolumePrivate *ritual_ZN22QCustom3DVolumePrivateC1E9QVector3DS0_RK11QQuaternioniiiP5QListIhEN6QImage6FormatERKS4_IjE(
    const QVector3D *position,
    const QVector3D *scaling,
    const QQuaternion *rotation,
    int textureWidth,
    int textureHeight,
    int textureDepth,
    QList<uchar> *textureData,
    QImage::Format textureFormat,
    const QList<QRgb> *colorTable) {
  return new CuteQCustom3DVolumePrivate(
      *position,
      *scaling,
      *rotation,
      textureWidth,
      textureHeight,
      textureDepth,
      textureData,
      textureFormat,
      *colorTable);
}

//  QCustom3DVolumePrivate::~QCustom3DVolumePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCustom3DVolumePrivateD1Ev(QCustom3DVolumePrivate *self) {
  delete self;
}

//  void QCustom3DVolumePrivate::resetDirtyBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCustom3DVolumePrivate14resetDirtyBitsEv(
    QCustom3DVolumePrivate *self) {
  self->resetDirtyBits();
}

//  int QCustom3DVolumePrivate::multipliedAlphaValue(int alpha)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QCustom3DVolumePrivate20multipliedAlphaValueEi(
    QCustom3DVolumePrivate *self,
    int alpha) {
  return self->multipliedAlphaValue(alpha);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>

//  reads the data member int QCustom3DVolumePrivate::m_textureWidth
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate14m_textureWidth(
    QCustom3DVolumePrivate *self) {
  return self->m_textureWidth;
}

//  writes the data member int QCustom3DVolumePrivate::m_textureWidth
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate14m_textureWidth(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_textureWidth = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_textureHeight
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate15m_textureHeight(
    QCustom3DVolumePrivate *self) {
  return self->m_textureHeight;
}

//  writes the data member int QCustom3DVolumePrivate::m_textureHeight
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate15m_textureHeight(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_textureHeight = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_textureDepth
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate14m_textureDepth(
    QCustom3DVolumePrivate *self) {
  return self->m_textureDepth;
}

//  writes the data member int QCustom3DVolumePrivate::m_textureDepth
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate14m_textureDepth(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_textureDepth = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_sliceIndexX
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate13m_sliceIndexX(
    QCustom3DVolumePrivate *self) {
  return self->m_sliceIndexX;
}

//  writes the data member int QCustom3DVolumePrivate::m_sliceIndexX
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_sliceIndexX(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_sliceIndexX = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_sliceIndexY
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate13m_sliceIndexY(
    QCustom3DVolumePrivate *self) {
  return self->m_sliceIndexY;
}

//  writes the data member int QCustom3DVolumePrivate::m_sliceIndexY
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_sliceIndexY(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_sliceIndexY = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_sliceIndexZ
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate13m_sliceIndexZ(
    QCustom3DVolumePrivate *self) {
  return self->m_sliceIndexZ;
}

//  writes the data member int QCustom3DVolumePrivate::m_sliceIndexZ
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_sliceIndexZ(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_sliceIndexZ = value;
}

//  reads the data member QImage::Format
//      QCustom3DVolumePrivate::m_textureFormat
extern "C" Q_DECL_EXPORT
QImage::Format ritual_get_22QCustom3DVolumePrivate15m_textureFormat(
    QCustom3DVolumePrivate *self) {
  return self->m_textureFormat;
}

//  writes the data member QImage::Format
//      QCustom3DVolumePrivate::m_textureFormat
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate15m_textureFormat(
    QCustom3DVolumePrivate *self,
    QImage::Format value) {
  self->m_textureFormat = value;
}

//  reads the data member QList<QRgb> QCustom3DVolumePrivate::m_colorTable
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_22QCustom3DVolumePrivate12m_colorTable(
    QCustom3DVolumePrivate *self) {
  return &self->m_colorTable;
}

//  writes the data member QList<QRgb> QCustom3DVolumePrivate::m_colorTable
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate12m_colorTable(
    QCustom3DVolumePrivate *self,
    const QList<unsigned int> *value) {
  self->m_colorTable = *value;
}

//  reads the data member QList<uchar> *
//      QCustom3DVolumePrivate::m_textureData
extern "C" Q_DECL_EXPORT
QList<uchar> *ritual_get_22QCustom3DVolumePrivate13m_textureData(
    QCustom3DVolumePrivate *self) {
  return self->m_textureData;
}

//  writes the data member QList<uchar> *
//      QCustom3DVolumePrivate::m_textureData
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_textureData(
    QCustom3DVolumePrivate *self,
    QList<uchar> *value) {
  self->m_textureData = value;
}

//  reads the data member float QCustom3DVolumePrivate::m_alphaMultiplier
extern "C" Q_DECL_EXPORT
float ritual_get_22QCustom3DVolumePrivate17m_alphaMultiplier(
    QCustom3DVolumePrivate *self) {
  return self->m_alphaMultiplier;
}

//  writes the data member float QCustom3DVolumePrivate::m_alphaMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_alphaMultiplier(
    QCustom3DVolumePrivate *self,
    float value) {
  self->m_alphaMultiplier = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_preserveOpacity
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate17m_preserveOpacity(
    QCustom3DVolumePrivate *self) {
  return self->m_preserveOpacity;
}

//  writes the data member bool QCustom3DVolumePrivate::m_preserveOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_preserveOpacity(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_preserveOpacity = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_useHighDefShader
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate18m_useHighDefShader(
    QCustom3DVolumePrivate *self) {
  return self->m_useHighDefShader;
}

//  writes the data member bool QCustom3DVolumePrivate::m_useHighDefShader
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate18m_useHighDefShader(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_useHighDefShader = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_drawSlices
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate12m_drawSlices(
    QCustom3DVolumePrivate *self) {
  return self->m_drawSlices;
}

//  writes the data member bool QCustom3DVolumePrivate::m_drawSlices
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate12m_drawSlices(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_drawSlices = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_drawSliceFrames
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate17m_drawSliceFrames(
    QCustom3DVolumePrivate *self) {
  return self->m_drawSliceFrames;
}

//  writes the data member bool QCustom3DVolumePrivate::m_drawSliceFrames
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_drawSliceFrames(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_drawSliceFrames = value;
}

//  reads the data member QColor QCustom3DVolumePrivate::m_sliceFrameColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_22QCustom3DVolumePrivate17m_sliceFrameColor(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameColor;
}

//  writes the data member QColor QCustom3DVolumePrivate::m_sliceFrameColor
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_sliceFrameColor(
    QCustom3DVolumePrivate *self,
    const QColor *value) {
  self->m_sliceFrameColor = *value;
}

//  reads the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameWidths
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QCustom3DVolumePrivate18m_sliceFrameWidths(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameWidths;
}

//  writes the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameWidths
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate18m_sliceFrameWidths(
    QCustom3DVolumePrivate *self,
    const QVector3D *value) {
  self->m_sliceFrameWidths = *value;
}

//  reads the data member QVector3D QCustom3DVolumePrivate::m_sliceFrameGaps
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QCustom3DVolumePrivate16m_sliceFrameGaps(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameGaps;
}

//  writes the data member QVector3D QCustom3DVolumePrivate::m_sliceFrameGaps
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate16m_sliceFrameGaps(
    QCustom3DVolumePrivate *self,
    const QVector3D *value) {
  self->m_sliceFrameGaps = *value;
}

//  reads the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameThicknesses
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QCustom3DVolumePrivate23m_sliceFrameThicknesses(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameThicknesses;
}

//  writes the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameThicknesses
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate23m_sliceFrameThicknesses(
    QCustom3DVolumePrivate *self,
    const QVector3D *value) {
  self->m_sliceFrameThicknesses = *value;
}

//  reads the data member QCustomVolumeDirtyBitField
//      QCustom3DVolumePrivate::m_dirtyBitsVolume
extern "C" Q_DECL_EXPORT
QCustomVolumeDirtyBitField *ritual_get_22QCustom3DVolumePrivate17m_dirtyBitsVolume(
    QCustom3DVolumePrivate *self) {
  return &self->m_dirtyBitsVolume;
}

//  writes the data member QCustomVolumeDirtyBitField
//      QCustom3DVolumePrivate::m_dirtyBitsVolume
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_dirtyBitsVolume(
    QCustom3DVolumePrivate *self,
    const QCustomVolumeDirtyBitField *value) {
  self->m_dirtyBitsVolume = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  a Python function taken by a CuteQCustom3DVolumePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCustom3DVolumePrivate(
    QCustom3DVolumePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCustom3DVolumePrivate *>(self)->take(key, call);
}

//  the QMetaType of QCustom3DVolumePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCustom3DVolumePrivate() {
  return new QMetaType(QMetaType::fromType<QCustom3DVolumePrivate>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
