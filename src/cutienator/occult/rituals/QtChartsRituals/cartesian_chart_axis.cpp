//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/cartesianchartaxis_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/cartesianchartaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  Only a class built on CartesianChartAxis may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnCartesianChartAxis : CartesianChartAxis {
  using CartesianChartAxis::setGeometry;
  using CartesianChartAxis::updateLayout;
};

//  A CartesianChartAxis that Python can take functions over in. Every CartesianChartAxis
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteCartesianChartAxisCall0)(const void *, const QRectF *, const QRectF *, int *);
typedef const QRectF * (*CuteCartesianChartAxisCall1)(const void *, int *);
typedef bool (*CuteCartesianChartAxisCall2)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteCartesianChartAxisCall3)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall4)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall5)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall6)(const void *, const QList<qreal> *, int *);
typedef void (*CuteCartesianChartAxisCall7)(const void *, const QPen *, int *);
typedef void (*CuteCartesianChartAxisCall8)(const void *, const QPen *, int *);
typedef void (*CuteCartesianChartAxisCall9)(const void *, const QBrush *, int *);
typedef void (*CuteCartesianChartAxisCall10)(const void *, const QPen *, int *);
typedef void (*CuteCartesianChartAxisCall11)(const void *, const QPen *, int *);
typedef void (*CuteCartesianChartAxisCall12)(const void *, const QPen *, int *);
typedef void (*CuteCartesianChartAxisCall13)(const void *, const QColor *, int *);
typedef void (*CuteCartesianChartAxisCall14)(const void *, const QColor *, int *);
typedef void * (*CuteCartesianChartAxisCall15)(const void *, int *);
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteCartesianChartAxisCall16)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall17)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
typedef const QList<qreal> * (*CuteCartesianChartAxisCall18)(const void *, int *);
typedef void (*CuteCartesianChartAxisCall19)(const void *, ChartPresenter *, int *);
typedef void (*CuteCartesianChartAxisCall20)(const void *, ChartThemeManager *, int *);
typedef void (*CuteCartesianChartAxisCall21)(const void *, ChartDataSet *, int *);
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall22)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteCartesianChartAxisCall23)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCartesianChartAxisCall24)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCartesianChartAxisCall25)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCartesianChartAxisCall26)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCartesianChartAxisCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCartesianChartAxisCall28)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall29)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall30)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall31)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteCartesianChartAxisCall32)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall33)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall34)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall35)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall36)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteCartesianChartAxisCall37)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteCartesianChartAxisCall38)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall39)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall40)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall41)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall42)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall43)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall44)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall45)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall46)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall47)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall48)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall49)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall50)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall51)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall52)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall53)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall54)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall55)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall56)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall57)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall58)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteCartesianChartAxisCall59)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteCartesianChartAxisCall60)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCartesianChartAxisCall61)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCartesianChartAxisCall62)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteCartesianChartAxisCall63)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteCartesianChartAxis : public CartesianChartAxis {
public:
  using CartesianChartAxis::CartesianChartAxis;
  void *taken[64] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16ChartAxisElement11setGeometryERK6QRectFS2_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement12gridGeometryEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16ChartAxisElement9emptyAxisEv")) {
      taken[2] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN16ChartAxisElement12updateLayoutERK5QListIdE")) {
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
    if (!std::strcmp(key, "_ZN16ChartAxisElement24handleShadesBrushChangedERK6QBrush")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement22handleShadesPenChangedERK4QPen")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleMinorArrowPenChangedERK4QPen")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement25handleMinorGridPenChangedERK4QPen")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement26handleGridLineColorChangedERK6QColor")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16ChartAxisElement31handleMinorGridLineColorChangedERK6QColor")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12ChartElement9animationEv")) {
      taken[15] = call;
      return true;
    }
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK16ChartAxisElement15calculateLayoutEv")) {
      taken[18] = call;
      return true;
    }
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

  //  void CartesianChartAxis::setGeometry(const QRectF &axis, const QRectF
  //      &grid)
  void setGeometry(const QRectF &axis, const QRectF &grid) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall0 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall0>(taken[0]);
      cuteCall(this, &axis, &grid, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::setGeometry(axis, grid);
  }

  //  QRectF CartesianChartAxis::gridGeometry() const
  QRectF gridGeometry() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall1 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall1>(taken[1]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CartesianChartAxis::gridGeometry();
  }

  //  bool CartesianChartAxis::emptyAxis() const
  bool emptyAxis() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall2 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return CartesianChartAxis::emptyAxis();
  }

#if QT_CONFIG(graphicsview)
  //  QSizeF CartesianChartAxis::sizeHint(Qt::SizeHint which, const QSizeF
  //      &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall3 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall3>(taken[3]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CartesianChartAxis::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void CartesianChartAxis::setGeometry(const QRectF &size)
  void setGeometry(const QRectF &size) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall4 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall4>(taken[4]);
      cuteCall(this, &size, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::setGeometry(size);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void CartesianChartAxis::updateGeometry()
  void updateGeometry() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall5 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(graphicsview)

  //  void CartesianChartAxis::updateLayout(const QList<qreal> &layout)
  void updateLayout(const QList<qreal> &layout) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall6 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall6>(taken[6]);
      cuteCall(this, &layout, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::updateLayout(layout);
  }

  //  void CartesianChartAxis::handleArrowPenChanged(const QPen &pen)
  void handleArrowPenChanged(const QPen &pen) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall7 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall7>(taken[7]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleArrowPenChanged(pen);
  }

  //  void CartesianChartAxis::handleGridPenChanged(const QPen &pen)
  void handleGridPenChanged(const QPen &pen) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall8 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall8>(taken[8]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleGridPenChanged(pen);
  }

  //  void CartesianChartAxis::handleShadesBrushChanged(const QBrush
  //      &brush)
  void handleShadesBrushChanged(const QBrush &brush) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall9 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall9>(taken[9]);
      cuteCall(this, &brush, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleShadesBrushChanged(brush);
  }

  //  void CartesianChartAxis::handleShadesPenChanged(const QPen &pen)
  void handleShadesPenChanged(const QPen &pen) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall10 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall10>(taken[10]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleShadesPenChanged(pen);
  }

  //  void CartesianChartAxis::handleMinorArrowPenChanged(const QPen &pen)
  void handleMinorArrowPenChanged(const QPen &pen) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall11 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall11>(taken[11]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleMinorArrowPenChanged(pen);
  }

  //  void CartesianChartAxis::handleMinorGridPenChanged(const QPen &pen)
  void handleMinorGridPenChanged(const QPen &pen) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall12 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall12>(taken[12]);
      cuteCall(this, &pen, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleMinorGridPenChanged(pen);
  }

  //  void CartesianChartAxis::handleGridLineColorChanged(const QColor
  //      &color)
  void handleGridLineColorChanged(const QColor &color) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall13 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall13>(taken[13]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleGridLineColorChanged(color);
  }

  //  void CartesianChartAxis::handleMinorGridLineColorChanged(const QColor
  //      &color)
  void handleMinorGridLineColorChanged(const QColor &color) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall14 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall14>(taken[14]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
    CartesianChartAxis::handleMinorGridLineColorChanged(color);
  }

  //  AxisAnimation *ChartAxisElement::animation() const
  AxisAnimation *animation() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall15 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AxisAnimation *>(cuteGiven);
    }
    return ChartAxisElement::animation();
  }

#if QT_CONFIG(graphicsview)
  //  QRectF ChartAxisElement::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall16 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall17 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall17>(taken[17]);
      cuteCall(this, a0, a1, a2, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartAxisElement::paint(a0, a1, a2);
  }
#endif  // QT_CONFIG(graphicsview)

  //  QList<qreal> ChartAxisElement::calculateLayout() const
  QList<qreal> calculateLayout() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall18 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall18>(taken[18]);
      const QList<qreal> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<qreal>();
  }

  //  void ChartElement::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall19 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall19>(taken[19]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setPresenter(presenter);
  }

  //  void ChartElement::setThemeManager(ChartThemeManager *manager)
  void setThemeManager(ChartThemeManager *manager) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall20 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall20>(taken[20]);
      cuteCall(this, manager, &cuteHandled);
      if (cuteHandled) return;
    }
    ChartElement::setThemeManager(manager);
  }

  //  void ChartElement::setDataSet(ChartDataSet *dataSet)
  void setDataSet(ChartDataSet *dataSet) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteCartesianChartAxisCall21 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall21>(taken[21]);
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
      CuteCartesianChartAxisCall22 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall22>(taken[22]);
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
      CuteCartesianChartAxisCall23 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall23>(taken[23]);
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
      CuteCartesianChartAxisCall24 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall24>(taken[24]);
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
      CuteCartesianChartAxisCall25 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall25>(taken[25]);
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
      CuteCartesianChartAxisCall26 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall26>(taken[26]);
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
      CuteCartesianChartAxisCall27 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall27>(taken[27]);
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
      CuteCartesianChartAxisCall28 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall28>(taken[28]);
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
      CuteCartesianChartAxisCall29 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall29>(taken[29]);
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
      CuteCartesianChartAxisCall30 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall30>(taken[30]);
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
      CuteCartesianChartAxisCall31 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall31>(taken[31]);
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
      CuteCartesianChartAxisCall32 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall32>(taken[32]);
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
      CuteCartesianChartAxisCall33 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall33>(taken[33]);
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
      CuteCartesianChartAxisCall34 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall34>(taken[34]);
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
      CuteCartesianChartAxisCall35 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall35>(taken[35]);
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
      CuteCartesianChartAxisCall36 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall36>(taken[36]);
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
      CuteCartesianChartAxisCall37 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall37>(taken[37]);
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
      CuteCartesianChartAxisCall38 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall38>(taken[38]);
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
      CuteCartesianChartAxisCall39 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall39>(taken[39]);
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
      CuteCartesianChartAxisCall40 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall40>(taken[40]);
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
      CuteCartesianChartAxisCall41 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall41>(taken[41]);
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
      CuteCartesianChartAxisCall42 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall42>(taken[42]);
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
      CuteCartesianChartAxisCall43 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall43>(taken[43]);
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
      CuteCartesianChartAxisCall44 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall44>(taken[44]);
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
      CuteCartesianChartAxisCall45 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall45>(taken[45]);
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
      CuteCartesianChartAxisCall46 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall46>(taken[46]);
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
      CuteCartesianChartAxisCall47 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall47>(taken[47]);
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
      CuteCartesianChartAxisCall48 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall48>(taken[48]);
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
      CuteCartesianChartAxisCall49 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall49>(taken[49]);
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
      CuteCartesianChartAxisCall50 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall50>(taken[50]);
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
      CuteCartesianChartAxisCall51 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall51>(taken[51]);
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
      CuteCartesianChartAxisCall52 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall52>(taken[52]);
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
      CuteCartesianChartAxisCall53 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall53>(taken[53]);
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
      CuteCartesianChartAxisCall54 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall54>(taken[54]);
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
      CuteCartesianChartAxisCall55 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall55>(taken[55]);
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
      CuteCartesianChartAxisCall56 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall56>(taken[56]);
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
      CuteCartesianChartAxisCall57 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall57>(taken[57]);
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
      CuteCartesianChartAxisCall58 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall58>(taken[58]);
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
      CuteCartesianChartAxisCall59 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall59>(taken[59]);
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
      CuteCartesianChartAxisCall60 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall60>(taken[60]);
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
      CuteCartesianChartAxisCall61 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall61>(taken[61]);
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
      CuteCartesianChartAxisCall62 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall62>(taken[62]);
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
      CuteCartesianChartAxisCall63 cuteCall = reinterpret_cast<CuteCartesianChartAxisCall63>(taken[63]);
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
    return cuteClassMeta ? cuteClassMeta : CartesianChartAxis::metaObject();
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
    return CartesianChartAxis::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *CartesianChartAxis::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18CartesianChartAxis10metaObjectEv(
    const CartesianChartAxis *self) {
  return self->metaObject();
}

//  void *CartesianChartAxis::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18CartesianChartAxis11qt_metacastEPKc(
    CartesianChartAxis *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int CartesianChartAxis::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18CartesianChartAxis11qt_metacallEN11QMetaObject4CallEiPPv(
    CartesianChartAxis *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString CartesianChartAxis::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18CartesianChartAxis2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(CartesianChartAxis::tr(s, c, n));
}

//  CartesianChartAxis::~CartesianChartAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxisD1Ev(CartesianChartAxis *self) {
  delete self;
}

//  void CartesianChartAxis::setGeometry(const QRectF &axis, const QRectF
//      &grid)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis11setGeometryERK6QRectFS2_(
    CartesianChartAxis *self,
    const QRectF *axis,
    const QRectF *grid) {
  self->setGeometry(*axis, *grid);
}

//  QRectF CartesianChartAxis::gridGeometry() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK18CartesianChartAxis12gridGeometryEv(
    const CartesianChartAxis *self) {
  return new QRectF(self->gridGeometry());
}

//  bool CartesianChartAxis::emptyAxis() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18CartesianChartAxis9emptyAxisEv(
    const CartesianChartAxis *self) {
  return self->emptyAxis();
}

//  QSizeF CartesianChartAxis::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK18CartesianChartAxis8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const CartesianChartAxis *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  void CartesianChartAxis::setDateTimeLabelsFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis23setDateTimeLabelsFormatERK7QString(
    CartesianChartAxis *self,
    const QString *format) {
  self->setDateTimeLabelsFormat(*format);
}

//  void CartesianChartAxis::setGeometry(const QRectF &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis11setGeometryERK6QRectF(
    CartesianChartAxis *self,
    const QRectF *size) {
  self->setGeometry(*size);
}

//  void CartesianChartAxis::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis14updateGeometryEv(
    CartesianChartAxis *self) {
  self->updateGeometry();
}

//  void CartesianChartAxis::updateLayout(const QList<qreal> &layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis12updateLayoutERK5QListIdE(
    CartesianChartAxis *self,
    const QList<qreal> *layout) {
  self->updateLayout(*layout);
}

//  void CartesianChartAxis::handleArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis21handleArrowPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->handleArrowPenChanged(*pen);
}

//  void CartesianChartAxis::handleGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis20handleGridPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->handleGridPenChanged(*pen);
}

//  void CartesianChartAxis::handleShadesBrushChanged(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis24handleShadesBrushChangedERK6QBrush(
    CartesianChartAxis *self,
    const QBrush *brush) {
  self->handleShadesBrushChanged(*brush);
}

//  void CartesianChartAxis::handleShadesPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis22handleShadesPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->handleShadesPenChanged(*pen);
}

//  void CartesianChartAxis::handleMinorArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis26handleMinorArrowPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->handleMinorArrowPenChanged(*pen);
}

//  void CartesianChartAxis::handleMinorGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis25handleMinorGridPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->handleMinorGridPenChanged(*pen);
}

//  void CartesianChartAxis::handleGridLineColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis26handleGridLineColorChangedERK6QColor(
    CartesianChartAxis *self,
    const QColor *color) {
  self->handleGridLineColorChanged(*color);
}

//  void CartesianChartAxis::handleMinorGridLineColorChanged(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis31handleMinorGridLineColorChangedERK6QColor(
    CartesianChartAxis *self,
    const QColor *color) {
  self->handleMinorGridLineColorChanged(*color);
}

//  void CartesianChartAxis::updateLabelsValues(QValueAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis18updateLabelsValuesEP10QValueAxis(
    CartesianChartAxis *self,
    QValueAxis *axis) {
  self->updateLabelsValues(axis);
}

//  void CartesianChartAxis::updateLabelsDateTimes()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis21updateLabelsDateTimesEv(
    CartesianChartAxis *self) {
  self->updateLabelsDateTimes();
}

//  void CartesianChartAxis::createItems(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis11createItemsEi(
    CartesianChartAxis *self,
    int count) {
  self->createItems(count);
}

//  void CartesianChartAxis::deleteItems(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis11deleteItemsEi(
    CartesianChartAxis *self,
    int count) {
  self->deleteItems(count);
}

//  void CartesianChartAxis::updateMinorTickItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN18CartesianChartAxis20updateMinorTickItemsEv(
    CartesianChartAxis *self) {
  self->updateMinorTickItems();
}

//  a Python function taken by a CuteCartesianChartAxis, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_CartesianChartAxis(
    CartesianChartAxis *self,
    const char *key,
    void *call) {
  return static_cast<CuteCartesianChartAxis *>(self)->take(key, call);
}

//  the method list moc wrote for CartesianChartAxis, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_CartesianChartAxis() {
  return &CartesianChartAxis::staticMetaObject;
}

//  void CartesianChartAxis::setGeometry(const QRectF &axis, const QRectF
//      &grid)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis11setGeometryERK6QRectFS2_(
    CartesianChartAxis *self,
    const QRectF *axis,
    const QRectF *grid) {
  self->CartesianChartAxis::setGeometry(*axis, *grid);
}

//  QRectF CartesianChartAxis::gridGeometry() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK18CartesianChartAxis12gridGeometryEv(
    const CartesianChartAxis *self) {
  return new QRectF(self->CartesianChartAxis::gridGeometry());
}

//  bool CartesianChartAxis::emptyAxis() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18CartesianChartAxis9emptyAxisEv(
    const CartesianChartAxis *self) {
  return self->CartesianChartAxis::emptyAxis();
}

//  QSizeF CartesianChartAxis::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK18CartesianChartAxis8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const CartesianChartAxis *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->CartesianChartAxis::sizeHint(which, *constraint));
}

//  void CartesianChartAxis::setGeometry(const QRectF &size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis11setGeometryERK6QRectF(
    CartesianChartAxis *self,
    const QRectF *size) {
  static_cast<OwnCartesianChartAxis *>(self)->OwnCartesianChartAxis::setGeometry(
      *size);
}

//  void CartesianChartAxis::handleArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis21handleArrowPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->CartesianChartAxis::handleArrowPenChanged(*pen);
}

//  void CartesianChartAxis::handleGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis20handleGridPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->CartesianChartAxis::handleGridPenChanged(*pen);
}

//  void CartesianChartAxis::handleShadesBrushChanged(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis24handleShadesBrushChangedERK6QBrush(
    CartesianChartAxis *self,
    const QBrush *brush) {
  self->CartesianChartAxis::handleShadesBrushChanged(*brush);
}

//  void CartesianChartAxis::handleShadesPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis22handleShadesPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->CartesianChartAxis::handleShadesPenChanged(*pen);
}

//  void CartesianChartAxis::handleMinorArrowPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis26handleMinorArrowPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->CartesianChartAxis::handleMinorArrowPenChanged(*pen);
}

//  void CartesianChartAxis::handleMinorGridPenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis25handleMinorGridPenChangedERK4QPen(
    CartesianChartAxis *self,
    const QPen *pen) {
  self->CartesianChartAxis::handleMinorGridPenChanged(*pen);
}

//  void CartesianChartAxis::handleGridLineColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis26handleGridLineColorChangedERK6QColor(
    CartesianChartAxis *self,
    const QColor *color) {
  self->CartesianChartAxis::handleGridLineColorChanged(*color);
}

//  void CartesianChartAxis::handleMinorGridLineColorChanged(const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis31handleMinorGridLineColorChangedERK6QColor(
    CartesianChartAxis *self,
    const QColor *color) {
  self->CartesianChartAxis::handleMinorGridLineColorChanged(*color);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRectF CartesianChartAxis::m_gridRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_18CartesianChartAxis10m_gridRect(
    CartesianChartAxis *self) {
  return &self->m_gridRect;
}

//  writes the data member QRectF CartesianChartAxis::m_gridRect
extern "C" Q_DECL_EXPORT
void ritual_set_18CartesianChartAxis10m_gridRect(
    CartesianChartAxis *self,
    const QRectF *value) {
  self->m_gridRect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  CartesianChartAxis::CartesianChartAxis(QAbstractAxis *axis, QGraphicsItem
//      *item, bool intervalAxis)
extern "C" Q_DECL_EXPORT
CartesianChartAxis *ritual_ZN18CartesianChartAxisC1EP13QAbstractAxisP13QGraphicsItemb(
    QAbstractAxis *axis,
    QGraphicsItem *item,
    bool intervalAxis) {
  return new CuteCartesianChartAxis(axis, item, intervalAxis);
}

//  void CartesianChartAxis::updateLayout(const QList<qreal> &layout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18CartesianChartAxis12updateLayoutERK5QListIdE(
    CartesianChartAxis *self,
    const QList<qreal> *layout) {
  static_cast<OwnCartesianChartAxis *>(self)->OwnCartesianChartAxis::updateLayout(
      *layout);
}
