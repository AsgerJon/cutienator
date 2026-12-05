//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/boxplotchartitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/boxplotchartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/qboxset.h>
#endif
#include <QtCore/qmetaobject.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A BoxPlotChartItem that Python can take functions over in. Every BoxPlotChartItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall0)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteBoxPlotChartItemCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall2)(const void *, int *);
typedef const QList<QRectF> * (*CuteBoxPlotChartItemCall3)(const void *, int *);
typedef void (*CuteBoxPlotChartItemCall4)(const void *, int *);
typedef void * (*CuteBoxPlotChartItemCall5)(const void *, int *);
typedef void (*CuteBoxPlotChartItemCall6)(const void *, ChartPresenter *, int *);
typedef void (*CuteBoxPlotChartItemCall7)(const void *, ChartThemeManager *, int *);
typedef void (*CuteBoxPlotChartItemCall8)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall9)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteBoxPlotChartItemCall10)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBoxPlotChartItemCall11)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBoxPlotChartItemCall12)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBoxPlotChartItemCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBoxPlotChartItemCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBoxPlotChartItemCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall16)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteBoxPlotChartItemCall17)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall18)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall19)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall20)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall21)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteBoxPlotChartItemCall22)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteBoxPlotChartItemCall23)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall24)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall25)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall26)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall27)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall28)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall29)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall30)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall31)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall32)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall33)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall34)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall35)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall36)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall37)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall38)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall39)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall40)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall41)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall42)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall43)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteBoxPlotChartItemCall44)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteBoxPlotChartItemCall45)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteBoxPlotChartItemCall46)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteBoxPlotChartItemCall47)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteBoxPlotChartItemCall48)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteBoxPlotChartItem : public BoxPlotChartItem {
public:
  using BoxPlotChartItem::BoxPlotChartItem;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN9ChartItem19handleDomainUpdatedEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16BoxPlotChartItem15calculateLayoutEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9ChartItem7cleanupEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12ChartElement9animationEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement12setPresenterEP14ChartPresenter")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement15setThemeManagerEP17ChartThemeManager")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement10setDataSetEP12ChartDataSet")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void BoxPlotChartItem::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall0 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall0>(taken[0]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    BoxPlotChartItem::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QRectF BoxPlotChartItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall1 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall1>(taken[1]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return BoxPlotChartItem::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

  //  void BoxPlotChartItem::handleDomainUpdated()
  void handleDomainUpdated() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall2 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    BoxPlotChartItem::handleDomainUpdated();
  }

  //  QList<QRectF> BoxPlotChartItem::calculateLayout()
  QList<QRectF> calculateLayout() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall3 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall3>(taken[3]);
      const QList<QRectF> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return BoxPlotChartItem::calculateLayout();
  }

  //  void ChartItem::cleanup()
  void cleanup() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall4 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartItem::cleanup();
  }

  //  ChartAnimation *ChartElement::animation() const
  ChartAnimation *animation() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall5 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<ChartAnimation *>(cuteGiven);
    }
    return ChartElement::animation();
  }

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall6 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall6>(taken[6]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall7 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall7>(taken[7]);
      cuteCall(this, manager, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall8 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall8>(taken[8]);
      cuteCall(this, dataSet, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setDataSet(dataSet);
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall9 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall10 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall11 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall12 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall13 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall14 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall14>(taken[14]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall15 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall15>(taken[15]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall16 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall16>(taken[16]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::shape() const
  QPainterPath shape() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall17 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall17>(taken[17]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall18 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall19 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall20 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall21 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall22 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall22>(taken[22]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall23 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall24 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall25 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall26 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall27 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall28 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall29 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall30 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall31 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall32 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall33 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall34 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall35 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall36 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall37 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall38 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall39 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseReleaseEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall40 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall41 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall42 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall43 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall43>(taken[43]);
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
    if (taken[44]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall44 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall44>(taken[44]);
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
    if (taken[45]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall45 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall46 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall46>(taken[46]);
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
    if (taken[47]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall47 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall47>(taken[47]);
      cuteCall(this, static_cast<int>(extension), &variant, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteBoxPlotChartItemCall48 cuteCall = reinterpret_cast<CuteBoxPlotChartItemCall48>(taken[48]);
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
    return cuteClassMeta ? cuteClassMeta : BoxPlotChartItem::metaObject();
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
    return BoxPlotChartItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *BoxPlotChartItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16BoxPlotChartItem10metaObjectEv(
    const BoxPlotChartItem *self) {
  return self->metaObject();
}

//  void *BoxPlotChartItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16BoxPlotChartItem11qt_metacastEPKc(
    BoxPlotChartItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int BoxPlotChartItem::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16BoxPlotChartItem11qt_metacallEN11QMetaObject4CallEiPPv(
    BoxPlotChartItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString BoxPlotChartItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16BoxPlotChartItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(BoxPlotChartItem::tr(s, c, n));
}

//  BoxPlotChartItem::BoxPlotChartItem(QBoxPlotSeries *series, QGraphicsItem
//      *item)
extern "C" Q_DECL_EXPORT
BoxPlotChartItem *ritual_ZN16BoxPlotChartItemC1EP14QBoxPlotSeriesP13QGraphicsItem(
    QBoxPlotSeries *series,
    QGraphicsItem *item) {
  return new CuteBoxPlotChartItem(series, item);
}

//  BoxPlotChartItem::~BoxPlotChartItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItemD1Ev(BoxPlotChartItem *self) {
  delete self;
}

//  void BoxPlotChartItem::setAnimation(BoxPlotAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem12setAnimationEP16BoxPlotAnimation(
    BoxPlotChartItem *self,
    BoxPlotAnimation *animation) {
  self->setAnimation(animation);
}

//  void BoxPlotChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    BoxPlotChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  QRectF BoxPlotChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK16BoxPlotChartItem12boundingRectEv(
    const BoxPlotChartItem *self) {
  return new QRectF(self->boundingRect());
}

//  void BoxPlotChartItem::handleSeriesVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem26handleSeriesVisibleChangedEv(
    BoxPlotChartItem *self) {
  self->handleSeriesVisibleChanged();
}

//  void BoxPlotChartItem::handleOpacityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem20handleOpacityChangedEv(
    BoxPlotChartItem *self) {
  self->handleOpacityChanged();
}

//  void BoxPlotChartItem::handleDataStructureChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem26handleDataStructureChangedEv(
    BoxPlotChartItem *self) {
  self->handleDataStructureChanged();
}

//  void BoxPlotChartItem::handleDomainUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem19handleDomainUpdatedEv(
    BoxPlotChartItem *self) {
  self->handleDomainUpdated();
}

//  void BoxPlotChartItem::handleLayoutChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem19handleLayoutChangedEv(
    BoxPlotChartItem *self) {
  self->handleLayoutChanged();
}

//  void BoxPlotChartItem::handleUpdatedBars()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem17handleUpdatedBarsEv(
    BoxPlotChartItem *self) {
  self->handleUpdatedBars();
}

//  void BoxPlotChartItem::handleBoxsetRemove(const QList<QBoxSet *>
//      &barSets)
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem18handleBoxsetRemoveERK5QListIP7QBoxSetE(
    BoxPlotChartItem *self,
    const QList<QBoxSet *> *barSets) {
  self->handleBoxsetRemove(*barSets);
}

//  QList<QRectF> BoxPlotChartItem::calculateLayout()
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_ZN16BoxPlotChartItem15calculateLayoutEv(
    BoxPlotChartItem *self) {
  return new QList<QRectF>(self->calculateLayout());
}

//  void BoxPlotChartItem::initializeLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN16BoxPlotChartItem16initializeLayoutEv(
    BoxPlotChartItem *self) {
  self->initializeLayout();
}

//  bool BoxPlotChartItem::updateBoxGeometry(BoxWhiskers *box, int index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16BoxPlotChartItem17updateBoxGeometryEP11BoxWhiskersi(
    BoxPlotChartItem *self,
    BoxWhiskers *box,
    int index) {
  return self->updateBoxGeometry(box, index);
}

//  a Python function taken by a CuteBoxPlotChartItem, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_BoxPlotChartItem(
    BoxPlotChartItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteBoxPlotChartItem *>(self)->take(key, call);
}

//  the method list moc wrote for BoxPlotChartItem, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_BoxPlotChartItem() {
  return &BoxPlotChartItem::staticMetaObject;
}

//  void BoxPlotChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16BoxPlotChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    BoxPlotChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->BoxPlotChartItem::paint(painter, option, widget);
}

//  QRectF BoxPlotChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK16BoxPlotChartItem12boundingRectEv(
    const BoxPlotChartItem *self) {
  return new QRectF(self->BoxPlotChartItem::boundingRect());
}

//  void BoxPlotChartItem::handleDomainUpdated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16BoxPlotChartItem19handleDomainUpdatedEv(
    BoxPlotChartItem *self) {
  self->BoxPlotChartItem::handleDomainUpdated();
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/6.12.0/QtCharts/private/boxwhiskers_p.h>

//  reads the data member QBoxPlotSeries * BoxPlotChartItem::m_series
extern "C" Q_DECL_EXPORT
QBoxPlotSeries *ritual_get_16BoxPlotChartItem8m_series(
    BoxPlotChartItem *self) {
  return self->m_series;
}

//  writes the data member QBoxPlotSeries * BoxPlotChartItem::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_16BoxPlotChartItem8m_series(
    BoxPlotChartItem *self,
    QBoxPlotSeries *value) {
  self->m_series = value;
}

//  reads the data member QList<BoxWhiskers *> BoxPlotChartItem::m_boxes
extern "C" Q_DECL_EXPORT
QList<BoxWhiskers *> *ritual_get_16BoxPlotChartItem7m_boxes(
    BoxPlotChartItem *self) {
  return &self->m_boxes;
}

//  writes the data member QList<BoxWhiskers *> BoxPlotChartItem::m_boxes
extern "C" Q_DECL_EXPORT
void ritual_set_16BoxPlotChartItem7m_boxes(
    BoxPlotChartItem *self,
    const QList<BoxWhiskers *> *value) {
  self->m_boxes = *value;
}

//  reads the data member int BoxPlotChartItem::m_seriesIndex
extern "C" Q_DECL_EXPORT
int ritual_get_16BoxPlotChartItem13m_seriesIndex(BoxPlotChartItem *self) {
  return self->m_seriesIndex;
}

//  writes the data member int BoxPlotChartItem::m_seriesIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16BoxPlotChartItem13m_seriesIndex(
    BoxPlotChartItem *self,
    int value) {
  self->m_seriesIndex = value;
}

//  reads the data member int BoxPlotChartItem::m_seriesCount
extern "C" Q_DECL_EXPORT
int ritual_get_16BoxPlotChartItem13m_seriesCount(BoxPlotChartItem *self) {
  return self->m_seriesCount;
}

//  writes the data member int BoxPlotChartItem::m_seriesCount
extern "C" Q_DECL_EXPORT
void ritual_set_16BoxPlotChartItem13m_seriesCount(
    BoxPlotChartItem *self,
    int value) {
  self->m_seriesCount = value;
}

//  reads the data member BoxPlotAnimation * BoxPlotChartItem::m_animation
extern "C" Q_DECL_EXPORT
BoxPlotAnimation *ritual_get_16BoxPlotChartItem11m_animation(
    BoxPlotChartItem *self) {
  return self->m_animation;
}

//  writes the data member BoxPlotAnimation * BoxPlotChartItem::m_animation
extern "C" Q_DECL_EXPORT
void ritual_set_16BoxPlotChartItem11m_animation(
    BoxPlotChartItem *self,
    BoxPlotAnimation *value) {
  self->m_animation = value;
}

//  reads the data member QRectF BoxPlotChartItem::m_boundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_16BoxPlotChartItem14m_boundingRect(
    BoxPlotChartItem *self) {
  return &self->m_boundingRect;
}

//  writes the data member QRectF BoxPlotChartItem::m_boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_16BoxPlotChartItem14m_boundingRect(
    BoxPlotChartItem *self,
    const QRectF *value) {
  self->m_boundingRect = *value;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(charts_boxplot_chart)

//  QList<QRectF> BoxPlotChartItem::calculateLayout()
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_own_ZN16BoxPlotChartItem15calculateLayoutEv(
    BoxPlotChartItem *self) {
  return new QList<QRectF>(self->BoxPlotChartItem::calculateLayout());
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(charts_boxplot_chart)

//  reads the data member QHash<QBoxSet *, BoxWhiskers *>
//      BoxPlotChartItem::m_boxTable
extern "C" Q_DECL_EXPORT
QHash<QBoxSet *, BoxWhiskers *> *ritual_get_16BoxPlotChartItem10m_boxTable(
    BoxPlotChartItem *self) {
  return &self->m_boxTable;
}

//  writes the data member QHash<QBoxSet *, BoxWhiskers *>
//      BoxPlotChartItem::m_boxTable
extern "C" Q_DECL_EXPORT
void ritual_set_16BoxPlotChartItem10m_boxTable(
    BoxPlotChartItem *self,
    const QHash<QBoxSet *, BoxWhiskers *> *value) {
  self->m_boxTable = *value;
}

#endif  // QT_CONFIG(charts_boxplot_chart)
