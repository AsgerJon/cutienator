//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartlogvalueaxisx_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartlogvalueaxisx_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <cstring>
#include <QtCore/QList>

//  Only a class built on ChartLogValueAxisX may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnChartLogValueAxisX : ChartLogValueAxisX {
  using ChartLogValueAxisX::calculateLayout;
  using ChartLogValueAxisX::updateGeometry;
};

//  A ChartLogValueAxisX that Python can take functions over in. Every ChartLogValueAxisX
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteChartLogValueAxisXCall0)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef const QList<qreal> * (*CuteChartLogValueAxisXCall1)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall3)(const void *, const QRectF *, const QRectF *, int *);
typedef const QRectF * (*CuteChartLogValueAxisXCall4)(const void *, int *);
typedef bool (*CuteChartLogValueAxisXCall5)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall6)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall7)(const void *, const QList<qreal> *, int *);
typedef void (*CuteChartLogValueAxisXCall8)(const void *, const QPen *, int *);
typedef void (*CuteChartLogValueAxisXCall9)(const void *, const QPen *, int *);
typedef void (*CuteChartLogValueAxisXCall10)(const void *, const QBrush *, int *);
typedef void (*CuteChartLogValueAxisXCall11)(const void *, const QPen *, int *);
typedef void (*CuteChartLogValueAxisXCall12)(const void *, const QPen *, int *);
typedef void (*CuteChartLogValueAxisXCall13)(const void *, const QPen *, int *);
typedef void (*CuteChartLogValueAxisXCall14)(const void *, const QColor *, int *);
typedef void (*CuteChartLogValueAxisXCall15)(const void *, const QColor *, int *);
typedef void * (*CuteChartLogValueAxisXCall16)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteChartLogValueAxisXCall17)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall18)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall19)(const void *, ChartPresenter *, int *);
typedef void (*CuteChartLogValueAxisXCall20)(const void *, ChartThemeManager *, int *);
typedef void (*CuteChartLogValueAxisXCall21)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall22)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteChartLogValueAxisXCall23)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartLogValueAxisXCall24)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartLogValueAxisXCall25)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartLogValueAxisXCall26)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartLogValueAxisXCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartLogValueAxisXCall28)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall29)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall30)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall31)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteChartLogValueAxisXCall32)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall33)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall34)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall35)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall36)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteChartLogValueAxisXCall37)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteChartLogValueAxisXCall38)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall39)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall40)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall41)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall42)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall43)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall44)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall45)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall46)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall47)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall48)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall49)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall50)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall51)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall52)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall53)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall54)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall55)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall56)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall57)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall58)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteChartLogValueAxisXCall59)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteChartLogValueAxisXCall60)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteChartLogValueAxisXCall61)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteChartLogValueAxisXCall62)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteChartLogValueAxisXCall63)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteChartLogValueAxisX : public ChartLogValueAxisX {
public:
  using ChartLogValueAxisX::ChartLogValueAxisX;
  void *taken[64] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK16ChartAxisElement15calculateLayoutEv")) {
      taken[1] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN16ChartAxisElement11setGeometryERK6QRectFS2_")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement12gridGeometryEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement9emptyAxisEv")) {
      taken[5] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN16ChartAxisElement12updateLayoutERK5QListIdE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement21handleArrowPenChangedERK4QPen")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement20handleGridPenChangedERK4QPen")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement24handleShadesBrushChangedERK6QBrush")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement22handleShadesPenChangedERK4QPen")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleMinorArrowPenChangedERK4QPen")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement25handleMinorGridPenChangedERK4QPen")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleGridLineColorChangedERK6QColor")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement31handleMinorGridLineColorChangedERK6QColor")) {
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
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_")) {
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
  //  QSizeF ChartLogValueAxisX::sizeHint(Qt::SizeHint which, const QSizeF
  //      &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall0 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall0>(taken[0]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return ChartLogValueAxisX::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

  //  QList<qreal> ChartLogValueAxisX::calculateLayout() const
  QList<qreal> calculateLayout() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall1 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall1>(taken[1]);
      const QList<qreal> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return ChartLogValueAxisX::calculateLayout();
  }

#if QT_CONFIG(graphicsview)
  //  void ChartLogValueAxisX::updateGeometry()
  void updateGeometry() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall2 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartLogValueAxisX::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

  //  void CartesianChartAxis::setGeometry(const QRectF &axis, const QRectF
  //      &grid)
  void setGeometry(const QRectF &axis, const QRectF &grid) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall3 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall3>(taken[3]);
      cuteCall(this, &axis, &grid, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::setGeometry(axis, grid);
  }

  //  QRectF CartesianChartAxis::gridGeometry() const
  QRectF gridGeometry() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall4 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall4>(taken[4]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CartesianChartAxis::gridGeometry();
  }

  //  bool CartesianChartAxis::emptyAxis() const
  bool emptyAxis() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall5 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return CartesianChartAxis::emptyAxis();
  }

#if QT_CONFIG(graphicsview)
  //  void CartesianChartAxis::setGeometry(const QRectF &size)
  void setGeometry(const QRectF &size) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall6 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall6>(taken[6]);
      cuteCall(this, &size, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::setGeometry(size);
  }
#endif  // QT_CONFIG(graphicsview)

  //  void CartesianChartAxis::updateLayout(const QList<qreal> &layout)
  void updateLayout(const QList<qreal> &layout) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall7 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall7>(taken[7]);
      cuteCall(this, &layout, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::updateLayout(layout);
  }

  //  void CartesianChartAxis::handleArrowPenChanged(const QPen &pen)
  void handleArrowPenChanged(const QPen &pen) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall8 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall8>(taken[8]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleArrowPenChanged(pen);
  }

  //  void CartesianChartAxis::handleGridPenChanged(const QPen &pen)
  void handleGridPenChanged(const QPen &pen) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall9 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall9>(taken[9]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleGridPenChanged(pen);
  }

  //  void CartesianChartAxis::handleShadesBrushChanged(const QBrush
  //      &brush)
  void handleShadesBrushChanged(const QBrush &brush) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall10 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall10>(taken[10]);
      cuteCall(this, &brush, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleShadesBrushChanged(brush);
  }

  //  void CartesianChartAxis::handleShadesPenChanged(const QPen &pen)
  void handleShadesPenChanged(const QPen &pen) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall11 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall11>(taken[11]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleShadesPenChanged(pen);
  }

  //  void CartesianChartAxis::handleMinorArrowPenChanged(const QPen &pen)
  void handleMinorArrowPenChanged(const QPen &pen) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall12 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall12>(taken[12]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleMinorArrowPenChanged(pen);
  }

  //  void CartesianChartAxis::handleMinorGridPenChanged(const QPen &pen)
  void handleMinorGridPenChanged(const QPen &pen) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall13 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall13>(taken[13]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleMinorGridPenChanged(pen);
  }

  //  void CartesianChartAxis::handleGridLineColorChanged(const QColor
  //      &color)
  void handleGridLineColorChanged(const QColor &color) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall14 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall14>(taken[14]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleGridLineColorChanged(color);
  }

  //  void CartesianChartAxis::handleMinorGridLineColorChanged(const QColor
  //      &color)
  void handleMinorGridLineColorChanged(const QColor &color) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall15 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall15>(taken[15]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleMinorGridLineColorChanged(color);
  }

  //  AxisAnimation *ChartAxisElement::animation() const
  AxisAnimation *animation() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall16 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AxisAnimation *>(cuteGiven);
    }
    return ChartAxisElement::animation();
  }

#if QT_CONFIG(graphicsview)
  //  QRectF ChartAxisElement::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall17 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall18 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall18>(taken[18]);
      cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartAxisElement::paint(a0, a1, a2);
  }
#endif  // QT_CONFIG(graphicsview)

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall19 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall19>(taken[19]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall20 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall20>(taken[20]);
      cuteCall(this, manager, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall21 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall21>(taken[21]);
      cuteCall(this, dataSet, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setDataSet(dataSet);
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall22 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall23 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall24 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall25 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall26 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall27 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall27>(taken[27]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall28 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall28>(taken[28]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayoutItem::getContentsMargins(qreal *left, qreal *top,
  //      qreal *right, qreal *bottom) const
  void getContentsMargins(
      qreal *left,
      qreal *top,
      qreal *right,
      qreal *bottom) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall29 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall29>(taken[29]);
      cuteCall(this, left, top, right, bottom, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayoutItem::getContentsMargins(left, top, right, bottom);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall30 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall31 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall31>(taken[31]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::shape() const
  QPainterPath shape() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall32 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall32>(taken[32]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall33 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall34 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall35 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall36 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall37 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall37>(taken[37]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall38 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall38>(taken[38]);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall39 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall40 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall40>(taken[40]);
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
    if (taken[41]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall41 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall41>(taken[41]);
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
    if (taken[42]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall42 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall42>(taken[42]);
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
    if (taken[43]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall43 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall44 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall45 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall46 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall47 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall48 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall49 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall50 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall51 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall52 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall53 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall53>(taken[53]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall54 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall54>(taken[54]);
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
    if (taken[55]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall55 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall55>(taken[55]);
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
    if (taken[56]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall56 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall56>(taken[56]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall57 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall57>(taken[57]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall58 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall58>(taken[58]);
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
    if (taken[59]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall59 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall59>(taken[59]);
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
    if (taken[60]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall60 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall60>(taken[60]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall61 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall61>(taken[61]);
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
    if (taken[62]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall62 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall62>(taken[62]);
      cuteCall(this, static_cast<int>(extension), &variant, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteChartLogValueAxisXCall63 cuteCall = reinterpret_cast<CuteChartLogValueAxisXCall63>(taken[63]);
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
    return cuteClassMeta ? cuteClassMeta : ChartLogValueAxisX::metaObject();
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
    return ChartLogValueAxisX::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *ChartLogValueAxisX::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18ChartLogValueAxisX10metaObjectEv(
    const ChartLogValueAxisX *self) {
  return self->metaObject();
}

//  void *ChartLogValueAxisX::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18ChartLogValueAxisX11qt_metacastEPKc(
    ChartLogValueAxisX *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ChartLogValueAxisX::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18ChartLogValueAxisX11qt_metacallEN11QMetaObject4CallEiPPv(
    ChartLogValueAxisX *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ChartLogValueAxisX::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18ChartLogValueAxisX2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ChartLogValueAxisX::tr(s, c, n));
}

//  ChartLogValueAxisX::ChartLogValueAxisX(QLogValueAxis *axis, QGraphicsItem
//      *item)
extern "C" Q_DECL_EXPORT
ChartLogValueAxisX *ritual_ZN18ChartLogValueAxisXC1EP13QLogValueAxisP13QGraphicsItem(
    QLogValueAxis *axis,
    QGraphicsItem *item) {
  return new CuteChartLogValueAxisX(axis, item);
}

//  ChartLogValueAxisX::~ChartLogValueAxisX()
extern "C" Q_DECL_EXPORT
void ritual_ZN18ChartLogValueAxisXD1Ev(ChartLogValueAxisX *self) {
  delete self;
}

//  QSizeF ChartLogValueAxisX::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK18ChartLogValueAxisX8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const ChartLogValueAxisX *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  QList<qreal> ChartLogValueAxisX::calculateLayout() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_ZNK18ChartLogValueAxisX15calculateLayoutEv(
    const ChartLogValueAxisX *self) {
  return new QList<qreal>(self->calculateLayout());
}

//  void ChartLogValueAxisX::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18ChartLogValueAxisX14updateGeometryEv(
    ChartLogValueAxisX *self) {
  self->updateGeometry();
}

//  void ChartLogValueAxisX::handleBaseChanged(qreal base)
extern "C" Q_DECL_EXPORT
void ritual_ZN18ChartLogValueAxisX17handleBaseChangedEd(
    ChartLogValueAxisX *self,
    qreal base) {
  self->handleBaseChanged(base);
}

//  void ChartLogValueAxisX::handleLabelFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN18ChartLogValueAxisX24handleLabelFormatChangedERK7QString(
    ChartLogValueAxisX *self,
    const QString *format) {
  self->handleLabelFormatChanged(*format);
}

//  a Python function taken by a CuteChartLogValueAxisX, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_ChartLogValueAxisX(
    ChartLogValueAxisX *self,
    const char *key,
    void *call) {
  return static_cast<CuteChartLogValueAxisX *>(self)->take(key, call);
}

//  the method list moc wrote for ChartLogValueAxisX, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_ChartLogValueAxisX() {
  return &ChartLogValueAxisX::staticMetaObject;
}

//  QSizeF ChartLogValueAxisX::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK18ChartLogValueAxisX8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const ChartLogValueAxisX *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->ChartLogValueAxisX::sizeHint(which, *constraint));
}

//  void ChartLogValueAxisX::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18ChartLogValueAxisX14updateGeometryEv(
    ChartLogValueAxisX *self) {
  static_cast<OwnChartLogValueAxisX *>(self)->OwnChartLogValueAxisX::updateGeometry();
}

//  a QList<qreal> a ritual of ChartLogValueAxisX gave
extern "C" Q_DECL_EXPORT
void ritual_drop_ChartLogValueAxisX__QList_qreal(QList<qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLogValueAxis * ChartLogValueAxisX::m_axis
extern "C" Q_DECL_EXPORT
QLogValueAxis *ritual_get_18ChartLogValueAxisX6m_axis(
    ChartLogValueAxisX *self) {
  return self->m_axis;
}

//  writes the data member QLogValueAxis * ChartLogValueAxisX::m_axis
extern "C" Q_DECL_EXPORT
void ritual_set_18ChartLogValueAxisX6m_axis(
    ChartLogValueAxisX *self,
    QLogValueAxis *value) {
  self->m_axis = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<qreal> ChartLogValueAxisX::calculateLayout() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_own_ZNK18ChartLogValueAxisX15calculateLayoutEv(
    const ChartLogValueAxisX *self) {
  return new QList<qreal>(
      static_cast<const OwnChartLogValueAxisX *>(self)->OwnChartLogValueAxisX::calculateLayout());
}
