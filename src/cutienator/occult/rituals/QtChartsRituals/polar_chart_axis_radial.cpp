//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/polarchartaxisradial_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/polarchartaxisradial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtGui/qpen.h>
#include <QtGui/qcolor.h>
#include <QtCore/qrect.h>
#include <QtGui/qbrush.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  A PolarChartAxisRadial that Python can take functions over in. Every PolarChartAxisRadial
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CutePolarChartAxisRadialCall0)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall2)(const void *, int, int *);
typedef void (*CutePolarChartAxisRadialCall3)(const void *, int *);
typedef qreal (*CutePolarChartAxisRadialCall4)(const void *, const QSizeF *, int *);
typedef void (*CutePolarChartAxisRadialCall5)(const void *, const QPen *, int *);
typedef void (*CutePolarChartAxisRadialCall6)(const void *, const QPen *, int *);
typedef void (*CutePolarChartAxisRadialCall7)(const void *, const QPen *, int *);
typedef void (*CutePolarChartAxisRadialCall8)(const void *, const QPen *, int *);
typedef void (*CutePolarChartAxisRadialCall9)(const void *, const QColor *, int *);
typedef void (*CutePolarChartAxisRadialCall10)(const void *, const QColor *, int *);
typedef void (*CutePolarChartAxisRadialCall11)(const void *, const QRectF *, const QRectF *, int *);
typedef const QRectF * (*CutePolarChartAxisRadialCall12)(const void *, int *);
typedef bool (*CutePolarChartAxisRadialCall13)(const void *, int *);
typedef void (*CutePolarChartAxisRadialCall14)(const void *, const QBrush *, int *);
typedef void (*CutePolarChartAxisRadialCall15)(const void *, const QPen *, int *);
typedef void * (*CutePolarChartAxisRadialCall16)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CutePolarChartAxisRadialCall17)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall18)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall19)(const void *, ChartPresenter *, int *);
typedef void (*CutePolarChartAxisRadialCall20)(const void *, ChartThemeManager *, int *);
typedef void (*CutePolarChartAxisRadialCall21)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall22)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePolarChartAxisRadialCall23)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall24)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall25)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall26)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall28)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall29)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall30)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall31)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CutePolarChartAxisRadialCall32)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall33)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall34)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall35)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall36)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CutePolarChartAxisRadialCall37)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CutePolarChartAxisRadialCall38)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall39)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall40)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall41)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall42)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall43)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall44)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall45)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall46)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall47)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall48)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall49)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall50)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall51)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall52)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall53)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall54)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall55)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall56)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall57)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall58)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartAxisRadialCall59)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartAxisRadialCall60)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall61)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall62)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartAxisRadialCall63)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CutePolarChartAxisRadial : public PolarChartAxisRadial {
public:
  using PolarChartAxisRadial::PolarChartAxisRadial;
  void *taken[64] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN14PolarChartAxis11createItemsEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14PolarChartAxis20updateMinorTickItemsEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14PolarChartAxis19preferredAxisRadiusERK6QSizeF")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement21handleArrowPenChangedERK4QPen")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement20handleGridPenChangedERK4QPen")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleMinorArrowPenChangedERK4QPen")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement25handleMinorGridPenChangedERK4QPen")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleGridLineColorChangedERK6QColor")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement31handleMinorGridLineColorChangedERK6QColor")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement11setGeometryERK6QRectFS2_")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement12gridGeometryEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement9emptyAxisEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement24handleShadesBrushChangedERK6QBrush")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement22handleShadesPenChangedERK4QPen")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12ChartElement9animationEv")) {
      taken[16] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN12ChartElement12setPresenterEP14ChartPresenter")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement15setThemeManagerEP17ChartThemeManager")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement10setDataSetEP12ChartDataSet")) {
      taken[21] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem7isEmptyEv")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[60] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[61] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[62] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[63] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  QSizeF PolarChartAxisRadial::sizeHint(Qt::SizeHint which, const
  //      QSizeF &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[0]) {
      int handled = 0;
      CutePolarChartAxisRadialCall0 call = reinterpret_cast<CutePolarChartAxisRadialCall0>(taken[0]);
      const QSizeF * given = call(this, static_cast<int>(which), &constraint, &handled);
      if (handled && given) return *given;
    }
    return PolarChartAxisRadial::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void PolarChartAxisRadial::updateGeometry()
  void updateGeometry() override {
    if (taken[1]) {
      int handled = 0;
      CutePolarChartAxisRadialCall1 call = reinterpret_cast<CutePolarChartAxisRadialCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

  //  void PolarChartAxisRadial::createItems(int count)
  void createItems(int count) override {
    if (taken[2]) {
      int handled = 0;
      CutePolarChartAxisRadialCall2 call = reinterpret_cast<CutePolarChartAxisRadialCall2>(taken[2]);
      call(this, count, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::createItems(count);
  }

  //  void PolarChartAxisRadial::updateMinorTickItems()
  void updateMinorTickItems() override {
    if (taken[3]) {
      int handled = 0;
      CutePolarChartAxisRadialCall3 call = reinterpret_cast<CutePolarChartAxisRadialCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::updateMinorTickItems();
  }

  //  qreal PolarChartAxisRadial::preferredAxisRadius(const QSizeF
  //      &maxSize)
  qreal preferredAxisRadius(const QSizeF &maxSize) override {
    if (taken[4]) {
      int handled = 0;
      CutePolarChartAxisRadialCall4 call = reinterpret_cast<CutePolarChartAxisRadialCall4>(taken[4]);
      qreal given = call(this, &maxSize, &handled);
      if (handled) return given;
    }
    return PolarChartAxisRadial::preferredAxisRadius(maxSize);
  }

  //  void PolarChartAxisRadial::handleArrowPenChanged(const QPen &pen)
  void handleArrowPenChanged(const QPen &pen) override {
    if (taken[5]) {
      int handled = 0;
      CutePolarChartAxisRadialCall5 call = reinterpret_cast<CutePolarChartAxisRadialCall5>(taken[5]);
      call(this, &pen, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::handleArrowPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleGridPenChanged(const QPen &pen)
  void handleGridPenChanged(const QPen &pen) override {
    if (taken[6]) {
      int handled = 0;
      CutePolarChartAxisRadialCall6 call = reinterpret_cast<CutePolarChartAxisRadialCall6>(taken[6]);
      call(this, &pen, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::handleGridPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleMinorArrowPenChanged(const QPen
  //      &pen)
  void handleMinorArrowPenChanged(const QPen &pen) override {
    if (taken[7]) {
      int handled = 0;
      CutePolarChartAxisRadialCall7 call = reinterpret_cast<CutePolarChartAxisRadialCall7>(taken[7]);
      call(this, &pen, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::handleMinorArrowPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleMinorGridPenChanged(const QPen &pen)
  void handleMinorGridPenChanged(const QPen &pen) override {
    if (taken[8]) {
      int handled = 0;
      CutePolarChartAxisRadialCall8 call = reinterpret_cast<CutePolarChartAxisRadialCall8>(taken[8]);
      call(this, &pen, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::handleMinorGridPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleGridLineColorChanged(const QColor
  //      &color)
  void handleGridLineColorChanged(const QColor &color) override {
    if (taken[9]) {
      int handled = 0;
      CutePolarChartAxisRadialCall9 call = reinterpret_cast<CutePolarChartAxisRadialCall9>(taken[9]);
      call(this, &color, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::handleGridLineColorChanged(color);
  }

  //  void PolarChartAxisRadial::handleMinorGridLineColorChanged(const
  //      QColor &color)
  void handleMinorGridLineColorChanged(const QColor &color) override {
    if (taken[10]) {
      int handled = 0;
      CutePolarChartAxisRadialCall10 call = reinterpret_cast<CutePolarChartAxisRadialCall10>(taken[10]);
      call(this, &color, &handled);
      if (handled) return;
    }
    PolarChartAxisRadial::handleMinorGridLineColorChanged(color);
  }

  //  void PolarChartAxis::setGeometry(const QRectF &axis, const QRectF
  //      &grid)
  void setGeometry(const QRectF &axis, const QRectF &grid) override {
    if (taken[11]) {
      int handled = 0;
      CutePolarChartAxisRadialCall11 call = reinterpret_cast<CutePolarChartAxisRadialCall11>(taken[11]);
      call(this, &axis, &grid, &handled);
      if (handled) return;
    }
    PolarChartAxis::setGeometry(axis, grid);
  }

  //  QRectF PolarChartAxis::gridGeometry() const
  QRectF gridGeometry() const override {
    if (taken[12]) {
      int handled = 0;
      CutePolarChartAxisRadialCall12 call = reinterpret_cast<CutePolarChartAxisRadialCall12>(taken[12]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return PolarChartAxis::gridGeometry();
  }

  //  bool PolarChartAxis::emptyAxis() const
  bool emptyAxis() const override {
    if (taken[13]) {
      int handled = 0;
      CutePolarChartAxisRadialCall13 call = reinterpret_cast<CutePolarChartAxisRadialCall13>(taken[13]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return PolarChartAxis::emptyAxis();
  }

  //  void PolarChartAxis::handleShadesBrushChanged(const QBrush &brush)
  void handleShadesBrushChanged(const QBrush &brush) override {
    if (taken[14]) {
      int handled = 0;
      CutePolarChartAxisRadialCall14 call = reinterpret_cast<CutePolarChartAxisRadialCall14>(taken[14]);
      call(this, &brush, &handled);
      if (handled) return;
    }
    PolarChartAxis::handleShadesBrushChanged(brush);
  }

  //  void PolarChartAxis::handleShadesPenChanged(const QPen &pen)
  void handleShadesPenChanged(const QPen &pen) override {
    if (taken[15]) {
      int handled = 0;
      CutePolarChartAxisRadialCall15 call = reinterpret_cast<CutePolarChartAxisRadialCall15>(taken[15]);
      call(this, &pen, &handled);
      if (handled) return;
    }
    PolarChartAxis::handleShadesPenChanged(pen);
  }

  //  AxisAnimation *ChartAxisElement::animation() const
  AxisAnimation *animation() const override {
    if (taken[16]) {
      int handled = 0;
      CutePolarChartAxisRadialCall16 call = reinterpret_cast<CutePolarChartAxisRadialCall16>(taken[16]);
      void * given = call(this, &handled);
      if (handled) return static_cast<AxisAnimation *>(given);
    }
    return ChartAxisElement::animation();
  }

#if QT_CONFIG(graphicsview)
  //  QRectF ChartAxisElement::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[17]) {
      int handled = 0;
      CutePolarChartAxisRadialCall17 call = reinterpret_cast<CutePolarChartAxisRadialCall17>(taken[17]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return ChartAxisElement::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void ChartAxisElement::paint(QPainter *a0, const
  //      QStyleOptionGraphicsItem *a1, QWidget *a2)
  void paint(
      QPainter *a0,
      const QStyleOptionGraphicsItem *a1,
      QWidget *a2) override {
    if (taken[18]) {
      int handled = 0;
      CutePolarChartAxisRadialCall18 call = reinterpret_cast<CutePolarChartAxisRadialCall18>(taken[18]);
      call(this, a0, a1, a2, &handled);
      if (handled) return;
    }
    ChartAxisElement::paint(a0, a1, a2);
  }
#endif  // QT_CONFIG(graphicsview)

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[19]) {
      int handled = 0;
      CutePolarChartAxisRadialCall19 call = reinterpret_cast<CutePolarChartAxisRadialCall19>(taken[19]);
      call(this, presenter, &handled);
      if (handled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[20]) {
      int handled = 0;
      CutePolarChartAxisRadialCall20 call = reinterpret_cast<CutePolarChartAxisRadialCall20>(taken[20]);
      call(this, manager, &handled);
      if (handled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[21]) {
      int handled = 0;
      CutePolarChartAxisRadialCall21 call = reinterpret_cast<CutePolarChartAxisRadialCall21>(taken[21]);
      call(this, dataSet, &handled);
      if (handled) return;
    }
    ChartElement::setDataSet(dataSet);
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[22]) {
      int handled = 0;
      CutePolarChartAxisRadialCall22 call = reinterpret_cast<CutePolarChartAxisRadialCall22>(taken[22]);
      bool given = call(this, ev, &handled);
      if (handled) return given;
    }
    return QGraphicsObject::event(ev);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CutePolarChartAxisRadialCall23 call = reinterpret_cast<CutePolarChartAxisRadialCall23>(taken[23]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CutePolarChartAxisRadialCall24 call = reinterpret_cast<CutePolarChartAxisRadialCall24>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CutePolarChartAxisRadialCall25 call = reinterpret_cast<CutePolarChartAxisRadialCall25>(taken[25]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[26]) {
      int handled = 0;
      CutePolarChartAxisRadialCall26 call = reinterpret_cast<CutePolarChartAxisRadialCall26>(taken[26]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[27]) {
      int handled = 0;
      CutePolarChartAxisRadialCall27 call = reinterpret_cast<CutePolarChartAxisRadialCall27>(taken[27]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[28]) {
      int handled = 0;
      CutePolarChartAxisRadialCall28 call = reinterpret_cast<CutePolarChartAxisRadialCall28>(taken[28]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayoutItem::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[29]) {
      int handled = 0;
      CutePolarChartAxisRadialCall29 call = reinterpret_cast<CutePolarChartAxisRadialCall29>(taken[29]);
      call(this, &rect, &handled);
      if (handled) return;
    }
    QGraphicsLayoutItem::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[30]) {
      int handled = 0;
      CutePolarChartAxisRadialCall30 call = reinterpret_cast<CutePolarChartAxisRadialCall30>(taken[30]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[31]) {
      int handled = 0;
      CutePolarChartAxisRadialCall31 call = reinterpret_cast<CutePolarChartAxisRadialCall31>(taken[31]);
      call(this, phase, &handled);
      if (handled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::shape() const
  QPainterPath shape() const override {
    if (taken[32]) {
      int handled = 0;
      CutePolarChartAxisRadialCall32 call = reinterpret_cast<CutePolarChartAxisRadialCall32>(taken[32]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[33]) {
      int handled = 0;
      CutePolarChartAxisRadialCall33 call = reinterpret_cast<CutePolarChartAxisRadialCall33>(taken[33]);
      bool given = call(this, &point, &handled);
      if (handled) return given;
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
    if (taken[34]) {
      int handled = 0;
      CutePolarChartAxisRadialCall34 call = reinterpret_cast<CutePolarChartAxisRadialCall34>(taken[34]);
      bool given = call(this, other, static_cast<int>(mode), &handled);
      if (handled) return given;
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
    if (taken[35]) {
      int handled = 0;
      CutePolarChartAxisRadialCall35 call = reinterpret_cast<CutePolarChartAxisRadialCall35>(taken[35]);
      bool given = call(this, &path, static_cast<int>(mode), &handled);
      if (handled) return given;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[36]) {
      int handled = 0;
      CutePolarChartAxisRadialCall36 call = reinterpret_cast<CutePolarChartAxisRadialCall36>(taken[36]);
      bool given = call(this, item, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[37]) {
      int handled = 0;
      CutePolarChartAxisRadialCall37 call = reinterpret_cast<CutePolarChartAxisRadialCall37>(taken[37]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[38]) {
      int handled = 0;
      CutePolarChartAxisRadialCall38 call = reinterpret_cast<CutePolarChartAxisRadialCall38>(taken[38]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::type();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEventFilter(QGraphicsItem *watched, QEvent
  //      *event)
  bool sceneEventFilter(QGraphicsItem *watched, QEvent *event) override {
    if (taken[39]) {
      int handled = 0;
      CutePolarChartAxisRadialCall39 call = reinterpret_cast<CutePolarChartAxisRadialCall39>(taken[39]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[40]) {
      int handled = 0;
      CutePolarChartAxisRadialCall40 call = reinterpret_cast<CutePolarChartAxisRadialCall40>(taken[40]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::sceneEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
  //      *event)
  void contextMenuEvent(QGraphicsSceneContextMenuEvent *event) override {
    if (taken[41]) {
      int handled = 0;
      CutePolarChartAxisRadialCall41 call = reinterpret_cast<CutePolarChartAxisRadialCall41>(taken[41]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::contextMenuEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragEnterEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragEnterEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[42]) {
      int handled = 0;
      CutePolarChartAxisRadialCall42 call = reinterpret_cast<CutePolarChartAxisRadialCall42>(taken[42]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragLeaveEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragLeaveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[43]) {
      int handled = 0;
      CutePolarChartAxisRadialCall43 call = reinterpret_cast<CutePolarChartAxisRadialCall43>(taken[43]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[44]) {
      int handled = 0;
      CutePolarChartAxisRadialCall44 call = reinterpret_cast<CutePolarChartAxisRadialCall44>(taken[44]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[45]) {
      int handled = 0;
      CutePolarChartAxisRadialCall45 call = reinterpret_cast<CutePolarChartAxisRadialCall45>(taken[45]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[46]) {
      int handled = 0;
      CutePolarChartAxisRadialCall46 call = reinterpret_cast<CutePolarChartAxisRadialCall46>(taken[46]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[47]) {
      int handled = 0;
      CutePolarChartAxisRadialCall47 call = reinterpret_cast<CutePolarChartAxisRadialCall47>(taken[47]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[48]) {
      int handled = 0;
      CutePolarChartAxisRadialCall48 call = reinterpret_cast<CutePolarChartAxisRadialCall48>(taken[48]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[49]) {
      int handled = 0;
      CutePolarChartAxisRadialCall49 call = reinterpret_cast<CutePolarChartAxisRadialCall49>(taken[49]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[50]) {
      int handled = 0;
      CutePolarChartAxisRadialCall50 call = reinterpret_cast<CutePolarChartAxisRadialCall50>(taken[50]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[51]) {
      int handled = 0;
      CutePolarChartAxisRadialCall51 call = reinterpret_cast<CutePolarChartAxisRadialCall51>(taken[51]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[52]) {
      int handled = 0;
      CutePolarChartAxisRadialCall52 call = reinterpret_cast<CutePolarChartAxisRadialCall52>(taken[52]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[53]) {
      int handled = 0;
      CutePolarChartAxisRadialCall53 call = reinterpret_cast<CutePolarChartAxisRadialCall53>(taken[53]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[54]) {
      int handled = 0;
      CutePolarChartAxisRadialCall54 call = reinterpret_cast<CutePolarChartAxisRadialCall54>(taken[54]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseReleaseEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[55]) {
      int handled = 0;
      CutePolarChartAxisRadialCall55 call = reinterpret_cast<CutePolarChartAxisRadialCall55>(taken[55]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[56]) {
      int handled = 0;
      CutePolarChartAxisRadialCall56 call = reinterpret_cast<CutePolarChartAxisRadialCall56>(taken[56]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[57]) {
      int handled = 0;
      CutePolarChartAxisRadialCall57 call = reinterpret_cast<CutePolarChartAxisRadialCall57>(taken[57]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[58]) {
      int handled = 0;
      CutePolarChartAxisRadialCall58 call = reinterpret_cast<CutePolarChartAxisRadialCall58>(taken[58]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::inputMethodEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[59]) {
      int handled = 0;
      CutePolarChartAxisRadialCall59 call = reinterpret_cast<CutePolarChartAxisRadialCall59>(taken[59]);
      const QVariant * given = call(this, static_cast<int>(query), &handled);
      if (handled && given) return *given;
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
    if (taken[60]) {
      int handled = 0;
      CutePolarChartAxisRadialCall60 call = reinterpret_cast<CutePolarChartAxisRadialCall60>(taken[60]);
      const QVariant * given = call(this, static_cast<int>(change), &value, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[61]) {
      int handled = 0;
      CutePolarChartAxisRadialCall61 call = reinterpret_cast<CutePolarChartAxisRadialCall61>(taken[61]);
      bool given = call(this, static_cast<int>(extension), &handled);
      if (handled) return given;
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
    if (taken[62]) {
      int handled = 0;
      CutePolarChartAxisRadialCall62 call = reinterpret_cast<CutePolarChartAxisRadialCall62>(taken[62]);
      call(this, static_cast<int>(extension), &variant, &handled);
      if (handled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[63]) {
      int handled = 0;
      CutePolarChartAxisRadialCall63 call = reinterpret_cast<CutePolarChartAxisRadialCall63>(taken[63]);
      const QVariant * given = call(this, &variant, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::extension(variant);
  }
#endif  // QT_CONFIG(graphicsview)
};

//  const QMetaObject *PolarChartAxisRadial::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20PolarChartAxisRadial10metaObjectEv(
    const PolarChartAxisRadial *self) {
  return self->metaObject();
}

//  void *PolarChartAxisRadial::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20PolarChartAxisRadial11qt_metacastEPKc(
    PolarChartAxisRadial *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int PolarChartAxisRadial::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20PolarChartAxisRadial11qt_metacallEN11QMetaObject4CallEiPPv(
    PolarChartAxisRadial *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString PolarChartAxisRadial::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20PolarChartAxisRadial2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(PolarChartAxisRadial::tr(s, c, n));
}

//  PolarChartAxisRadial::~PolarChartAxisRadial()
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadialD1Ev(PolarChartAxisRadial *self) {
  delete self;
}

//  Qt::Orientation PolarChartAxisRadial::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK20PolarChartAxisRadial11orientationEv(
    const PolarChartAxisRadial *self) {
  return self->orientation();
}

//  QSizeF PolarChartAxisRadial::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK20PolarChartAxisRadial8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const PolarChartAxisRadial *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  void PolarChartAxisRadial::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial14updateGeometryEv(
    PolarChartAxisRadial *self) {
  self->updateGeometry();
}

//  void PolarChartAxisRadial::createItems(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial11createItemsEi(
    PolarChartAxisRadial *self,
    int count) {
  self->createItems(count);
}

//  void PolarChartAxisRadial::updateMinorTickItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial20updateMinorTickItemsEv(
    PolarChartAxisRadial *self) {
  self->updateMinorTickItems();
}

//  qreal PolarChartAxisRadial::preferredAxisRadius(const QSizeF &maxSize)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20PolarChartAxisRadial19preferredAxisRadiusERK6QSizeF(
    PolarChartAxisRadial *self,
    const QSizeF *maxSize) {
  return self->preferredAxisRadius(*maxSize);
}

//  void PolarChartAxisRadial::handleArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial21handleArrowPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->handleArrowPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial20handleGridPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->handleGridPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleMinorArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial26handleMinorArrowPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->handleMinorArrowPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleMinorGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial25handleMinorGridPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->handleMinorGridPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleGridLineColorChanged(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial26handleGridLineColorChangedERK6QColor(
    PolarChartAxisRadial *self,
    const QColor *color) {
  self->handleGridLineColorChanged(*color);
}

//  void PolarChartAxisRadial::handleMinorGridLineColorChanged(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial31handleMinorGridLineColorChangedERK6QColor(
    PolarChartAxisRadial *self,
    const QColor *color) {
  self->handleMinorGridLineColorChanged(*color);
}

//  void PolarChartAxisRadial::updateMinorTickGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN20PolarChartAxisRadial23updateMinorTickGeometryEv(
    PolarChartAxisRadial *self) {
  self->updateMinorTickGeometry();
}

//  a Python function taken by a CutePolarChartAxisRadial, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_PolarChartAxisRadial(
    PolarChartAxisRadial *self,
    const char *key,
    void *call) {
  return static_cast<CutePolarChartAxisRadial *>(self)->take(key, call);
}

//  QSizeF PolarChartAxisRadial::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK20PolarChartAxisRadial8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const PolarChartAxisRadial *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(
      self->PolarChartAxisRadial::sizeHint(
          which,
          *constraint));
}

//  void PolarChartAxisRadial::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial14updateGeometryEv(
    PolarChartAxisRadial *self) {
  self->PolarChartAxisRadial::updateGeometry();
}

//  void PolarChartAxisRadial::createItems(int count)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial11createItemsEi(
    PolarChartAxisRadial *self,
    int count) {
  self->PolarChartAxisRadial::createItems(count);
}

//  void PolarChartAxisRadial::updateMinorTickItems()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial20updateMinorTickItemsEv(
    PolarChartAxisRadial *self) {
  self->PolarChartAxisRadial::updateMinorTickItems();
}

//  qreal PolarChartAxisRadial::preferredAxisRadius(const QSizeF &maxSize)
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZN20PolarChartAxisRadial19preferredAxisRadiusERK6QSizeF(
    PolarChartAxisRadial *self,
    const QSizeF *maxSize) {
  return self->PolarChartAxisRadial::preferredAxisRadius(*maxSize);
}

//  void PolarChartAxisRadial::handleArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial21handleArrowPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->PolarChartAxisRadial::handleArrowPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial20handleGridPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->PolarChartAxisRadial::handleGridPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleMinorArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial26handleMinorArrowPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->PolarChartAxisRadial::handleMinorArrowPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleMinorGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial25handleMinorGridPenChangedERK4QPen(
    PolarChartAxisRadial *self,
    const QPen *pen) {
  self->PolarChartAxisRadial::handleMinorGridPenChanged(*pen);
}

//  void PolarChartAxisRadial::handleGridLineColorChanged(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial26handleGridLineColorChangedERK6QColor(
    PolarChartAxisRadial *self,
    const QColor *color) {
  self->PolarChartAxisRadial::handleGridLineColorChanged(*color);
}

//  void PolarChartAxisRadial::handleMinorGridLineColorChanged(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20PolarChartAxisRadial31handleMinorGridLineColorChangedERK6QColor(
    PolarChartAxisRadial *self,
    const QColor *color) {
  self->PolarChartAxisRadial::handleMinorGridLineColorChanged(*color);
}
