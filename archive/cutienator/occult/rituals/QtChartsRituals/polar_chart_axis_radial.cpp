//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/polarchartaxisradial_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/polarchartaxisradial_p.h>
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
typedef void (*CutePolarChartAxisRadialCall14)(const void *, const QList<qreal> *, int *);
typedef void (*CutePolarChartAxisRadialCall15)(const void *, const QList<qreal> *, int *);
typedef void (*CutePolarChartAxisRadialCall16)(const void *, const QBrush *, int *);
typedef void (*CutePolarChartAxisRadialCall17)(const void *, const QPen *, int *);
typedef void * (*CutePolarChartAxisRadialCall18)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CutePolarChartAxisRadialCall19)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall20)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef const QList<qreal> * (*CutePolarChartAxisRadialCall21)(const void *, int *);
typedef void (*CutePolarChartAxisRadialCall22)(const void *, ChartPresenter *, int *);
typedef void (*CutePolarChartAxisRadialCall23)(const void *, ChartThemeManager *, int *);
typedef void (*CutePolarChartAxisRadialCall24)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall25)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePolarChartAxisRadialCall26)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall27)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall28)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall29)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall30)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartAxisRadialCall31)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall32)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall33)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall34)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall35)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CutePolarChartAxisRadialCall36)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall37)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall38)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall39)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall40)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CutePolarChartAxisRadialCall41)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CutePolarChartAxisRadialCall42)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall43)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall44)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall45)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall46)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall47)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall48)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall49)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall50)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall51)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall52)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall53)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall54)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall55)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall56)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall57)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall58)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall59)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall60)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall61)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall62)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartAxisRadialCall63)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartAxisRadialCall64)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartAxisRadialCall65)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartAxisRadialCall66)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartAxisRadialCall67)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CutePolarChartAxisRadial : public PolarChartAxisRadial {
public:
  using PolarChartAxisRadial::PolarChartAxisRadial;
  void *taken[68] = {};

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
    if (!std::strcmp(key, "_ZN16ChartAxisElement12updateLayoutERK5QListIdE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14PolarChartAxis16createAxisLabelsERK5QListIdE")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement24handleShadesBrushChangedERK6QBrush")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement22handleShadesPenChangedERK4QPen")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12ChartElement9animationEv")) {
      taken[18] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK16ChartAxisElement15calculateLayoutEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement12setPresenterEP14ChartPresenter")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement15setThemeManagerEP17ChartThemeManager")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12ChartElement10setDataSetEP12ChartDataSet")) {
      taken[24] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem7isEmptyEv")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[60] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[61] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[62] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[63] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[64] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[65] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[66] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[67] = call;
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
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall0 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall0>(taken[0]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarChartAxisRadial::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void PolarChartAxisRadial::updateGeometry()
  void updateGeometry() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall1 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

  //  void PolarChartAxisRadial::createItems(int count)
  void createItems(int count) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall2 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall2>(taken[2]);
      cuteCall(this, count, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::createItems(count);
  }

  //  void PolarChartAxisRadial::updateMinorTickItems()
  void updateMinorTickItems() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall3 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::updateMinorTickItems();
  }

  //  qreal PolarChartAxisRadial::preferredAxisRadius(const QSizeF
  //      &maxSize)
  qreal preferredAxisRadius(const QSizeF &maxSize) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall4 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall4>(taken[4]);
      qreal cuteGiven = cuteCall(this, &maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return PolarChartAxisRadial::preferredAxisRadius(maxSize);
  }

  //  void PolarChartAxisRadial::handleArrowPenChanged(const QPen &pen)
  void handleArrowPenChanged(const QPen &pen) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall5 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall5>(taken[5]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleArrowPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleGridPenChanged(const QPen &pen)
  void handleGridPenChanged(const QPen &pen) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall6 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall6>(taken[6]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleGridPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleMinorArrowPenChanged(const QPen
  //      &pen)
  void handleMinorArrowPenChanged(const QPen &pen) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall7 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall7>(taken[7]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleMinorArrowPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleMinorGridPenChanged(const QPen &pen)
  void handleMinorGridPenChanged(const QPen &pen) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall8 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall8>(taken[8]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleMinorGridPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleGridLineColorChanged(const QColor
  //      &color)
  void handleGridLineColorChanged(const QColor &color) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall9 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall9>(taken[9]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleGridLineColorChanged(color);
  }

  //  void PolarChartAxisRadial::handleMinorGridLineColorChanged(const
  //      QColor &color)
  void handleMinorGridLineColorChanged(const QColor &color) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall10 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall10>(taken[10]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleMinorGridLineColorChanged(color);
  }

  //  void PolarChartAxis::setGeometry(const QRectF &axis, const QRectF
  //      &grid)
  void setGeometry(const QRectF &axis, const QRectF &grid) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall11 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall11>(taken[11]);
      cuteCall(this, &axis, &grid, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::setGeometry(axis, grid);
  }

  //  QRectF PolarChartAxis::gridGeometry() const
  QRectF gridGeometry() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall12 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall12>(taken[12]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarChartAxis::gridGeometry();
  }

  //  bool PolarChartAxis::emptyAxis() const
  bool emptyAxis() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall13 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return PolarChartAxis::emptyAxis();
  }

  //  void PolarChartAxis::updateLayout(const QList<qreal> &layout)
  void updateLayout(const QList<qreal> &layout) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall14 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall14>(taken[14]);
      cuteCall(this, &layout, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::updateLayout(layout);
  }

  //  void PolarChartAxis::createAxisLabels(const QList<qreal> &layout)
  void createAxisLabels(const QList<qreal> &layout) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall15 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall15>(taken[15]);
      cuteCall(this, &layout, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void PolarChartAxis::handleShadesBrushChanged(const QBrush &brush)
  void handleShadesBrushChanged(const QBrush &brush) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall16 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall16>(taken[16]);
      cuteCall(this, &brush, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::handleShadesBrushChanged(brush);
  }

  //  void PolarChartAxis::handleShadesPenChanged(const QPen &pen)
  void handleShadesPenChanged(const QPen &pen) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall17 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall17>(taken[17]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::handleShadesPenChanged(pen);
  }

  //  AxisAnimation *ChartAxisElement::animation() const
  AxisAnimation *animation() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall18 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall18>(taken[18]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AxisAnimation *>(cuteGiven);
    }
    return ChartAxisElement::animation();
  }

#if QT_CONFIG(graphicsview)
  //  QRectF ChartAxisElement::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall19 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall19>(taken[19]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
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
    if (taken[20]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall20 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall20>(taken[20]);
      cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartAxisElement::paint(a0, a1, a2);
  }
#endif  // QT_CONFIG(graphicsview)

  //  QList<qreal> ChartAxisElement::calculateLayout() const
  QList<qreal> calculateLayout() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall21 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall21>(taken[21]);
      const QList<qreal> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<qreal>();
  }

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall22 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall22>(taken[22]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall23 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall23>(taken[23]);
      cuteCall(this, manager, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall24 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall24>(taken[24]);
      cuteCall(this, dataSet, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setDataSet(dataSet);
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall25 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall26 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall27 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall28 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall29 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall30 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall30>(taken[30]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall31 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall31>(taken[31]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayoutItem::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall32 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall32>(taken[32]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayoutItem::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayoutItem::getContentsMargins(qreal *left, qreal *top,
  //      qreal *right, qreal *bottom) const
  void getContentsMargins(
      qreal *left,
      qreal *top,
      qreal *right,
      qreal *bottom) const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall33 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall33>(taken[33]);
      cuteCall(this, left, top, right, bottom, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayoutItem::getContentsMargins(left, top, right, bottom);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall34 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall35 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall35>(taken[35]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::shape() const
  QPainterPath shape() const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall36 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall36>(taken[36]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall37 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall38 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall38>(taken[38]);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall39 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall40 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall40>(taken[40]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall41 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall41>(taken[41]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall42 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall42>(taken[42]);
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
    if (taken[43]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall43 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall44 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall44>(taken[44]);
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
    if (taken[45]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall45 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall45>(taken[45]);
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
    if (taken[46]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall46 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall46>(taken[46]);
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
    if (taken[47]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall47 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall48 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall49 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall50 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall51 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall52 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall53 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall53>(taken[53]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall54 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall54>(taken[54]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall55 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall55>(taken[55]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[56]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall56 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall56>(taken[56]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall57 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall57>(taken[57]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall58 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall58>(taken[58]);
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
    if (taken[59]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall59 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall59>(taken[59]);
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
    if (taken[60]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall60 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall60>(taken[60]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[61]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall61 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall61>(taken[61]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[62]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall62 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall62>(taken[62]);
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
    if (taken[63]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall63 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall63>(taken[63]);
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
    if (taken[64]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall64 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall64>(taken[64]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[65]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall65 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall65>(taken[65]);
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
    if (taken[66]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall66 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall66>(taken[66]);
      cuteCall(this, static_cast<int>(extension), &variant, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[67]) {
      int cuteHandled = 0;
      CutePolarChartAxisRadialCall67 cuteCall = reinterpret_cast<CutePolarChartAxisRadialCall67>(taken[67]);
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
    return cuteClassMeta ? cuteClassMeta : PolarChartAxisRadial::metaObject();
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
    return PolarChartAxisRadial::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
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

//  the method list moc wrote for PolarChartAxisRadial, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_PolarChartAxisRadial() {
  return &PolarChartAxisRadial::staticMetaObject;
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  PolarChartAxisRadial::PolarChartAxisRadial(QAbstractAxis *axis,
//      QGraphicsItem *item, bool intervalAxis)
extern "C" Q_DECL_EXPORT
PolarChartAxisRadial *ritual_ZN20PolarChartAxisRadialC1EP13QAbstractAxisP13QGraphicsItemb(
    QAbstractAxis *axis,
    QGraphicsItem *item,
    bool intervalAxis) {
  return new CutePolarChartAxisRadial(axis, item, intervalAxis);
}
