//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/polarchartlogvalueaxisradial_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/polarchartlogvalueaxisradial_p.h>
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
#include <QtCore/QList>

//  Only a class built on PolarChartLogValueAxisRadial may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnPolarChartLogValueAxisRadial : PolarChartLogValueAxisRadial {
  using PolarChartLogValueAxisRadial::calculateLayout;
  using PolarChartLogValueAxisRadial::createAxisLabels;
};

//  A PolarChartLogValueAxisRadial that Python can take functions over in. Every PolarChartLogValueAxisRadial
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<qreal> * (*CutePolarChartLogValueAxisRadialCall0)(const void *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall1)(const void *, const QList<qreal> *, int *);
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CutePolarChartLogValueAxisRadialCall2)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall3)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall4)(const void *, int, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall5)(const void *, int *);
typedef qreal (*CutePolarChartLogValueAxisRadialCall6)(const void *, const QSizeF *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall7)(const void *, const QPen *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall8)(const void *, const QPen *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall9)(const void *, const QPen *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall10)(const void *, const QPen *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall11)(const void *, const QColor *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall12)(const void *, const QColor *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall13)(const void *, const QRectF *, const QRectF *, int *);
typedef const QRectF * (*CutePolarChartLogValueAxisRadialCall14)(const void *, int *);
typedef bool (*CutePolarChartLogValueAxisRadialCall15)(const void *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall16)(const void *, const QList<qreal> *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall17)(const void *, const QBrush *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall18)(const void *, const QPen *, int *);
typedef void * (*CutePolarChartLogValueAxisRadialCall19)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CutePolarChartLogValueAxisRadialCall20)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall21)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall22)(const void *, ChartPresenter *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall23)(const void *, ChartThemeManager *, int *);
typedef void (*CutePolarChartLogValueAxisRadialCall24)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall25)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CutePolarChartLogValueAxisRadialCall26)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartLogValueAxisRadialCall27)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartLogValueAxisRadialCall28)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartLogValueAxisRadialCall29)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartLogValueAxisRadialCall30)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CutePolarChartLogValueAxisRadialCall31)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall32)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall33)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall34)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall35)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CutePolarChartLogValueAxisRadialCall36)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall37)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall38)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall39)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall40)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CutePolarChartLogValueAxisRadialCall41)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CutePolarChartLogValueAxisRadialCall42)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall43)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall44)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall45)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall46)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall47)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall48)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall49)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall50)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall51)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall52)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall53)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall54)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall55)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall56)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall57)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall58)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall59)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall60)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall61)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall62)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartLogValueAxisRadialCall63)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartLogValueAxisRadialCall64)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CutePolarChartLogValueAxisRadialCall65)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CutePolarChartLogValueAxisRadialCall66)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CutePolarChartLogValueAxisRadialCall67)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CutePolarChartLogValueAxisRadial : public PolarChartLogValueAxisRadial {
public:
  using PolarChartLogValueAxisRadial::PolarChartLogValueAxisRadial;
  void *taken[68] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16ChartAxisElement15calculateLayoutEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14PolarChartAxis16createAxisLabelsERK5QListIdE")) {
      taken[1] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN14PolarChartAxis11createItemsEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14PolarChartAxis20updateMinorTickItemsEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14PolarChartAxis19preferredAxisRadiusERK6QSizeF")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement21handleArrowPenChangedERK4QPen")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement20handleGridPenChangedERK4QPen")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleMinorArrowPenChangedERK4QPen")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement25handleMinorGridPenChangedERK4QPen")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleGridLineColorChangedERK6QColor")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement31handleMinorGridLineColorChangedERK6QColor")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement11setGeometryERK6QRectFS2_")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement12gridGeometryEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement9emptyAxisEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement12updateLayoutERK5QListIdE")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement24handleShadesBrushChangedERK6QBrush")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement22handleShadesPenChangedERK4QPen")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12ChartElement9animationEv")) {
      taken[19] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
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

  //  QList<qreal> PolarChartLogValueAxisRadial::calculateLayout() const
  QList<qreal> calculateLayout() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall0 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall0>(taken[0]);
      const QList<qreal> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarChartLogValueAxisRadial::calculateLayout();
  }

  //  void PolarChartLogValueAxisRadial::createAxisLabels(const
  //      QList<qreal> &layout)
  void createAxisLabels(const QList<qreal> &layout) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall1 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall1>(taken[1]);
      cuteCall(this, &layout, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartLogValueAxisRadial::createAxisLabels(layout);
  }

#if QT_CONFIG(graphicsview)
  //  QSizeF PolarChartAxisRadial::sizeHint(Qt::SizeHint which, const
  //      QSizeF &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall2 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall2>(taken[2]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarChartAxisRadial::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void PolarChartAxisRadial::updateGeometry()
  void updateGeometry() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall3 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

  //  void PolarChartAxisRadial::createItems(int count)
  void createItems(int count) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall4 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall4>(taken[4]);
      cuteCall(this, count, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::createItems(count);
  }

  //  void PolarChartAxisRadial::updateMinorTickItems()
  void updateMinorTickItems() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall5 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::updateMinorTickItems();
  }

  //  qreal PolarChartAxisRadial::preferredAxisRadius(const QSizeF
  //      &maxSize)
  qreal preferredAxisRadius(const QSizeF &maxSize) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall6 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall6>(taken[6]);
      qreal cuteGiven = cuteCall(this, &maxSize, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return PolarChartAxisRadial::preferredAxisRadius(maxSize);
  }

  //  void PolarChartAxisRadial::handleArrowPenChanged(const QPen &pen)
  void handleArrowPenChanged(const QPen &pen) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall7 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall7>(taken[7]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleArrowPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleGridPenChanged(const QPen &pen)
  void handleGridPenChanged(const QPen &pen) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall8 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall8>(taken[8]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleGridPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleMinorArrowPenChanged(const QPen
  //      &pen)
  void handleMinorArrowPenChanged(const QPen &pen) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall9 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall9>(taken[9]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleMinorArrowPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleMinorGridPenChanged(const QPen &pen)
  void handleMinorGridPenChanged(const QPen &pen) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall10 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall10>(taken[10]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleMinorGridPenChanged(pen);
  }

  //  void PolarChartAxisRadial::handleGridLineColorChanged(const QColor
  //      &color)
  void handleGridLineColorChanged(const QColor &color) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall11 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall11>(taken[11]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleGridLineColorChanged(color);
  }

  //  void PolarChartAxisRadial::handleMinorGridLineColorChanged(const
  //      QColor &color)
  void handleMinorGridLineColorChanged(const QColor &color) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall12 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall12>(taken[12]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxisRadial::handleMinorGridLineColorChanged(color);
  }

  //  void PolarChartAxis::setGeometry(const QRectF &axis, const QRectF
  //      &grid)
  void setGeometry(const QRectF &axis, const QRectF &grid) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall13 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall13>(taken[13]);
      cuteCall(this, &axis, &grid, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::setGeometry(axis, grid);
  }

  //  QRectF PolarChartAxis::gridGeometry() const
  QRectF gridGeometry() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall14 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall14>(taken[14]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return PolarChartAxis::gridGeometry();
  }

  //  bool PolarChartAxis::emptyAxis() const
  bool emptyAxis() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall15 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return PolarChartAxis::emptyAxis();
  }

  //  void PolarChartAxis::updateLayout(const QList<qreal> &layout)
  void updateLayout(const QList<qreal> &layout) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall16 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall16>(taken[16]);
      cuteCall(this, &layout, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::updateLayout(layout);
  }

  //  void PolarChartAxis::handleShadesBrushChanged(const QBrush &brush)
  void handleShadesBrushChanged(const QBrush &brush) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall17 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall17>(taken[17]);
      cuteCall(this, &brush, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::handleShadesBrushChanged(brush);
  }

  //  void PolarChartAxis::handleShadesPenChanged(const QPen &pen)
  void handleShadesPenChanged(const QPen &pen) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall18 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall18>(taken[18]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    PolarChartAxis::handleShadesPenChanged(pen);
  }

  //  AxisAnimation *ChartAxisElement::animation() const
  AxisAnimation *animation() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall19 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall19>(taken[19]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AxisAnimation *>(cuteGiven);
    }
    return ChartAxisElement::animation();
  }

#if QT_CONFIG(graphicsview)
  //  QRectF ChartAxisElement::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall20 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall21 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall21>(taken[21]);
      cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartAxisElement::paint(a0, a1, a2);
  }
#endif  // QT_CONFIG(graphicsview)

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall22 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall22>(taken[22]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall23 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall23>(taken[23]);
      cuteCall(this, manager, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CutePolarChartLogValueAxisRadialCall24 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall24>(taken[24]);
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
      CutePolarChartLogValueAxisRadialCall25 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall25>(taken[25]);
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
      CutePolarChartLogValueAxisRadialCall26 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall26>(taken[26]);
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
      CutePolarChartLogValueAxisRadialCall27 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall27>(taken[27]);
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
      CutePolarChartLogValueAxisRadialCall28 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall28>(taken[28]);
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
      CutePolarChartLogValueAxisRadialCall29 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall29>(taken[29]);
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
      CutePolarChartLogValueAxisRadialCall30 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall30>(taken[30]);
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
      CutePolarChartLogValueAxisRadialCall31 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall31>(taken[31]);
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
      CutePolarChartLogValueAxisRadialCall32 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall32>(taken[32]);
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
      CutePolarChartLogValueAxisRadialCall33 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall33>(taken[33]);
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
      CutePolarChartLogValueAxisRadialCall34 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall34>(taken[34]);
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
      CutePolarChartLogValueAxisRadialCall35 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall35>(taken[35]);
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
      CutePolarChartLogValueAxisRadialCall36 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall36>(taken[36]);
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
      CutePolarChartLogValueAxisRadialCall37 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall37>(taken[37]);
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
      CutePolarChartLogValueAxisRadialCall38 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall38>(taken[38]);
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
      CutePolarChartLogValueAxisRadialCall39 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall39>(taken[39]);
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
      CutePolarChartLogValueAxisRadialCall40 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall40>(taken[40]);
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
      CutePolarChartLogValueAxisRadialCall41 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall41>(taken[41]);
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
      CutePolarChartLogValueAxisRadialCall42 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall42>(taken[42]);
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
      CutePolarChartLogValueAxisRadialCall43 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall43>(taken[43]);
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
      CutePolarChartLogValueAxisRadialCall44 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall44>(taken[44]);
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
      CutePolarChartLogValueAxisRadialCall45 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall45>(taken[45]);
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
      CutePolarChartLogValueAxisRadialCall46 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall46>(taken[46]);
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
      CutePolarChartLogValueAxisRadialCall47 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall47>(taken[47]);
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
      CutePolarChartLogValueAxisRadialCall48 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall48>(taken[48]);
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
      CutePolarChartLogValueAxisRadialCall49 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall49>(taken[49]);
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
      CutePolarChartLogValueAxisRadialCall50 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall50>(taken[50]);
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
      CutePolarChartLogValueAxisRadialCall51 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall51>(taken[51]);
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
      CutePolarChartLogValueAxisRadialCall52 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall52>(taken[52]);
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
      CutePolarChartLogValueAxisRadialCall53 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall53>(taken[53]);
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
      CutePolarChartLogValueAxisRadialCall54 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall54>(taken[54]);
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
      CutePolarChartLogValueAxisRadialCall55 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall55>(taken[55]);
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
      CutePolarChartLogValueAxisRadialCall56 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall56>(taken[56]);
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
      CutePolarChartLogValueAxisRadialCall57 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall57>(taken[57]);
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
      CutePolarChartLogValueAxisRadialCall58 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall58>(taken[58]);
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
      CutePolarChartLogValueAxisRadialCall59 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall59>(taken[59]);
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
      CutePolarChartLogValueAxisRadialCall60 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall60>(taken[60]);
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
      CutePolarChartLogValueAxisRadialCall61 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall61>(taken[61]);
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
      CutePolarChartLogValueAxisRadialCall62 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall62>(taken[62]);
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
      CutePolarChartLogValueAxisRadialCall63 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall63>(taken[63]);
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
      CutePolarChartLogValueAxisRadialCall64 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall64>(taken[64]);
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
      CutePolarChartLogValueAxisRadialCall65 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall65>(taken[65]);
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
      CutePolarChartLogValueAxisRadialCall66 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall66>(taken[66]);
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
      CutePolarChartLogValueAxisRadialCall67 cuteCall = reinterpret_cast<CutePolarChartLogValueAxisRadialCall67>(taken[67]);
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
    return cuteClassMeta ? cuteClassMeta : PolarChartLogValueAxisRadial::metaObject();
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
    return PolarChartLogValueAxisRadial::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *PolarChartLogValueAxisRadial::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28PolarChartLogValueAxisRadial10metaObjectEv(
    const PolarChartLogValueAxisRadial *self) {
  return self->metaObject();
}

//  void *PolarChartLogValueAxisRadial::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28PolarChartLogValueAxisRadial11qt_metacastEPKc(
    PolarChartLogValueAxisRadial *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int PolarChartLogValueAxisRadial::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28PolarChartLogValueAxisRadial11qt_metacallEN11QMetaObject4CallEiPPv(
    PolarChartLogValueAxisRadial *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString PolarChartLogValueAxisRadial::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28PolarChartLogValueAxisRadial2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(PolarChartLogValueAxisRadial::tr(s, c, n));
}

//  PolarChartLogValueAxisRadial::PolarChartLogValueAxisRadial(QLogValueAxis
//      *axis, QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
PolarChartLogValueAxisRadial *ritual_ZN28PolarChartLogValueAxisRadialC1EP13QLogValueAxisP13QGraphicsItem(
    QLogValueAxis *axis,
    QGraphicsItem *item) {
  return new CutePolarChartLogValueAxisRadial(axis, item);
}

//  PolarChartLogValueAxisRadial::~PolarChartLogValueAxisRadial()
extern "C" Q_DECL_EXPORT
void ritual_ZN28PolarChartLogValueAxisRadialD1Ev(
    PolarChartLogValueAxisRadial *self) {
  delete self;
}

//  QList<qreal> PolarChartLogValueAxisRadial::calculateLayout() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_ZNK28PolarChartLogValueAxisRadial15calculateLayoutEv(
    const PolarChartLogValueAxisRadial *self) {
  return new QList<qreal>(self->calculateLayout());
}

//  void PolarChartLogValueAxisRadial::createAxisLabels(const QList<qreal>
//      &layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN28PolarChartLogValueAxisRadial16createAxisLabelsERK5QListIdE(
    PolarChartLogValueAxisRadial *self,
    const QList<qreal> *layout) {
  self->createAxisLabels(*layout);
}

//  void PolarChartLogValueAxisRadial::handleBaseChanged(qreal base)
extern "C" Q_DECL_EXPORT
void ritual_ZN28PolarChartLogValueAxisRadial17handleBaseChangedEd(
    PolarChartLogValueAxisRadial *self,
    qreal base) {
  self->handleBaseChanged(base);
}

//  void PolarChartLogValueAxisRadial::handleLabelFormatChanged(const QString
//      &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN28PolarChartLogValueAxisRadial24handleLabelFormatChangedERK7QString(
    PolarChartLogValueAxisRadial *self,
    const QString *format) {
  self->handleLabelFormatChanged(*format);
}

//  a Python function taken by a CutePolarChartLogValueAxisRadial, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_PolarChartLogValueAxisRadial(
    PolarChartLogValueAxisRadial *self,
    const char *key,
    void *call) {
  return static_cast<CutePolarChartLogValueAxisRadial *>(self)->take(key, call);
}

//  the method list moc wrote for PolarChartLogValueAxisRadial, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_PolarChartLogValueAxisRadial() {
  return &PolarChartLogValueAxisRadial::staticMetaObject;
}

//  a QList<qreal> a ritual of PolarChartLogValueAxisRadial gave
extern "C" Q_DECL_EXPORT
void ritual_drop_PolarChartLogValueAxisRadial__QList_qreal(
    QList<qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<qreal> PolarChartLogValueAxisRadial::calculateLayout() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_own_ZNK28PolarChartLogValueAxisRadial15calculateLayoutEv(
    const PolarChartLogValueAxisRadial *self) {
  return new QList<qreal>(
      static_cast<const OwnPolarChartLogValueAxisRadial *>(self)->OwnPolarChartLogValueAxisRadial::calculateLayout());
}

//  void PolarChartLogValueAxisRadial::createAxisLabels(const QList<qreal>
//      &layout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28PolarChartLogValueAxisRadial16createAxisLabelsERK5QListIdE(
    PolarChartLogValueAxisRadial *self,
    const QList<qreal> *layout) {
  static_cast<OwnPolarChartLogValueAxisRadial *>(self)->OwnPolarChartLogValueAxisRadial::createAxisLabels(
      *layout);
}
