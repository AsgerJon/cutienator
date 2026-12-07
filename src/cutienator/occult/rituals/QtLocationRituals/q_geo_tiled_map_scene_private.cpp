//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotiledmapscene_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotiledmapscene_p.h>
#include <QtLocation/private/qgeotiledmapscene_p_p.h>
#include <QtLocation/private/qgeotilespec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QSharedPointer>
#include <cstring>

//  A QGeoTiledMapScenePrivate that Python can take functions over in. Every QGeoTiledMapScenePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGeoTiledMapScenePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGeoTiledMapScenePrivate : public QGeoTiledMapScenePrivate {
public:
  using QGeoTiledMapScenePrivate::QGeoTiledMapScenePrivate;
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
      CuteQGeoTiledMapScenePrivateCall0 cuteCall = reinterpret_cast<CuteQGeoTiledMapScenePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGeoTiledMapScene *QGeoTiledMapScenePrivate::q_func()
extern "C" Q_DECL_EXPORT
QGeoTiledMapScene *ritual_ZN24QGeoTiledMapScenePrivate6q_funcEv(
    QGeoTiledMapScenePrivate *self) {
  return self->q_func();
}

//  const QGeoTiledMapScene *QGeoTiledMapScenePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGeoTiledMapScene *ritual_ZNK24QGeoTiledMapScenePrivate6q_funcEv(
    const QGeoTiledMapScenePrivate *self) {
  return self->q_func();
}

//  QGeoTiledMapScenePrivate::QGeoTiledMapScenePrivate()
extern "C" Q_DECL_EXPORT
QGeoTiledMapScenePrivate *ritual_ZN24QGeoTiledMapScenePrivateC1Ev() {
  return new CuteQGeoTiledMapScenePrivate();
}

//  QGeoTiledMapScenePrivate::~QGeoTiledMapScenePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoTiledMapScenePrivateD1Ev(
    QGeoTiledMapScenePrivate *self) {
  delete self;
}

//  void QGeoTiledMapScenePrivate::addTile(const QGeoTileSpec &spec,
//      QSharedPointer<QGeoTileTexture> texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoTiledMapScenePrivate7addTileERK12QGeoTileSpec14QSharedPointerI15QGeoTileTextureE(
    QGeoTiledMapScenePrivate *self,
    const QGeoTileSpec *spec,
    const QSharedPointer<QGeoTileTexture> *texture) {
  self->addTile(*spec, *texture);
}

//  void QGeoTiledMapScenePrivate::setVisibleTiles(const QSet<QGeoTileSpec>
//      &visibleTiles)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoTiledMapScenePrivate15setVisibleTilesERK4QSetI12QGeoTileSpecE(
    QGeoTiledMapScenePrivate *self,
    const QSet<QGeoTileSpec> *visibleTiles) {
  self->setVisibleTiles(*visibleTiles);
}

//  void QGeoTiledMapScenePrivate::removeTiles(const QSet<QGeoTileSpec>
//      &oldTiles)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoTiledMapScenePrivate11removeTilesERK4QSetI12QGeoTileSpecE(
    QGeoTiledMapScenePrivate *self,
    const QSet<QGeoTileSpec> *oldTiles) {
  self->removeTiles(*oldTiles);
}

//  bool QGeoTiledMapScenePrivate::buildGeometry(const QGeoTileSpec &spec,
//      QSGImageNode *imageNode, bool &overzooming)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QGeoTiledMapScenePrivate13buildGeometryERK12QGeoTileSpecP12QSGImageNodeRb(
    QGeoTiledMapScenePrivate *self,
    const QGeoTileSpec *spec,
    QSGImageNode *imageNode,
    bool *overzooming) {
  return self->buildGeometry(*spec, imageNode, *overzooming);
}

//  void QGeoTiledMapScenePrivate::updateTileBounds(const QSet<QGeoTileSpec>
//      &tiles)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoTiledMapScenePrivate16updateTileBoundsERK4QSetI12QGeoTileSpecE(
    QGeoTiledMapScenePrivate *self,
    const QSet<QGeoTileSpec> *tiles) {
  self->updateTileBounds(*tiles);
}

//  void QGeoTiledMapScenePrivate::setupCamera()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoTiledMapScenePrivate11setupCameraEv(
    QGeoTiledMapScenePrivate *self) {
  self->setupCamera();
}

//  bool QGeoTiledMapScenePrivate::isTiltedOrRotated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QGeoTiledMapScenePrivate17isTiltedOrRotatedEv(
    const QGeoTiledMapScenePrivate *self) {
  return self->isTiltedOrRotated();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtLocation/private/qgeocameradata_p.h>
#include <QtCore/qrect.h>
#include <QtPositioning/QtPositioning>
#include <QtPositioning/private/qdoublevector3d_p.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qlist.h>

//  reads the data member QSize QGeoTiledMapScenePrivate::m_screenSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_24QGeoTiledMapScenePrivate12m_screenSize(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_screenSize;
}

//  writes the data member QSize QGeoTiledMapScenePrivate::m_screenSize
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate12m_screenSize(
    QGeoTiledMapScenePrivate *self,
    const QSize *value) {
  self->m_screenSize = *value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_tileSize
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate10m_tileSize(
    QGeoTiledMapScenePrivate *self) {
  return self->m_tileSize;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_tileSize
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate10m_tileSize(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_tileSize = value;
}

//  reads the data member QGeoCameraData
//      QGeoTiledMapScenePrivate::m_cameraData
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_get_24QGeoTiledMapScenePrivate12m_cameraData(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_cameraData;
}

//  writes the data member QGeoCameraData
//      QGeoTiledMapScenePrivate::m_cameraData
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate12m_cameraData(
    QGeoTiledMapScenePrivate *self,
    const QGeoCameraData *value) {
  self->m_cameraData = *value;
}

//  reads the data member QRectF QGeoTiledMapScenePrivate::m_visibleArea
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_24QGeoTiledMapScenePrivate13m_visibleArea(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_visibleArea;
}

//  writes the data member QRectF QGeoTiledMapScenePrivate::m_visibleArea
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate13m_visibleArea(
    QGeoTiledMapScenePrivate *self,
    const QRectF *value) {
  self->m_visibleArea = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoTiledMapScenePrivate::m_cameraUp
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_24QGeoTiledMapScenePrivate10m_cameraUp(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_cameraUp;
}

//  writes the data member QDoubleVector3D
//      QGeoTiledMapScenePrivate::m_cameraUp
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate10m_cameraUp(
    QGeoTiledMapScenePrivate *self,
    const QDoubleVector3D *value) {
  self->m_cameraUp = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoTiledMapScenePrivate::m_cameraEye
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_24QGeoTiledMapScenePrivate11m_cameraEye(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_cameraEye;
}

//  writes the data member QDoubleVector3D
//      QGeoTiledMapScenePrivate::m_cameraEye
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate11m_cameraEye(
    QGeoTiledMapScenePrivate *self,
    const QDoubleVector3D *value) {
  self->m_cameraEye = *value;
}

//  reads the data member QDoubleVector3D
//      QGeoTiledMapScenePrivate::m_cameraCenter
extern "C" Q_DECL_EXPORT
QDoubleVector3D *ritual_get_24QGeoTiledMapScenePrivate14m_cameraCenter(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_cameraCenter;
}

//  writes the data member QDoubleVector3D
//      QGeoTiledMapScenePrivate::m_cameraCenter
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate14m_cameraCenter(
    QGeoTiledMapScenePrivate *self,
    const QDoubleVector3D *value) {
  self->m_cameraCenter = *value;
}

//  reads the data member QMatrix4x4
//      QGeoTiledMapScenePrivate::m_projectionMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_24QGeoTiledMapScenePrivate18m_projectionMatrix(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_projectionMatrix;
}

//  writes the data member QMatrix4x4
//      QGeoTiledMapScenePrivate::m_projectionMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate18m_projectionMatrix(
    QGeoTiledMapScenePrivate *self,
    const QMatrix4x4 *value) {
  self->m_projectionMatrix = *value;
}

//  reads the data member double QGeoTiledMapScenePrivate::m_scaleFactor
extern "C" Q_DECL_EXPORT
double ritual_get_24QGeoTiledMapScenePrivate13m_scaleFactor(
    QGeoTiledMapScenePrivate *self) {
  return self->m_scaleFactor;
}

//  writes the data member double QGeoTiledMapScenePrivate::m_scaleFactor
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate13m_scaleFactor(
    QGeoTiledMapScenePrivate *self,
    double value) {
  self->m_scaleFactor = value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_intZoomLevel
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate14m_intZoomLevel(
    QGeoTiledMapScenePrivate *self) {
  return self->m_intZoomLevel;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_intZoomLevel
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate14m_intZoomLevel(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_intZoomLevel = value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_sideLength
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate12m_sideLength(
    QGeoTiledMapScenePrivate *self) {
  return self->m_sideLength;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_sideLength
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate12m_sideLength(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_sideLength = value;
}

//  reads the data member QList<QGeoTileSpec>
//      QGeoTiledMapScenePrivate::m_updatedTextures
extern "C" Q_DECL_EXPORT
QList<QGeoTileSpec> *ritual_get_24QGeoTiledMapScenePrivate17m_updatedTextures(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_updatedTextures;
}

//  writes the data member QList<QGeoTileSpec>
//      QGeoTiledMapScenePrivate::m_updatedTextures
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate17m_updatedTextures(
    QGeoTiledMapScenePrivate *self,
    const QList<QGeoTileSpec> *value) {
  self->m_updatedTextures = *value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_minTileX
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate10m_minTileX(
    QGeoTiledMapScenePrivate *self) {
  return self->m_minTileX;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_minTileX
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate10m_minTileX(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_minTileX = value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_minTileY
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate10m_minTileY(
    QGeoTiledMapScenePrivate *self) {
  return self->m_minTileY;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_minTileY
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate10m_minTileY(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_minTileY = value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_maxTileX
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate10m_maxTileX(
    QGeoTiledMapScenePrivate *self) {
  return self->m_maxTileX;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_maxTileX
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate10m_maxTileX(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_maxTileX = value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_maxTileY
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate10m_maxTileY(
    QGeoTiledMapScenePrivate *self) {
  return self->m_maxTileY;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_maxTileY
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate10m_maxTileY(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_maxTileY = value;
}

//  reads the data member int QGeoTiledMapScenePrivate::m_tileXWrapsBelow
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoTiledMapScenePrivate17m_tileXWrapsBelow(
    QGeoTiledMapScenePrivate *self) {
  return self->m_tileXWrapsBelow;
}

//  writes the data member int QGeoTiledMapScenePrivate::m_tileXWrapsBelow
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate17m_tileXWrapsBelow(
    QGeoTiledMapScenePrivate *self,
    int value) {
  self->m_tileXWrapsBelow = value;
}

//  reads the data member bool QGeoTiledMapScenePrivate::m_linearScaling
extern "C" Q_DECL_EXPORT
bool ritual_get_24QGeoTiledMapScenePrivate15m_linearScaling(
    QGeoTiledMapScenePrivate *self) {
  return self->m_linearScaling;
}

//  writes the data member bool QGeoTiledMapScenePrivate::m_linearScaling
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate15m_linearScaling(
    QGeoTiledMapScenePrivate *self,
    bool value) {
  self->m_linearScaling = value;
}

//  reads the data member bool QGeoTiledMapScenePrivate::m_dropTextures
extern "C" Q_DECL_EXPORT
bool ritual_get_24QGeoTiledMapScenePrivate14m_dropTextures(
    QGeoTiledMapScenePrivate *self) {
  return self->m_dropTextures;
}

//  writes the data member bool QGeoTiledMapScenePrivate::m_dropTextures
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate14m_dropTextures(
    QGeoTiledMapScenePrivate *self,
    bool value) {
  self->m_dropTextures = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<QGeoTileSpec>
//      QGeoTiledMapScenePrivate::m_visibleTiles
extern "C" Q_DECL_EXPORT
QSet<QGeoTileSpec> *ritual_get_24QGeoTiledMapScenePrivate14m_visibleTiles(
    QGeoTiledMapScenePrivate *self) {
  return &self->m_visibleTiles;
}

//  writes the data member QSet<QGeoTileSpec>
//      QGeoTiledMapScenePrivate::m_visibleTiles
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoTiledMapScenePrivate14m_visibleTiles(
    QGeoTiledMapScenePrivate *self,
    const QSet<QGeoTileSpec> *value) {
  self->m_visibleTiles = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/private/qabstractgeotilecache_p.h>

//  a QSharedPointer<QGeoTileTexture> Python holds (get)
extern "C" Q_DECL_EXPORT
QGeoTileTexture *ritual_get_QGeoTiledMapScenePrivate__qsp_QGeoTileTexture(
    QSharedPointer<QGeoTileTexture> *self) {
  return self->get();
}

//  a QSharedPointer<QGeoTileTexture> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QGeoTileTexture> *ritual_share_QGeoTiledMapScenePrivate__qsp_QGeoTileTexture(
    QGeoTileTexture *self) {
  return new QSharedPointer<QGeoTileTexture>(self);
}

//  a QSharedPointer<QGeoTileTexture> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoTiledMapScenePrivate__qsp_QGeoTileTexture(
    QSharedPointer<QGeoTileTexture> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQGeoTiledMapScenePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoTiledMapScenePrivate(
    QGeoTiledMapScenePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoTiledMapScenePrivate *>(self)->take(key, call);
}

//  the QMetaType of QGeoTiledMapScenePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoTiledMapScenePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoTiledMapScenePrivate>());
}
