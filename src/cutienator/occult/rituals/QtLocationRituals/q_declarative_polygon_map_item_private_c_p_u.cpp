//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativepolygonmapitem_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativepolygonmapitem_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativegeomapitemutils_p.h>
#include <QtCore/QPointF>
#include <QtGui/QMatrix4x4>
#include <QtGui/QPainterPath>
#include <QtGui/QPainterPathStroker>
#include <QtPositioning/QGeoCoordinate>
#include <QtPositioning/private/qclipperutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/quickmapitems/qdeclarativegeomapitemutils.cpp, line 195, as _ZN27QDeclarativeGeoMapItemUtils17greaterCirclePathERK5QListI14QGeoCoordinateENS_21greaterCirclePathFormEi
namespace QDeclarativeGeoMapItemUtils {
inline QList<QGeoCoordinate> greaterCirclePath(const QList<QGeoCoordinate> &cornerPoints,
                                        greaterCirclePathForm form, int N)
{
    QList<QGeoCoordinate> path;
    if (cornerPoints.empty())
        return path;
    path.reserve(N);
    //If the path has to be closed we include the first coordinate again at the end of the procedure
    qsizetype lineCount = cornerPoints.size() - ((form == OpenPath) ? 1 : 0);
    for (qsizetype i = 0; i < lineCount; i++) {
        path.append(cornerPoints.at(i));
        const double p_lat = cornerPoints.at(i).latitude() / 180.0 * M_PI; //latitude point p in rad
        const double p_lon = cornerPoints.at(i).longitude() / 180.0 * M_PI; //longitude point p in rad
        const double q_lat = cornerPoints.at((i + 1) % cornerPoints.size()).latitude() / 180.0 * M_PI; //latitude point q in rad
        const double q_lon = cornerPoints.at((i + 1) % cornerPoints.size()).longitude() / 180.0 * M_PI;//longitude point q in rad

        const double c_p_lat = cos(p_lat);
        const double c_p_lon = cos(p_lon);
        const double s_p_lat = sin(p_lat);
        const double s_p_lon = sin(p_lon);
        const double c_q_lat = cos(q_lat);
        const double c_q_lon = cos(q_lon);
        const double s_q_lat = sin(q_lat);
        const double s_q_lon = sin(q_lon);

        const QDoubleVector3D p(c_p_lat * c_p_lon,
                                c_p_lat * s_p_lon,
                                s_p_lat);
        const QDoubleVector3D q(c_q_lat * c_q_lon,
                                c_q_lat * s_q_lon,
                                s_q_lat);
        const double qp = QDoubleVector3D::dotProduct(q, p); //scalar product of q p

        if (qp <= -1.0 || qp >= 1.0)
            continue;

        // the path from q to p will be parametrized as a combination of points p and q:
        // x = s*p + t*q.
        // We will then directly calculate the latitude and longitude of the interpolated point x
        // from the latitude and longitude of cornerpoints q and p.
        // The parameters s and t depend on each other to ensure that x is located on the
        // surface of the earth: s*s + 2*s*t*qp + t*t = 1
        // Their minimum value is 0, as negative values indicate a path that goes around earth
        // long way. Their maximum value follows as
        const double paramMax = sqrt(1 / (1 - qp * qp));

        double t = 0.0;
        for (int sign = 1; sign > -2.0; sign -= 2.0) {
            for (; t <= paramMax && t >= 0.0; t += sign * paramMax / N / 2) {
                // dependence between s and t requires a plus/minus
                // therefore we solve this equation two times with sign = -1/+1
                const double s = - t * qp + sign * sqrt(t * t * (qp * qp - 1.0) + 1.0);
                if (s < 0.0) //s > paramMax will never happen. If s < 0 we are done.
                    break;
                const double lat = asin(s * s_p_lat + t * s_q_lat);
                const double lon = atan2(s * c_p_lat * s_p_lon + t * c_q_lat * s_q_lon,
                                         s * c_p_lat * c_p_lon + t * c_q_lat * c_q_lon);
                path.append(QGeoCoordinate(lat * 180.0 / M_PI, lon * 180.0 / M_PI));
            }
            t -= paramMax / N / 2;
        }
    }
    if (form == OpenPath)
        path.append(cornerPoints.last());
    path.squeeze();
    return path;
}
}  // namespace QDeclarativeGeoMapItemUtils
//  -----------------------------------------------------------------------

//  A QDeclarativePolygonMapItemPrivateCPU that Python can take functions over in. Every QDeclarativePolygonMapItemPrivateCPU
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall0)(const void *, int *);
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall1)(const void *, int *);
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall2)(const void *, int *);
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall3)(const void *, int *);
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall4)(const void *, int *);
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall5)(const void *, int *);
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall6)(const void *, int *);
typedef void (*CuteQDeclarativePolygonMapItemPrivateCPUCall7)(const void *, int *);
typedef void * (*CuteQDeclarativePolygonMapItemPrivateCPUCall8)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef bool (*CuteQDeclarativePolygonMapItemPrivateCPUCall9)(const void *, const QPointF *, int *);
class CuteQDeclarativePolygonMapItemPrivateCPU : public QDeclarativePolygonMapItemPrivateCPU {
public:
  using QDeclarativePolygonMapItemPrivateCPU::QDeclarativePolygonMapItemPrivateCPU;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate23onLinePropertiesChangedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate24markSourceDirtyAndUpdateEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate20afterViewportChangedEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate8onMapSetEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate20onGeoGeometryChangedEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate20onGeoGeometryUpdatedEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate21onItemGeometryChangedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate12updatePolishEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDeclarativePolygonMapItemPrivate22updateMapItemPaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK33QDeclarativePolygonMapItemPrivate8containsERK7QPointF")) {
      taken[9] = call;
      return true;
    }
    return false;
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::onLinePropertiesChanged()
  void onLinePropertiesChanged() override {
    if (taken[0]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall0 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::onLinePropertiesChanged();
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::markSourceDirtyAndUpdate()
  void markSourceDirtyAndUpdate() override {
    if (taken[1]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall1 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::markSourceDirtyAndUpdate();
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::afterViewportChanged()
  void afterViewportChanged() override {
    if (taken[2]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall2 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::afterViewportChanged();
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::onMapSet()
  void onMapSet() override {
    if (taken[3]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall3 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::onMapSet();
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryChanged()
  void onGeoGeometryChanged() override {
    if (taken[4]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall4 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryChanged();
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryUpdated()
  void onGeoGeometryUpdated() override {
    if (taken[5]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall5 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryUpdated();
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::onItemGeometryChanged()
  void onItemGeometryChanged() override {
    if (taken[6]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall6 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::onItemGeometryChanged();
  }

  //  void QDeclarativePolygonMapItemPrivateCPU::updatePolish()
  void updatePolish() override {
    if (taken[7]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall7 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePolygonMapItemPrivateCPU::updatePolish();
  }

  //  QSGNode
  //      *QDeclarativePolygonMapItemPrivateCPU::updateMapItemPaintNode(QSG
  //      Node *oldNode, QQuickItem::UpdatePaintNodeData *data)
  QSGNode *updateMapItemPaintNode(
      QSGNode *oldNode,
      QQuickItem::UpdatePaintNodeData *data) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall8 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall8>(taken[8]);
      void * given = call(this, oldNode, data, &handled);
      if (handled) return static_cast<QSGNode *>(given);
    }
    return QDeclarativePolygonMapItemPrivateCPU::updateMapItemPaintNode(oldNode, data);
  }

  //  bool QDeclarativePolygonMapItemPrivateCPU::contains(const QPointF
  //      &point) const
  bool contains(const QPointF &point) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQDeclarativePolygonMapItemPrivateCPUCall9 call = reinterpret_cast<CuteQDeclarativePolygonMapItemPrivateCPUCall9>(taken[9]);
      bool given = call(this, &point, &handled);
      if (handled) return given;
    }
    return QDeclarativePolygonMapItemPrivateCPU::contains(point);
  }
};

//  QDeclarativePolygonMapItemPrivateCPU::~QDeclarativePolygonMapItemPrivateC
//      PU()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPUD1Ev(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  delete self;
}

//  void QDeclarativePolygonMapItemPrivateCPU::onLinePropertiesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU23onLinePropertiesChangedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->onLinePropertiesChanged();
}

//  void QDeclarativePolygonMapItemPrivateCPU::markSourceDirtyAndUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU24markSourceDirtyAndUpdateEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->markSourceDirtyAndUpdate();
}

//  void QDeclarativePolygonMapItemPrivateCPU::afterViewportChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU20afterViewportChangedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->afterViewportChanged();
}

//  void QDeclarativePolygonMapItemPrivateCPU::onMapSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU8onMapSetEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->onMapSet();
}

//  void QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU20onGeoGeometryChangedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->onGeoGeometryChanged();
}

//  void QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU20onGeoGeometryUpdatedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->onGeoGeometryUpdated();
}

//  void QDeclarativePolygonMapItemPrivateCPU::onItemGeometryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU21onItemGeometryChangedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->onItemGeometryChanged();
}

//  void QDeclarativePolygonMapItemPrivateCPU::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU12updatePolishEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->updatePolish();
}

//  QSGNode
//      *QDeclarativePolygonMapItemPrivateCPU::updateMapItemPaintNode(QSGNode
//      *oldNode, QQuickItem::UpdatePaintNodeData *data)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN36QDeclarativePolygonMapItemPrivateCPU22updateMapItemPaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QDeclarativePolygonMapItemPrivateCPU *self,
    QSGNode *oldNode,
    QQuickItem::UpdatePaintNodeData *data) {
  return self->updateMapItemPaintNode(oldNode, data);
}

//  bool QDeclarativePolygonMapItemPrivateCPU::contains(const QPointF &point)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK36QDeclarativePolygonMapItemPrivateCPU8containsERK7QPointF(
    const QDeclarativePolygonMapItemPrivateCPU *self,
    const QPointF *point) {
  return self->contains(*point);
}

//  a Python function taken by a CuteQDeclarativePolygonMapItemPrivateCPU,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativePolygonMapItemPrivateCPU(
    QDeclarativePolygonMapItemPrivateCPU *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativePolygonMapItemPrivateCPU *>(self)->take(key, call);
}

//  void QDeclarativePolygonMapItemPrivateCPU::onLinePropertiesChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU23onLinePropertiesChangedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->QDeclarativePolygonMapItemPrivateCPU::onLinePropertiesChanged();
}

//  void QDeclarativePolygonMapItemPrivateCPU::markSourceDirtyAndUpdate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU24markSourceDirtyAndUpdateEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->QDeclarativePolygonMapItemPrivateCPU::markSourceDirtyAndUpdate();
}

//  void QDeclarativePolygonMapItemPrivateCPU::afterViewportChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU20afterViewportChangedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->QDeclarativePolygonMapItemPrivateCPU::afterViewportChanged();
}

//  void QDeclarativePolygonMapItemPrivateCPU::onItemGeometryChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU21onItemGeometryChangedEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->QDeclarativePolygonMapItemPrivateCPU::onItemGeometryChanged();
}

//  void QDeclarativePolygonMapItemPrivateCPU::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU12updatePolishEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->QDeclarativePolygonMapItemPrivateCPU::updatePolish();
}

//  QSGNode
//      *QDeclarativePolygonMapItemPrivateCPU::updateMapItemPaintNode(QSGNode
//      *oldNode, QQuickItem::UpdatePaintNodeData *data)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU22updateMapItemPaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QDeclarativePolygonMapItemPrivateCPU *self,
    QSGNode *oldNode,
    QQuickItem::UpdatePaintNodeData *data) {
  return self->QDeclarativePolygonMapItemPrivateCPU::updateMapItemPaintNode(
      oldNode,
      data);
}

//  bool QDeclarativePolygonMapItemPrivateCPU::contains(const QPointF &point)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK36QDeclarativePolygonMapItemPrivateCPU8containsERK7QPointF(
    const QDeclarativePolygonMapItemPrivateCPU *self,
    const QPointF *point) {
  return self->QDeclarativePolygonMapItemPrivateCPU::contains(*point);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickShape *
//      QDeclarativePolygonMapItemPrivateCPU::m_shape
extern "C" Q_DECL_EXPORT
QQuickShape *ritual_get_36QDeclarativePolygonMapItemPrivateCPU7m_shape(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  return self->m_shape;
}

//  writes the data member QQuickShape *
//      QDeclarativePolygonMapItemPrivateCPU::m_shape
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativePolygonMapItemPrivateCPU7m_shape(
    QDeclarativePolygonMapItemPrivateCPU *self,
    QQuickShape *value) {
  self->m_shape = value;
}

//  reads the data member QQuickShapePath *
//      QDeclarativePolygonMapItemPrivateCPU::m_shapePath
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_get_36QDeclarativePolygonMapItemPrivateCPU11m_shapePath(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  return self->m_shapePath;
}

//  writes the data member QQuickShapePath *
//      QDeclarativePolygonMapItemPrivateCPU::m_shapePath
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativePolygonMapItemPrivateCPU11m_shapePath(
    QDeclarativePolygonMapItemPrivateCPU *self,
    QQuickShapePath *value) {
  self->m_shapePath = value;
}

//  reads the data member QDeclarativeGeoMapPainterPath *
//      QDeclarativePolygonMapItemPrivateCPU::m_painterPath
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapPainterPath *ritual_get_36QDeclarativePolygonMapItemPrivateCPU13m_painterPath(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  return self->m_painterPath;
}

//  writes the data member QDeclarativeGeoMapPainterPath *
//      QDeclarativePolygonMapItemPrivateCPU::m_painterPath
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativePolygonMapItemPrivateCPU13m_painterPath(
    QDeclarativePolygonMapItemPrivateCPU *self,
    QDeclarativeGeoMapPainterPath *value) {
  self->m_painterPath = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDeclarativePolygonMapItemPrivateCPU::QDeclarativePolygonMapItemPrivateCP
//      U(QDeclarativePolygonMapItem &polygon)
extern "C" Q_DECL_EXPORT
QDeclarativePolygonMapItemPrivateCPU *ritual_ZN36QDeclarativePolygonMapItemPrivateCPUC1ER26QDeclarativePolygonMapItem(
    QDeclarativePolygonMapItem *polygon) {
  return new CuteQDeclarativePolygonMapItemPrivateCPU(*polygon);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtPositioning/QtPositioning>
#include <QtPositioning/private/qdoublevector2d_p.h>
#include <QtCore/qlist.h>

//  void QDeclarativePolygonMapItemPrivateCPU::regenerateCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU15regenerateCacheEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->regenerateCache();
}

//  void QDeclarativePolygonMapItemPrivateCPU::updateCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativePolygonMapItemPrivateCPU11updateCacheEv(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  self->updateCache();
}

//  reads the data member QList<QList<QDoubleVector2D>>
//      QDeclarativePolygonMapItemPrivateCPU::m_geopathProjected
extern "C" Q_DECL_EXPORT
QList<QList<QDoubleVector2D>> *ritual_get_36QDeclarativePolygonMapItemPrivateCPU18m_geopathProjected(
    QDeclarativePolygonMapItemPrivateCPU *self) {
  return &self->m_geopathProjected;
}

//  writes the data member QList<QList<QDoubleVector2D>>
//      QDeclarativePolygonMapItemPrivateCPU::m_geopathProjected
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativePolygonMapItemPrivateCPU18m_geopathProjected(
    QDeclarativePolygonMapItemPrivateCPU *self,
    const QList<QList<QDoubleVector2D>> *value) {
  self->m_geopathProjected = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDeclarativePolygonMapItemPrivateCPU, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDeclarativePolygonMapItemPrivateCPU() {
  return new QMetaType(QMetaType::fromType<QDeclarativePolygonMapItemPrivateCPU>());
}
