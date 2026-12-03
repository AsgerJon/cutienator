//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/linechartitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_line_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/linechartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  Only a class built on LineChartItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnLineChartItem : LineChartItem {
  using LineChartItem::updateGeometry;
  using LineChartItem::mousePressEvent;
  using LineChartItem::hoverEnterEvent;
  using LineChartItem::hoverMoveEvent;
  using LineChartItem::hoverLeaveEvent;
  using LineChartItem::mouseReleaseEvent;
  using LineChartItem::mouseDoubleClickEvent;
};

//  A LineChartItem that Python can take functions over in. Every LineChartItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteLineChartItemCall0)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall1)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteLineChartItemCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall3)(const void *, int *);
typedef void (*CuteLineChartItemCall4)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall5)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall6)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall7)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall8)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall9)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall10)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void * (*CuteLineChartItemCall11)(const void *, int *);
typedef void (*CuteLineChartItemCall12)(const void *, int *);
typedef void (*CuteLineChartItemCall13)(const void *, const QList<QPointF> *, const QList<QPointF> *, int, int *);
typedef void (*CuteLineChartItemCall14)(const void *, int *);
typedef void (*CuteLineChartItemCall15)(const void *, int *);
typedef void (*CuteLineChartItemCall16)(const void *, int *);
typedef void (*CuteLineChartItemCall17)(const void *, ChartPresenter *, int *);
typedef void (*CuteLineChartItemCall18)(const void *, ChartThemeManager *, int *);
typedef void (*CuteLineChartItemCall19)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall20)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteLineChartItemCall21)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLineChartItemCall22)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLineChartItemCall23)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLineChartItemCall24)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLineChartItemCall25)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteLineChartItemCall26)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall27)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall28)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall29)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall30)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall31)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteLineChartItemCall32)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteLineChartItemCall33)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall34)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall35)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall36)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall37)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall38)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall39)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall40)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall41)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall42)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall43)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall44)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall45)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall46)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall47)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteLineChartItemCall48)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteLineChartItemCall49)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteLineChartItemCall50)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteLineChartItemCall51)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteLineChartItemCall52)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteLineChartItem : public LineChartItem {
public:
  using LineChartItem::LineChartItem;
  void *taken[53] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7XYChart19handleSeriesUpdatedEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7XYChart14updateGeometryEv")) {
      taken[4] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK12ChartElement9animationEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9ChartItem19handleDomainUpdatedEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7XYChart11updateChartERK5QListI7QPointFES4_i")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7XYChart13updateGlChartEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7XYChart14refreshGlChartEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9ChartItem7cleanupEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement12setPresenterEP14ChartPresenter")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement15setThemeManagerEP17ChartThemeManager")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement10setDataSetEP12ChartDataSet")) {
      taken[19] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  QRectF LineChartItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteLineChartItemCall0 cuteCall = reinterpret_cast<CuteLineChartItemCall0>(taken[0]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return LineChartItem::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LineChartItem::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteLineChartItemCall1 cuteCall = reinterpret_cast<CuteLineChartItemCall1>(taken[1]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath LineChartItem::shape() const
  QPainterPath shape() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteLineChartItemCall2 cuteCall = reinterpret_cast<CuteLineChartItemCall2>(taken[2]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return LineChartItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

  //  void LineChartItem::handleSeriesUpdated()
  void handleSeriesUpdated() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteLineChartItemCall3 cuteCall = reinterpret_cast<CuteLineChartItemCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::handleSeriesUpdated();
  }

  //  void LineChartItem::updateGeometry()
  void updateGeometry() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteLineChartItemCall4 cuteCall = reinterpret_cast<CuteLineChartItemCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::updateGeometry();
  }

#if QT_CONFIG(graphicsview)
  //  void LineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteLineChartItemCall5 cuteCall = reinterpret_cast<CuteLineChartItemCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteLineChartItemCall6 cuteCall = reinterpret_cast<CuteLineChartItemCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteLineChartItemCall7 cuteCall = reinterpret_cast<CuteLineChartItemCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteLineChartItemCall8 cuteCall = reinterpret_cast<CuteLineChartItemCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseReleaseEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteLineChartItemCall9 cuteCall = reinterpret_cast<CuteLineChartItemCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void LineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteLineChartItemCall10 cuteCall = reinterpret_cast<CuteLineChartItemCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    LineChartItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

  //  ChartAnimation *XYChart::animation() const
  ChartAnimation *animation() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteLineChartItemCall11 cuteCall = reinterpret_cast<CuteLineChartItemCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<ChartAnimation *>(cuteGiven);
    }
    return XYChart::animation();
  }

  //  void XYChart::handleDomainUpdated()
  void handleDomainUpdated() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteLineChartItemCall12 cuteCall = reinterpret_cast<CuteLineChartItemCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    XYChart::handleDomainUpdated();
  }

  //  void XYChart::updateChart(const QList<QPointF> &oldPoints, const
  //      QList<QPointF> &newPoints, int index)
  void updateChart(
      const QList<QPointF> &oldPoints,
      const QList<QPointF> &newPoints,
      int index) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteLineChartItemCall13 cuteCall = reinterpret_cast<CuteLineChartItemCall13>(taken[13]);
      cuteCall(this, &oldPoints, &newPoints, index, &cuteHandled);
      if (cuteHandled) return;
    }
    XYChart::updateChart(oldPoints, newPoints, index);
  }

  //  void XYChart::updateGlChart()
  void updateGlChart() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteLineChartItemCall14 cuteCall = reinterpret_cast<CuteLineChartItemCall14>(taken[14]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    XYChart::updateGlChart();
  }

  //  void XYChart::refreshGlChart()
  void refreshGlChart() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteLineChartItemCall15 cuteCall = reinterpret_cast<CuteLineChartItemCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    XYChart::refreshGlChart();
  }

  //  void ChartItem::cleanup()
  void cleanup() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteLineChartItemCall16 cuteCall = reinterpret_cast<CuteLineChartItemCall16>(taken[16]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartItem::cleanup();
  }

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteLineChartItemCall17 cuteCall = reinterpret_cast<CuteLineChartItemCall17>(taken[17]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteLineChartItemCall18 cuteCall = reinterpret_cast<CuteLineChartItemCall18>(taken[18]);
      cuteCall(this, manager, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteLineChartItemCall19 cuteCall = reinterpret_cast<CuteLineChartItemCall19>(taken[19]);
      cuteCall(this, dataSet, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setDataSet(dataSet);
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteLineChartItemCall20 cuteCall = reinterpret_cast<CuteLineChartItemCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsObject::event(ev);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteLineChartItemCall21 cuteCall = reinterpret_cast<CuteLineChartItemCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteLineChartItemCall22 cuteCall = reinterpret_cast<CuteLineChartItemCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteLineChartItemCall23 cuteCall = reinterpret_cast<CuteLineChartItemCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteLineChartItemCall24 cuteCall = reinterpret_cast<CuteLineChartItemCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteLineChartItemCall25 cuteCall = reinterpret_cast<CuteLineChartItemCall25>(taken[25]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteLineChartItemCall26 cuteCall = reinterpret_cast<CuteLineChartItemCall26>(taken[26]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteLineChartItemCall27 cuteCall = reinterpret_cast<CuteLineChartItemCall27>(taken[27]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteLineChartItemCall28 cuteCall = reinterpret_cast<CuteLineChartItemCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::contains(point);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::collidesWithItem(const QGraphicsItem *other,
  //      Qt::ItemSelectionMode mode) const
  bool collidesWithItem(
      const QGraphicsItem *other,
      Qt::ItemSelectionMode mode) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteLineChartItemCall29 cuteCall = reinterpret_cast<CuteLineChartItemCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, other, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithItem(other, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::collidesWithPath(const QPainterPath &path,
  //      Qt::ItemSelectionMode mode) const
  bool collidesWithPath(
      const QPainterPath &path,
      Qt::ItemSelectionMode mode) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteLineChartItemCall30 cuteCall = reinterpret_cast<CuteLineChartItemCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteLineChartItemCall31 cuteCall = reinterpret_cast<CuteLineChartItemCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteLineChartItemCall32 cuteCall = reinterpret_cast<CuteLineChartItemCall32>(taken[32]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteLineChartItemCall33 cuteCall = reinterpret_cast<CuteLineChartItemCall33>(taken[33]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::type();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEventFilter(QGraphicsItem *watched, QEvent
  //      *event)
  bool sceneEventFilter(QGraphicsItem *watched, QEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteLineChartItemCall34 cuteCall = reinterpret_cast<CuteLineChartItemCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteLineChartItemCall35 cuteCall = reinterpret_cast<CuteLineChartItemCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
  //      *event)
  void contextMenuEvent(QGraphicsSceneContextMenuEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteLineChartItemCall36 cuteCall = reinterpret_cast<CuteLineChartItemCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::contextMenuEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragEnterEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragEnterEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteLineChartItemCall37 cuteCall = reinterpret_cast<CuteLineChartItemCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragLeaveEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragLeaveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteLineChartItemCall38 cuteCall = reinterpret_cast<CuteLineChartItemCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteLineChartItemCall39 cuteCall = reinterpret_cast<CuteLineChartItemCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteLineChartItemCall40 cuteCall = reinterpret_cast<CuteLineChartItemCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteLineChartItemCall41 cuteCall = reinterpret_cast<CuteLineChartItemCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteLineChartItemCall42 cuteCall = reinterpret_cast<CuteLineChartItemCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteLineChartItemCall43 cuteCall = reinterpret_cast<CuteLineChartItemCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteLineChartItemCall44 cuteCall = reinterpret_cast<CuteLineChartItemCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteLineChartItemCall45 cuteCall = reinterpret_cast<CuteLineChartItemCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteLineChartItemCall46 cuteCall = reinterpret_cast<CuteLineChartItemCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteLineChartItemCall47 cuteCall = reinterpret_cast<CuteLineChartItemCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::inputMethodEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteLineChartItemCall48 cuteCall = reinterpret_cast<CuteLineChartItemCall48>(taken[48]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::itemChange(GraphicsItemChange change, const
  //      QVariant &value)
  QVariant itemChange(
      QGraphicsItem::GraphicsItemChange change,
      const QVariant &value) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteLineChartItemCall49 cuteCall = reinterpret_cast<CuteLineChartItemCall49>(taken[49]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteLineChartItemCall50 cuteCall = reinterpret_cast<CuteLineChartItemCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, static_cast<int>(extension), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::supportsExtension(extension);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::setExtension(Extension extension, const QVariant
  //      &variant)
  void setExtension(
      QGraphicsItem::Extension extension,
      const QVariant &variant) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteLineChartItemCall51 cuteCall = reinterpret_cast<CuteLineChartItemCall51>(taken[51]);
      cuteCall(this, static_cast<int>(extension), &variant, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteLineChartItemCall52 cuteCall = reinterpret_cast<CuteLineChartItemCall52>(taken[52]);
      const QVariant * cuteGiven = cuteCall(this, &variant, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::extension(variant);
  }
#endif  // QT_CONFIG(graphicsview)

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
    return cuteClassMeta ? cuteClassMeta : LineChartItem::metaObject();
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
    return LineChartItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *LineChartItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13LineChartItem10metaObjectEv(
    const LineChartItem *self) {
  return self->metaObject();
}

//  void *LineChartItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13LineChartItem11qt_metacastEPKc(
    LineChartItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int LineChartItem::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13LineChartItem11qt_metacallEN11QMetaObject4CallEiPPv(
    LineChartItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString LineChartItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13LineChartItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(LineChartItem::tr(s, c, n));
}

//  LineChartItem::LineChartItem(QLineSeries *series, QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
LineChartItem *ritual_ZN13LineChartItemC1EP11QLineSeriesP13QGraphicsItem(
    QLineSeries *series,
    QGraphicsItem *item) {
  return new CuteLineChartItem(series, item);
}

//  LineChartItem::~LineChartItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItemD1Ev(LineChartItem *self) {
  delete self;
}

//  QRectF LineChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13LineChartItem12boundingRectEv(
    const LineChartItem *self) {
  return new QRectF(self->boundingRect());
}

//  void LineChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    LineChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  QPainterPath LineChartItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13LineChartItem5shapeEv(const LineChartItem *self) {
  return new QPainterPath(self->shape());
}

//  QPainterPath LineChartItem::path() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13LineChartItem4pathEv(const LineChartItem *self) {
  return new QPainterPath(self->path());
}

//  void LineChartItem::handleSeriesUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem19handleSeriesUpdatedEv(LineChartItem *self) {
  self->handleSeriesUpdated();
}

//  void LineChartItem::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem14updateGeometryEv(LineChartItem *self) {
  self->updateGeometry();
}

//  void LineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    LineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void LineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    LineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverEnterEvent(event);
}

//  void LineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    LineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverMoveEvent(event);
}

//  void LineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    LineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverLeaveEvent(event);
}

//  void LineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    LineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void LineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    LineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  void LineChartItem::suppressPoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem14suppressPointsEv(LineChartItem *self) {
  self->suppressPoints();
}

//  void LineChartItem::forceChartType(QChart::ChartType chartType)
extern "C" Q_DECL_EXPORT
void ritual_ZN13LineChartItem14forceChartTypeEN6QChart9ChartTypeE(
    LineChartItem *self,
    QChart::ChartType chartType) {
  self->forceChartType(chartType);
}

//  a Python function taken by a CuteLineChartItem, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_LineChartItem(
    LineChartItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteLineChartItem *>(self)->take(key, call);
}

//  the method list moc wrote for LineChartItem, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_LineChartItem() {
  return &LineChartItem::staticMetaObject;
}

//  QRectF LineChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK13LineChartItem12boundingRectEv(
    const LineChartItem *self) {
  return new QRectF(self->LineChartItem::boundingRect());
}

//  void LineChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    LineChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->LineChartItem::paint(painter, option, widget);
}

//  QPainterPath LineChartItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK13LineChartItem5shapeEv(
    const LineChartItem *self) {
  return new QPainterPath(self->LineChartItem::shape());
}

//  void LineChartItem::handleSeriesUpdated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem19handleSeriesUpdatedEv(
    LineChartItem *self) {
  self->LineChartItem::handleSeriesUpdated();
}

//  void LineChartItem::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem14updateGeometryEv(LineChartItem *self) {
  static_cast<OwnLineChartItem *>(self)->OwnLineChartItem::updateGeometry();
}

//  void LineChartItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    LineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnLineChartItem *>(self)->OwnLineChartItem::mousePressEvent(
      event);
}

//  void LineChartItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    LineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnLineChartItem *>(self)->OwnLineChartItem::hoverEnterEvent(
      event);
}

//  void LineChartItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    LineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnLineChartItem *>(self)->OwnLineChartItem::hoverMoveEvent(
      event);
}

//  void LineChartItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    LineChartItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnLineChartItem *>(self)->OwnLineChartItem::hoverLeaveEvent(
      event);
}

//  void LineChartItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    LineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnLineChartItem *>(self)->OwnLineChartItem::mouseReleaseEvent(
      event);
}

//  void LineChartItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13LineChartItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    LineChartItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnLineChartItem *>(self)->OwnLineChartItem::mouseDoubleClickEvent(
      event);
}

#endif  // QT_CONFIG(charts_line_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_line_chart)
#include <QtGui/qpen.h>
#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>

//  reads the data member QLineSeries * LineChartItem::m_series
extern "C" Q_DECL_EXPORT
QLineSeries *ritual_get_13LineChartItem8m_series(LineChartItem *self) {
  return self->m_series;
}

//  writes the data member QLineSeries * LineChartItem::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem8m_series(
    LineChartItem *self,
    QLineSeries *value) {
  self->m_series = value;
}

//  reads the data member QPainterPath LineChartItem::m_linePath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13LineChartItem10m_linePath(LineChartItem *self) {
  return &self->m_linePath;
}

//  writes the data member QPainterPath LineChartItem::m_linePath
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem10m_linePath(
    LineChartItem *self,
    const QPainterPath *value) {
  self->m_linePath = *value;
}

//  reads the data member QPainterPath LineChartItem::m_linePathPolarRight
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13LineChartItem20m_linePathPolarRight(
    LineChartItem *self) {
  return &self->m_linePathPolarRight;
}

//  writes the data member QPainterPath LineChartItem::m_linePathPolarRight
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem20m_linePathPolarRight(
    LineChartItem *self,
    const QPainterPath *value) {
  self->m_linePathPolarRight = *value;
}

//  reads the data member QPainterPath LineChartItem::m_linePathPolarLeft
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13LineChartItem19m_linePathPolarLeft(
    LineChartItem *self) {
  return &self->m_linePathPolarLeft;
}

//  writes the data member QPainterPath LineChartItem::m_linePathPolarLeft
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem19m_linePathPolarLeft(
    LineChartItem *self,
    const QPainterPath *value) {
  self->m_linePathPolarLeft = *value;
}

//  reads the data member QPainterPath LineChartItem::m_fullPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13LineChartItem10m_fullPath(LineChartItem *self) {
  return &self->m_fullPath;
}

//  writes the data member QPainterPath LineChartItem::m_fullPath
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem10m_fullPath(
    LineChartItem *self,
    const QPainterPath *value) {
  self->m_fullPath = *value;
}

//  reads the data member QPainterPath LineChartItem::m_shapePath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13LineChartItem11m_shapePath(LineChartItem *self) {
  return &self->m_shapePath;
}

//  writes the data member QPainterPath LineChartItem::m_shapePath
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem11m_shapePath(
    LineChartItem *self,
    const QPainterPath *value) {
  self->m_shapePath = *value;
}

//  reads the data member QList<QPointF> LineChartItem::m_linePoints
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_13LineChartItem12m_linePoints(
    LineChartItem *self) {
  return &self->m_linePoints;
}

//  writes the data member QList<QPointF> LineChartItem::m_linePoints
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem12m_linePoints(
    LineChartItem *self,
    const QList<QPointF> *value) {
  self->m_linePoints = *value;
}

//  reads the data member QRectF LineChartItem::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_13LineChartItem6m_rect(LineChartItem *self) {
  return &self->m_rect;
}

//  writes the data member QRectF LineChartItem::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem6m_rect(
    LineChartItem *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QPen LineChartItem::m_linePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_13LineChartItem9m_linePen(LineChartItem *self) {
  return &self->m_linePen;
}

//  writes the data member QPen LineChartItem::m_linePen
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem9m_linePen(
    LineChartItem *self,
    const QPen *value) {
  self->m_linePen = *value;
}

//  reads the data member bool LineChartItem::m_pointsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_13LineChartItem15m_pointsVisible(LineChartItem *self) {
  return self->m_pointsVisible;
}

//  writes the data member bool LineChartItem::m_pointsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem15m_pointsVisible(
    LineChartItem *self,
    bool value) {
  self->m_pointsVisible = value;
}

//  reads the data member QChart::ChartType LineChartItem::m_chartType
extern "C" Q_DECL_EXPORT
QChart::ChartType ritual_get_13LineChartItem11m_chartType(
    LineChartItem *self) {
  return self->m_chartType;
}

//  writes the data member QChart::ChartType LineChartItem::m_chartType
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem11m_chartType(
    LineChartItem *self,
    QChart::ChartType value) {
  self->m_chartType = value;
}

//  reads the data member bool LineChartItem::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_13LineChartItem20m_pointLabelsVisible(LineChartItem *self) {
  return self->m_pointLabelsVisible;
}

//  writes the data member bool LineChartItem::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem20m_pointLabelsVisible(
    LineChartItem *self,
    bool value) {
  self->m_pointLabelsVisible = value;
}

//  reads the data member qreal LineChartItem::m_markerSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_13LineChartItem12m_markerSize(LineChartItem *self) {
  return self->m_markerSize;
}

//  writes the data member qreal LineChartItem::m_markerSize
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem12m_markerSize(
    LineChartItem *self,
    qreal value) {
  self->m_markerSize = value;
}

//  reads the data member QString LineChartItem::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
QString *ritual_get_13LineChartItem19m_pointLabelsFormat(
    LineChartItem *self) {
  return new QString(self->m_pointLabelsFormat);
}

//  writes the data member QString LineChartItem::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem19m_pointLabelsFormat(
    LineChartItem *self,
    const QString *value) {
  self->m_pointLabelsFormat = *value;
}

//  reads the data member QFont LineChartItem::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_13LineChartItem17m_pointLabelsFont(LineChartItem *self) {
  return &self->m_pointLabelsFont;
}

//  writes the data member QFont LineChartItem::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem17m_pointLabelsFont(
    LineChartItem *self,
    const QFont *value) {
  self->m_pointLabelsFont = *value;
}

//  reads the data member QColor LineChartItem::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_13LineChartItem18m_pointLabelsColor(LineChartItem *self) {
  return &self->m_pointLabelsColor;
}

//  writes the data member QColor LineChartItem::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem18m_pointLabelsColor(
    LineChartItem *self,
    const QColor *value) {
  self->m_pointLabelsColor = *value;
}

//  reads the data member bool LineChartItem::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
bool ritual_get_13LineChartItem21m_pointLabelsClipping(LineChartItem *self) {
  return self->m_pointLabelsClipping;
}

//  writes the data member bool LineChartItem::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem21m_pointLabelsClipping(
    LineChartItem *self,
    bool value) {
  self->m_pointLabelsClipping = value;
}

//  reads the data member QPointF LineChartItem::m_lastMousePos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_13LineChartItem14m_lastMousePos(LineChartItem *self) {
  return &self->m_lastMousePos;
}

//  writes the data member QPointF LineChartItem::m_lastMousePos
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem14m_lastMousePos(
    LineChartItem *self,
    const QPointF *value) {
  self->m_lastMousePos = *value;
}

//  reads the data member QPointF LineChartItem::m_lastHoveredMatchedPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_13LineChartItem23m_lastHoveredMatchedPos(
    LineChartItem *self) {
  return &self->m_lastHoveredMatchedPos;
}

//  writes the data member QPointF LineChartItem::m_lastHoveredMatchedPos
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem23m_lastHoveredMatchedPos(
    LineChartItem *self,
    const QPointF *value) {
  self->m_lastHoveredMatchedPos = *value;
}

//  reads the data member bool LineChartItem::m_mousePressed
extern "C" Q_DECL_EXPORT
bool ritual_get_13LineChartItem14m_mousePressed(LineChartItem *self) {
  return self->m_mousePressed;
}

//  writes the data member bool LineChartItem::m_mousePressed
extern "C" Q_DECL_EXPORT
void ritual_set_13LineChartItem14m_mousePressed(
    LineChartItem *self,
    bool value) {
  self->m_mousePressed = value;
}

#endif  // QT_CONFIG(charts_line_chart)
