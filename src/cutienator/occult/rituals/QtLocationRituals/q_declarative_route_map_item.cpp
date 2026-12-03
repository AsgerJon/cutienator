//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativeroutemapitem_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativeroutemapitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtLocation/qgeoroute.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtCore/qpoint.h>
#include <QtPositioning/qgeoshape.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapitembase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QDeclarativeRouteMapItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDeclarativeRouteMapItem : QDeclarativeRouteMapItem {
  using QDeclarativeRouteMapItem::setPath;
};

//  A QDeclarativeRouteMapItem that Python can take functions over in. Every QDeclarativeRouteMapItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativeRouteMapItemCall0)(const void *, const QList<QGeoCoordinate> *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall1)(const void *, QDeclarativeGeoMap *, QGeoMap *, int *);
typedef void * (*CuteQDeclarativeRouteMapItemCall2)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef bool (*CuteQDeclarativeRouteMapItemCall3)(const void *, const QPointF *, int *);
typedef const QGeoShape * (*CuteQDeclarativeRouteMapItemCall4)(const void *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall5)(const void *, const QGeoShape *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall6)(const void *, const QGeoMapViewportChangeEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall7)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall8)(const void *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall9)(const void *, const QGeoCoordinate *, const QPointF *, int *);
typedef void * (*CuteQDeclarativeRouteMapItemCall10)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall11)(const void *, int *);
typedef const QRectF * (*CuteQDeclarativeRouteMapItemCall12)(const void *, int *);
typedef const QRectF * (*CuteQDeclarativeRouteMapItemCall13)(const void *, int *);
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQDeclarativeRouteMapItemCall14)(const void *, int, int *);
#endif  // QT_CONFIG(im)
typedef bool (*CuteQDeclarativeRouteMapItemCall15)(const void *, int *);
typedef void * (*CuteQDeclarativeRouteMapItemCall16)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeRouteMapItemCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeRouteMapItemCall18)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall19)(const void *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall20)(const void *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall21)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall22)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(im)
typedef void (*CuteQDeclarativeRouteMapItemCall23)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQDeclarativeRouteMapItemCall24)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall25)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall26)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall27)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall28)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall29)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall30)(const void *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall31)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQDeclarativeRouteMapItemCall32)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQDeclarativeRouteMapItemCall33)(const void *, QTouchEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall34)(const void *, QHoverEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall35)(const void *, QHoverEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall36)(const void *, QHoverEvent *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeRouteMapItemCall37)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeRouteMapItemCall38)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeRouteMapItemCall39)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeRouteMapItemCall40)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQDeclarativeRouteMapItemCall41)(const void *, QQuickItem *, QEvent *, int *);
typedef void (*CuteQDeclarativeRouteMapItemCall42)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeRouteMapItemCall43)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeRouteMapItemCall44)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeRouteMapItemCall45)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeRouteMapItemCall46)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeRouteMapItemCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeRouteMapItemCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeRouteMapItem : public QDeclarativeRouteMapItem {
public:
  using QDeclarativeRouteMapItem::QDeclarativeRouteMapItem;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QDeclarativePolylineMapItem7setPathERK5QListI14QGeoCoordinateE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QDeclarativeGeoMapItemBase6setMapEP18QDeclarativeGeoMapP7QGeoMap")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QDeclarativeGeoMapItemBase22updateMapItemPaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QDeclarativeGeoMapItemBase8geoShapeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QDeclarativeGeoMapItemBase11setGeoShapeERK9QGeoShape")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QDeclarativeGeoMapItemBase20afterViewportChangedERK26QGeoMapViewportChangeEvent")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12updatePolishEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QDeclarativeGeoMapItemBase16setPositionOnMapERK14QGeoCoordinateRK7QPointF")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QDeclarativeGeoMapItemBase20afterChildrenChangedEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[13] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[16] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13keyPressEventEP9QKeyEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15keyReleaseEventEP9QKeyEvent")) {
      taken[22] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem12focusInEventEP11QFocusEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13focusOutEventEP11QFocusEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15mousePressEventEP11QMouseEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14mouseMoveEventEP11QMouseEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem17mouseReleaseEventEP11QMouseEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16mouseUngrabEventEv")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16touchUngrabEventEv")) {
      taken[31] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10wheelEventEP11QWheelEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10touchEventEP11QTouchEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverEnterEventEP11QHoverEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14hoverMoveEventEP11QHoverEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverLeaveEventEP11QHoverEvent")) {
      taken[36] = call;
      return true;
    }
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragEnterEventEP15QDragEnterEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem13dragMoveEventEP14QDragMoveEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem9dropEventEP10QDropEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem21childMouseEventFilterEPS_P6QEvent")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[42] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QDeclarativeRouteMapItem::setPath(const QList<QGeoCoordinate>
  //      &value)
  void setPath(const QList<QGeoCoordinate> &value) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall0 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall0>(taken[0]);
      cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeRouteMapItem::setPath(value);
  }

  //  void QDeclarativePolylineMapItem::setMap(QDeclarativeGeoMap
  //      *quickMap, QGeoMap *map)
  void setMap(QDeclarativeGeoMap *quickMap, QGeoMap *map) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall1 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall1>(taken[1]);
      cuteCall(this, quickMap, map, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePolylineMapItem::setMap(quickMap, map);
  }

  //  QSGNode *QDeclarativePolylineMapItem::updateMapItemPaintNode(QSGNode
  //      *a0, UpdatePaintNodeData *a1)
  QSGNode *updateMapItemPaintNode(
      QSGNode *a0,
      QQuickItem::UpdatePaintNodeData *a1) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall2 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return static_cast<QSGNode *>(cuteGiven);
    }
    return QDeclarativePolylineMapItem::updateMapItemPaintNode(a0, a1);
  }

  //  bool QDeclarativePolylineMapItem::contains(const QPointF &point)
  //      const
  bool contains(const QPointF &point) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall3 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDeclarativePolylineMapItem::contains(point);
  }

  //  const QGeoShape &QDeclarativePolylineMapItem::geoShape() const
  const QGeoShape &geoShape() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall4 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall4>(taken[4]);
      const QGeoShape * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativePolylineMapItem::geoShape();
  }

  //  void QDeclarativePolylineMapItem::setGeoShape(const QGeoShape &shape)
  void setGeoShape(const QGeoShape &shape) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall5 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall5>(taken[5]);
      cuteCall(this, &shape, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePolylineMapItem::setGeoShape(shape);
  }

  //  void QDeclarativePolylineMapItem::afterViewportChanged(const
  //      QGeoMapViewportChangeEvent &event)
  void afterViewportChanged(
      const QGeoMapViewportChangeEvent &event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall6 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall6>(taken[6]);
      cuteCall(this, &event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePolylineMapItem::afterViewportChanged(event);
  }

  //  void QDeclarativePolylineMapItem::geometryChange(const QRectF
  //      &newGeometry, const QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall7 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall7>(taken[7]);
      cuteCall(this, &newGeometry, &oldGeometry, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePolylineMapItem::geometryChange(newGeometry, oldGeometry);
  }

  //  void QDeclarativePolylineMapItem::updatePolish()
  void updatePolish() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall8 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePolylineMapItem::updatePolish();
  }

  //  void QDeclarativeGeoMapItemBase::setPositionOnMap(const
  //      QGeoCoordinate &coordinate, const QPointF &offset)
  void setPositionOnMap(
      const QGeoCoordinate &coordinate,
      const QPointF &offset) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall9 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall9>(taken[9]);
      cuteCall(this, &coordinate, &offset, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeGeoMapItemBase::setPositionOnMap(coordinate, offset);
  }

  //  QSGNode *QDeclarativeGeoMapItemBase::updatePaintNode(QSGNode *a0,
  //      UpdatePaintNodeData *a1)
  QSGNode *updatePaintNode(
      QSGNode *a0,
      QQuickItem::UpdatePaintNodeData *a1) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall10 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return static_cast<QSGNode *>(cuteGiven);
    }
    return QDeclarativeGeoMapItemBase::updatePaintNode(a0, a1);
  }

  //  void QDeclarativeGeoMapItemBase::afterChildrenChanged()
  void afterChildrenChanged() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall11 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeGeoMapItemBase::afterChildrenChanged();
  }

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall12 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall12>(taken[12]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall13 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall13>(taken[13]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::clipRect();
  }

#if QT_CONFIG(im)
  //  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall14 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall14>(taken[14]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

  //  bool QQuickItem::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall15 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::isTextureProvider();
  }

  //  QSGTextureProvider *QQuickItem::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall16 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTextureProvider *>(cuteGiven);
    }
    return QQuickItem::textureProvider();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickItem::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall17 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickItem::itemChange(ItemChange a0, const ItemChangeData &a1)
  void itemChange(
      QQuickItem::ItemChange a0,
      const QQuickItem::ItemChangeData &a1) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall18 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall18>(taken[18]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::itemChange(a0, a1);
  }

  //  void QQuickItem::classBegin()
  void classBegin() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall19 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::classBegin();
  }

  //  void QQuickItem::componentComplete()
  void componentComplete() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall20 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall20>(taken[20]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::componentComplete();
  }

  //  void QQuickItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall21 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyPressEvent(event);
  }

  //  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall22 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyReleaseEvent(event);
  }

#if QT_CONFIG(im)
  //  void QQuickItem::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall23 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall23>(taken[23]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall24 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall24>(taken[24]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall25 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall25>(taken[25]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall26 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mousePressEvent(event);
  }

  //  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall27 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseMoveEvent(event);
  }

  //  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall28 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseReleaseEvent(event);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall29 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall30 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall30>(taken[30]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

  //  void QQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall31 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall31>(taken[31]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchUngrabEvent();
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickItem::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall32 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QQuickItem::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall33 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchEvent(event);
  }

  //  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall34 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverEnterEvent(event);
  }

  //  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall35 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverMoveEvent(event);
  }

  //  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall36 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverLeaveEvent(event);
  }

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall37 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall37>(taken[37]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragMoveEvent(QDragMoveEvent *a0)
  void dragMoveEvent(QDragMoveEvent *a0) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall38 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall38>(taken[38]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragMoveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragLeaveEvent(QDragLeaveEvent *a0)
  void dragLeaveEvent(QDragLeaveEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall39 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragLeaveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall40 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall40>(taken[40]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dropEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

  //  bool QQuickItem::childMouseEventFilter(QQuickItem *a0, QEvent *a1)
  bool childMouseEventFilter(QQuickItem *a0, QEvent *a1) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall41 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall41>(taken[41]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  void QQuickItem::releaseResources()
  void releaseResources() override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall42 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall42>(taken[42]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::releaseResources();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall43 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall44 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall45 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall46 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall47 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall47>(taken[47]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQDeclarativeRouteMapItemCall48 cuteCall = reinterpret_cast<CuteQDeclarativeRouteMapItemCall48>(taken[48]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QDeclarativeRouteMapItem::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QDeclarativeRouteMapItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeRouteMapItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QDeclarativeRouteMapItem10metaObjectEv(
    const QDeclarativeRouteMapItem *self) {
  return self->metaObject();
}

//  void *QDeclarativeRouteMapItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QDeclarativeRouteMapItem11qt_metacastEPKc(
    QDeclarativeRouteMapItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeRouteMapItem::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QDeclarativeRouteMapItem11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeRouteMapItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeRouteMapItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QDeclarativeRouteMapItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeRouteMapItem::tr(s, c, n));
}

//  QDeclarativeRouteMapItem::QDeclarativeRouteMapItem(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeRouteMapItem *ritual_ZN24QDeclarativeRouteMapItemC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQDeclarativeRouteMapItem(parent);
}

//  QDeclarativeRouteMapItem::~QDeclarativeRouteMapItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QDeclarativeRouteMapItemD1Ev(
    QDeclarativeRouteMapItem *self) {
  delete self;
}

//  QGeoRoute QDeclarativeRouteMapItem::route() const
extern "C" Q_DECL_EXPORT
QGeoRoute *ritual_ZNK24QDeclarativeRouteMapItem5routeEv(
    const QDeclarativeRouteMapItem *self) {
  return new QGeoRoute(self->route());
}

//  void QDeclarativeRouteMapItem::setRoute(const QGeoRoute &route)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QDeclarativeRouteMapItem8setRouteERK9QGeoRoute(
    QDeclarativeRouteMapItem *self,
    const QGeoRoute *route) {
  self->setRoute(*route);
}

//  void QDeclarativeRouteMapItem::routeChanged(const QGeoRoute &route)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QDeclarativeRouteMapItem12routeChangedERK9QGeoRoute(
    QDeclarativeRouteMapItem *self,
    const QGeoRoute *route) {
  self->routeChanged(*route);
}

//  void QDeclarativeRouteMapItem::updateRoutePath()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QDeclarativeRouteMapItem15updateRoutePathEv(
    QDeclarativeRouteMapItem *self) {
  self->updateRoutePath();
}

//  void QDeclarativeRouteMapItem::setPath(const QList<QGeoCoordinate>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QDeclarativeRouteMapItem7setPathERK5QListI14QGeoCoordinateE(
    QDeclarativeRouteMapItem *self,
    const QList<QGeoCoordinate> *value) {
  self->setPath(*value);
}

//  a Python function taken by a CuteQDeclarativeRouteMapItem, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeRouteMapItem(
    QDeclarativeRouteMapItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeRouteMapItem *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeRouteMapItem, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeRouteMapItem() {
  return &QDeclarativeRouteMapItem::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QGeoRoute QDeclarativeRouteMapItem::route_
extern "C" Q_DECL_EXPORT
QGeoRoute *ritual_get_24QDeclarativeRouteMapItem6route_(
    QDeclarativeRouteMapItem *self) {
  return &self->route_;
}

//  writes the data member QGeoRoute QDeclarativeRouteMapItem::route_
extern "C" Q_DECL_EXPORT
void ritual_set_24QDeclarativeRouteMapItem6route_(
    QDeclarativeRouteMapItem *self,
    const QGeoRoute *value) {
  self->route_ = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QDeclarativeRouteMapItem::setPath(const QList<QGeoCoordinate>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QDeclarativeRouteMapItem7setPathERK5QListI14QGeoCoordinateE(
    QDeclarativeRouteMapItem *self,
    const QList<QGeoCoordinate> *value) {
  static_cast<OwnQDeclarativeRouteMapItem *>(self)->OwnQDeclarativeRouteMapItem::setPath(
      *value);
}
