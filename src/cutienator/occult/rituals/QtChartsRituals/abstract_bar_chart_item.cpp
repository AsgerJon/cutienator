//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/abstractbarchartitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/abstractbarchartitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on AbstractBarChartItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnAbstractBarChartItem : AbstractBarChartItem {
  using AbstractBarChartItem::generateLabelText;
  using AbstractBarChartItem::markLabelsDirty;
};

//  A AbstractBarChartItem that Python can take functions over in. Every AbstractBarChartItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall0)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteAbstractBarChartItemCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef const QList<QRectF> * (*CuteAbstractBarChartItemCall2)(const void *, int *);
typedef void (*CuteAbstractBarChartItemCall3)(const void *, int, int, int, bool, int *);
typedef void (*CuteAbstractBarChartItemCall4)(const void *, const QList<QRectF> *, int *);
typedef void (*CuteAbstractBarChartItemCall5)(const void *, BarAnimation *, int *);
typedef void * (*CuteAbstractBarChartItemCall6)(const void *, int *);
typedef void (*CuteAbstractBarChartItemCall7)(const void *, int *);
typedef void (*CuteAbstractBarChartItemCall8)(const void *, int *);
typedef QString * (*CuteAbstractBarChartItemCall9)(const void *, int, int, qreal, int *);
typedef void (*CuteAbstractBarChartItemCall10)(const void *, QBarSet *, int, int, int *);
typedef void (*CuteAbstractBarChartItemCall11)(const void *, int *);
typedef void (*CuteAbstractBarChartItemCall12)(const void *, ChartPresenter *, int *);
typedef void (*CuteAbstractBarChartItemCall13)(const void *, ChartThemeManager *, int *);
typedef void (*CuteAbstractBarChartItemCall14)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall15)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstractBarChartItemCall16)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractBarChartItemCall17)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractBarChartItemCall18)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractBarChartItemCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractBarChartItemCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractBarChartItemCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall22)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteAbstractBarChartItemCall23)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall24)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall25)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall26)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall27)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteAbstractBarChartItemCall28)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteAbstractBarChartItemCall29)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall30)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall31)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall32)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall33)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall34)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall35)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall36)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall37)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall38)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall39)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall40)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall41)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall42)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall43)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall44)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall45)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall46)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall47)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall48)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall49)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteAbstractBarChartItemCall50)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteAbstractBarChartItemCall51)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteAbstractBarChartItemCall52)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteAbstractBarChartItemCall53)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteAbstractBarChartItemCall54)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteAbstractBarChartItem : public AbstractBarChartItem {
public:
  using AbstractBarChartItem::AbstractBarChartItem;
  void *taken[55] = {};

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
    if (!std::strcmp(key, "_ZN20AbstractBarChartItem15calculateLayoutEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20AbstractBarChartItem16initializeLayoutEiiib")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20AbstractBarChartItem11applyLayoutERK5QListI6QRectFE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20AbstractBarChartItem12setAnimationEP12BarAnimation")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12ChartElement9animationEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9ChartItem19handleDomainUpdatedEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20AbstractBarChartItem14positionLabelsEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20AbstractBarChartItem17generateLabelTextEiid")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20AbstractBarChartItem15markLabelsDirtyEP7QBarSetii")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9ChartItem7cleanupEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement12setPresenterEP14ChartPresenter")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement15setThemeManagerEP17ChartThemeManager")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement10setDataSetEP12ChartDataSet")) {
      taken[14] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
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
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void AbstractBarChartItem::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall0 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall0>(taken[0]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractBarChartItem::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QRectF AbstractBarChartItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall1 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall1>(taken[1]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return AbstractBarChartItem::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

  //  QList<QRectF> AbstractBarChartItem::calculateLayout()
  QList<QRectF> calculateLayout() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall2 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall2>(taken[2]);
      const QList<QRectF> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QRectF>();
  }

  //  void AbstractBarChartItem::initializeLayout(int set, int category,
  //      int layoutIndex, bool resetAnimation)
  void initializeLayout(
      int set,
      int category,
      int layoutIndex,
      bool resetAnimation) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall3 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall3>(taken[3]);
      cuteCall(this, set, category, layoutIndex, resetAnimation, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void AbstractBarChartItem::applyLayout(const QList<QRectF> &layout)
  void applyLayout(const QList<QRectF> &layout) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall4 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall4>(taken[4]);
      cuteCall(this, &layout, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractBarChartItem::applyLayout(layout);
  }

  //  void AbstractBarChartItem::setAnimation(BarAnimation *animation)
  void setAnimation(BarAnimation *animation) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall5 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall5>(taken[5]);
      cuteCall(this, animation, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractBarChartItem::setAnimation(animation);
  }

  //  ChartAnimation *AbstractBarChartItem::animation() const
  ChartAnimation *animation() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall6 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<ChartAnimation *>(cuteGiven);
    }
    return AbstractBarChartItem::animation();
  }

  //  void AbstractBarChartItem::handleDomainUpdated()
  void handleDomainUpdated() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall7 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractBarChartItem::handleDomainUpdated();
  }

  //  void AbstractBarChartItem::positionLabels()
  void positionLabels() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall8 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractBarChartItem::positionLabels();
  }

  //  QString AbstractBarChartItem::generateLabelText(int set, int
  //      category, qreal value)
  QString generateLabelText(int set, int category, qreal value) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall9 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall9>(taken[9]);
      QString * cuteGiven = cuteCall(this, set, category, value, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return AbstractBarChartItem::generateLabelText(set, category, value);
  }

  //  void AbstractBarChartItem::markLabelsDirty(QBarSet *barset, int
  //      index, int count)
  void markLabelsDirty(QBarSet *barset, int index, int count) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall10 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall10>(taken[10]);
      cuteCall(this, barset, index, count, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractBarChartItem::markLabelsDirty(barset, index, count);
  }

  //  void ChartItem::cleanup()
  void cleanup() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall11 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartItem::cleanup();
  }

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall12 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall12>(taken[12]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall13 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall13>(taken[13]);
      cuteCall(this, manager, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall14 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall14>(taken[14]);
      cuteCall(this, dataSet, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setDataSet(dataSet);
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall15 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall16 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall17 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall18 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall19 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall20 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall20>(taken[20]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall21 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall21>(taken[21]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall22 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall22>(taken[22]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::shape() const
  QPainterPath shape() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall23 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall23>(taken[23]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall24 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall25 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall26 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall27 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall28 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall28>(taken[28]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall29 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall30 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall31 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall32 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall33 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall34 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall35 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall36 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall37 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall38 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall39 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall40 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall41 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall42 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall43 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall44 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall45 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall45>(taken[45]);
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
    if (taken[46]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall46 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall46>(taken[46]);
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
    if (taken[47]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall47 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall48 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall49 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall49>(taken[49]);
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
    if (taken[50]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall50 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall50>(taken[50]);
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
    if (taken[51]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall51 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall51>(taken[51]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall52 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall52>(taken[52]);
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
    if (taken[53]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall53 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall53>(taken[53]);
      cuteCall(this, static_cast<int>(extension), &variant, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteAbstractBarChartItemCall54 cuteCall = reinterpret_cast<CuteAbstractBarChartItemCall54>(taken[54]);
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
    return cuteClassMeta ? cuteClassMeta : AbstractBarChartItem::metaObject();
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
    return AbstractBarChartItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *AbstractBarChartItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20AbstractBarChartItem10metaObjectEv(
    const AbstractBarChartItem *self) {
  return self->metaObject();
}

//  void *AbstractBarChartItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20AbstractBarChartItem11qt_metacastEPKc(
    AbstractBarChartItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int AbstractBarChartItem::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20AbstractBarChartItem11qt_metacallEN11QMetaObject4CallEiPPv(
    AbstractBarChartItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString AbstractBarChartItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20AbstractBarChartItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(AbstractBarChartItem::tr(s, c, n));
}

//  AbstractBarChartItem::~AbstractBarChartItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItemD1Ev(AbstractBarChartItem *self) {
  delete self;
}

//  void AbstractBarChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    AbstractBarChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  QRectF AbstractBarChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK20AbstractBarChartItem12boundingRectEv(
    const AbstractBarChartItem *self) {
  return new QRectF(self->boundingRect());
}

//  QList<QRectF> AbstractBarChartItem::calculateLayout()
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_ZN20AbstractBarChartItem15calculateLayoutEv(
    AbstractBarChartItem *self) {
  return new QList<QRectF>(self->calculateLayout());
}

//  void AbstractBarChartItem::initializeFullLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem20initializeFullLayoutEv(
    AbstractBarChartItem *self) {
  self->initializeFullLayout();
}

//  void AbstractBarChartItem::initializeLayout(int set, int category, int
//      layoutIndex, bool resetAnimation)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem16initializeLayoutEiiib(
    AbstractBarChartItem *self,
    int set,
    int category,
    int layoutIndex,
    bool resetAnimation) {
  self->initializeLayout(set, category, layoutIndex, resetAnimation);
}

//  void AbstractBarChartItem::applyLayout(const QList<QRectF> &layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem11applyLayoutERK5QListI6QRectFE(
    AbstractBarChartItem *self,
    const QList<QRectF> *layout) {
  self->applyLayout(*layout);
}

//  void AbstractBarChartItem::setAnimation(BarAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem12setAnimationEP12BarAnimation(
    AbstractBarChartItem *self,
    BarAnimation *animation) {
  self->setAnimation(animation);
}

//  ChartAnimation *AbstractBarChartItem::animation() const
extern "C" Q_DECL_EXPORT
ChartAnimation *ritual_ZNK20AbstractBarChartItem9animationEv(
    const AbstractBarChartItem *self) {
  return self->animation();
}

//  void AbstractBarChartItem::setLayout(const QList<QRectF> &layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem9setLayoutERK5QListI6QRectFE(
    AbstractBarChartItem *self,
    const QList<QRectF> *layout) {
  self->setLayout(*layout);
}

//  QRectF AbstractBarChartItem::geometry() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK20AbstractBarChartItem8geometryEv(
    const AbstractBarChartItem *self) {
  return new QRectF(self->geometry());
}

//  void AbstractBarChartItem::resetAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem14resetAnimationEv(
    AbstractBarChartItem *self) {
  self->resetAnimation();
}

//  void AbstractBarChartItem::handleDomainUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem19handleDomainUpdatedEv(
    AbstractBarChartItem *self) {
  self->handleDomainUpdated();
}

//  void AbstractBarChartItem::handleLayoutChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem19handleLayoutChangedEv(
    AbstractBarChartItem *self) {
  self->handleLayoutChanged();
}

//  void AbstractBarChartItem::handleLabelsVisibleChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem26handleLabelsVisibleChangedEb(
    AbstractBarChartItem *self,
    bool visible) {
  self->handleLabelsVisibleChanged(visible);
}

//  void AbstractBarChartItem::handleDataStructureChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem26handleDataStructureChangedEv(
    AbstractBarChartItem *self) {
  self->handleDataStructureChanged();
}

//  void AbstractBarChartItem::handleVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem20handleVisibleChangedEv(
    AbstractBarChartItem *self) {
  self->handleVisibleChanged();
}

//  void AbstractBarChartItem::handleOpacityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem20handleOpacityChangedEv(
    AbstractBarChartItem *self) {
  self->handleOpacityChanged();
}

//  void AbstractBarChartItem::handleUpdatedBars()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem17handleUpdatedBarsEv(
    AbstractBarChartItem *self) {
  self->handleUpdatedBars();
}

//  void AbstractBarChartItem::handleLabelsPositionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem27handleLabelsPositionChangedEv(
    AbstractBarChartItem *self) {
  self->handleLabelsPositionChanged();
}

//  void AbstractBarChartItem::positionLabels()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem14positionLabelsEv(
    AbstractBarChartItem *self) {
  self->positionLabels();
}

//  void AbstractBarChartItem::handleBarValueChange(int index, QBarSet
//      *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem20handleBarValueChangeEiP7QBarSet(
    AbstractBarChartItem *self,
    int index,
    QBarSet *barset) {
  self->handleBarValueChange(index, barset);
}

//  void AbstractBarChartItem::handleBarValueAdd(int index, int count,
//      QBarSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem17handleBarValueAddEiiP7QBarSet(
    AbstractBarChartItem *self,
    int index,
    int count,
    QBarSet *barset) {
  self->handleBarValueAdd(index, count, barset);
}

//  void AbstractBarChartItem::handleBarValueRemove(int index, int count,
//      QBarSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem20handleBarValueRemoveEiiP7QBarSet(
    AbstractBarChartItem *self,
    int index,
    int count,
    QBarSet *barset) {
  self->handleBarValueRemove(index, count, barset);
}

//  void AbstractBarChartItem::handleSeriesAdded(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem17handleSeriesAddedEP15QAbstractSeries(
    AbstractBarChartItem *self,
    QAbstractSeries *series) {
  self->handleSeriesAdded(series);
}

//  void AbstractBarChartItem::handleSeriesRemoved(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem19handleSeriesRemovedEP15QAbstractSeries(
    AbstractBarChartItem *self,
    QAbstractSeries *series) {
  self->handleSeriesRemoved(series);
}

//  void AbstractBarChartItem::positionLabelsVertical()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem22positionLabelsVerticalEv(
    AbstractBarChartItem *self) {
  self->positionLabelsVertical();
}

//  void AbstractBarChartItem::createLabelItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem16createLabelItemsEv(
    AbstractBarChartItem *self) {
  self->createLabelItems();
}

//  void AbstractBarChartItem::handleSetStructureChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem24handleSetStructureChangeEv(
    AbstractBarChartItem *self) {
  self->handleSetStructureChange();
}

//  QString AbstractBarChartItem::generateLabelText(int set, int category,
//      qreal value)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20AbstractBarChartItem17generateLabelTextEiid(
    AbstractBarChartItem *self,
    int set,
    int category,
    qreal value) {
  return new QString(self->generateLabelText(set, category, value));
}

//  void AbstractBarChartItem::updateBarItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem14updateBarItemsEv(
    AbstractBarChartItem *self) {
  self->updateBarItems();
}

//  void AbstractBarChartItem::markLabelsDirty(QBarSet *barset, int index,
//      int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem15markLabelsDirtyEP7QBarSetii(
    AbstractBarChartItem *self,
    QBarSet *barset,
    int index,
    int count) {
  self->markLabelsDirty(barset, index, count);
}

//  void AbstractBarChartItem::calculateSeriesPositionAdjustmentAndWidth()
extern "C" Q_DECL_EXPORT
void ritual_ZN20AbstractBarChartItem41calculateSeriesPositionAdjustmentAndWidthEv(
    AbstractBarChartItem *self) {
  self->calculateSeriesPositionAdjustmentAndWidth();
}

//  a Python function taken by a CuteAbstractBarChartItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_AbstractBarChartItem(
    AbstractBarChartItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteAbstractBarChartItem *>(self)->take(key, call);
}

//  the method list moc wrote for AbstractBarChartItem, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_AbstractBarChartItem() {
  return &AbstractBarChartItem::staticMetaObject;
}

//  void AbstractBarChartItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20AbstractBarChartItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    AbstractBarChartItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->AbstractBarChartItem::paint(painter, option, widget);
}

//  QRectF AbstractBarChartItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK20AbstractBarChartItem12boundingRectEv(
    const AbstractBarChartItem *self) {
  return new QRectF(self->AbstractBarChartItem::boundingRect());
}

//  void AbstractBarChartItem::setAnimation(BarAnimation *animation)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20AbstractBarChartItem12setAnimationEP12BarAnimation(
    AbstractBarChartItem *self,
    BarAnimation *animation) {
  self->AbstractBarChartItem::setAnimation(animation);
}

//  ChartAnimation *AbstractBarChartItem::animation() const
extern "C" Q_DECL_EXPORT
ChartAnimation *ritual_own_ZNK20AbstractBarChartItem9animationEv(
    const AbstractBarChartItem *self) {
  return self->AbstractBarChartItem::animation();
}

//  void AbstractBarChartItem::handleDomainUpdated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20AbstractBarChartItem19handleDomainUpdatedEv(
    AbstractBarChartItem *self) {
  self->AbstractBarChartItem::handleDomainUpdated();
}

//  void AbstractBarChartItem::positionLabels()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20AbstractBarChartItem14positionLabelsEv(
    AbstractBarChartItem *self) {
  self->AbstractBarChartItem::positionLabels();
}

//  QString AbstractBarChartItem::generateLabelText(int set, int category,
//      qreal value)
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN20AbstractBarChartItem17generateLabelTextEiid(
    AbstractBarChartItem *self,
    int set,
    int category,
    qreal value) {
  return new QString(
      static_cast<OwnAbstractBarChartItem *>(self)->OwnAbstractBarChartItem::generateLabelText(
          set,
          category,
          value));
}

//  void AbstractBarChartItem::markLabelsDirty(QBarSet *barset, int index,
//      int count)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20AbstractBarChartItem15markLabelsDirtyEP7QBarSetii(
    AbstractBarChartItem *self,
    QBarSet *barset,
    int index,
    int count) {
  static_cast<OwnAbstractBarChartItem *>(self)->OwnAbstractBarChartItem::markLabelsDirty(
      barset,
      index,
      count);
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_bar_chart)
#include <QtCore/qsize.h>

//  reads the data member QRectF AbstractBarChartItem::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_20AbstractBarChartItem6m_rect(
    AbstractBarChartItem *self) {
  return &self->m_rect;
}

//  writes the data member QRectF AbstractBarChartItem::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem6m_rect(
    AbstractBarChartItem *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QList<QRectF> AbstractBarChartItem::m_layout
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_get_20AbstractBarChartItem8m_layout(
    AbstractBarChartItem *self) {
  return &self->m_layout;
}

//  writes the data member QList<QRectF> AbstractBarChartItem::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem8m_layout(
    AbstractBarChartItem *self,
    const QList<QRectF> *value) {
  self->m_layout = *value;
}

//  reads the data member BarAnimation * AbstractBarChartItem::m_animation
extern "C" Q_DECL_EXPORT
BarAnimation *ritual_get_20AbstractBarChartItem11m_animation(
    AbstractBarChartItem *self) {
  return self->m_animation;
}

//  writes the data member BarAnimation * AbstractBarChartItem::m_animation
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem11m_animation(
    AbstractBarChartItem *self,
    BarAnimation *value) {
  self->m_animation = value;
}

//  reads the data member QAbstractBarSeries * AbstractBarChartItem::m_series
extern "C" Q_DECL_EXPORT
QAbstractBarSeries *ritual_get_20AbstractBarChartItem8m_series(
    AbstractBarChartItem *self) {
  return self->m_series;
}

//  writes the data member QAbstractBarSeries *
//      AbstractBarChartItem::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem8m_series(
    AbstractBarChartItem *self,
    QAbstractBarSeries *value) {
  self->m_series = value;
}

//  reads the data member int AbstractBarChartItem::m_firstCategory
extern "C" Q_DECL_EXPORT
int ritual_get_20AbstractBarChartItem15m_firstCategory(
    AbstractBarChartItem *self) {
  return self->m_firstCategory;
}

//  writes the data member int AbstractBarChartItem::m_firstCategory
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem15m_firstCategory(
    AbstractBarChartItem *self,
    int value) {
  self->m_firstCategory = value;
}

//  reads the data member int AbstractBarChartItem::m_lastCategory
extern "C" Q_DECL_EXPORT
int ritual_get_20AbstractBarChartItem14m_lastCategory(
    AbstractBarChartItem *self) {
  return self->m_lastCategory;
}

//  writes the data member int AbstractBarChartItem::m_lastCategory
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem14m_lastCategory(
    AbstractBarChartItem *self,
    int value) {
  self->m_lastCategory = value;
}

//  reads the data member int AbstractBarChartItem::m_categoryCount
extern "C" Q_DECL_EXPORT
int ritual_get_20AbstractBarChartItem15m_categoryCount(
    AbstractBarChartItem *self) {
  return self->m_categoryCount;
}

//  writes the data member int AbstractBarChartItem::m_categoryCount
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem15m_categoryCount(
    AbstractBarChartItem *self,
    int value) {
  self->m_categoryCount = value;
}

//  reads the data member QSizeF AbstractBarChartItem::m_oldSize
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_20AbstractBarChartItem9m_oldSize(
    AbstractBarChartItem *self) {
  return &self->m_oldSize;
}

//  writes the data member QSizeF AbstractBarChartItem::m_oldSize
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem9m_oldSize(
    AbstractBarChartItem *self,
    const QSizeF *value) {
  self->m_oldSize = *value;
}

//  reads the data member bool AbstractBarChartItem::m_labelItemsMissing
extern "C" Q_DECL_EXPORT
bool ritual_get_20AbstractBarChartItem19m_labelItemsMissing(
    AbstractBarChartItem *self) {
  return self->m_labelItemsMissing;
}

//  writes the data member bool AbstractBarChartItem::m_labelItemsMissing
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem19m_labelItemsMissing(
    AbstractBarChartItem *self,
    bool value) {
  self->m_labelItemsMissing = value;
}

//  reads the data member Qt::Orientation AbstractBarChartItem::m_orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_20AbstractBarChartItem13m_orientation(
    AbstractBarChartItem *self) {
  return self->m_orientation;
}

//  writes the data member Qt::Orientation
//      AbstractBarChartItem::m_orientation
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem13m_orientation(
    AbstractBarChartItem *self,
    Qt::Orientation value) {
  self->m_orientation = value;
}

//  reads the data member bool AbstractBarChartItem::m_resetAnimation
extern "C" Q_DECL_EXPORT
bool ritual_get_20AbstractBarChartItem16m_resetAnimation(
    AbstractBarChartItem *self) {
  return self->m_resetAnimation;
}

//  writes the data member bool AbstractBarChartItem::m_resetAnimation
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem16m_resetAnimation(
    AbstractBarChartItem *self,
    bool value) {
  self->m_resetAnimation = value;
}

//  reads the data member qreal AbstractBarChartItem::m_seriesPosAdjustment
extern "C" Q_DECL_EXPORT
qreal ritual_get_20AbstractBarChartItem21m_seriesPosAdjustment(
    AbstractBarChartItem *self) {
  return self->m_seriesPosAdjustment;
}

//  writes the data member qreal AbstractBarChartItem::m_seriesPosAdjustment
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem21m_seriesPosAdjustment(
    AbstractBarChartItem *self,
    qreal value) {
  self->m_seriesPosAdjustment = value;
}

//  reads the data member qreal AbstractBarChartItem::m_seriesWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_20AbstractBarChartItem13m_seriesWidth(
    AbstractBarChartItem *self) {
  return self->m_seriesWidth;
}

//  writes the data member qreal AbstractBarChartItem::m_seriesWidth
extern "C" Q_DECL_EXPORT
void ritual_set_20AbstractBarChartItem13m_seriesWidth(
    AbstractBarChartItem *self,
    qreal value) {
  self->m_seriesWidth = value;
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(charts_bar_chart)

//  AbstractBarChartItem::AbstractBarChartItem(QAbstractBarSeries *series,
//      QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
AbstractBarChartItem *ritual_ZN20AbstractBarChartItemC1EP18QAbstractBarSeriesP13QGraphicsItem(
    QAbstractBarSeries *series,
    QGraphicsItem *item) {
  return new CuteAbstractBarChartItem(series, item);
}

//  void AbstractBarChartItem::applyLayout(const QList<QRectF> &layout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20AbstractBarChartItem11applyLayoutERK5QListI6QRectFE(
    AbstractBarChartItem *self,
    const QList<QRectF> *layout) {
  self->AbstractBarChartItem::applyLayout(*layout);
}

#endif  // QT_CONFIG(charts_bar_chart)
