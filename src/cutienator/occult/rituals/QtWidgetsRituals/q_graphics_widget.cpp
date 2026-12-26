//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicswidget.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteBounds', 'cuteSceneChanged', 'CuteQGraphicsWidget', 'setStyle',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/qstyle.h>
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtGui/qpalette.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qmargins.h>
#if QT_CONFIG(shortcut)
#include <QtGui/qkeysequence.h>
#endif
#if QT_CONFIG(action)
#include <QtGui/qaction.h>
#endif
#include <QtGui/qpainterpath.h>
#include <QtCore/qvariant.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QGraphicsWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsWidget : QGraphicsWidget {
  using QGraphicsWidget::initStyleOption;
  using QGraphicsWidget::sizeHint;
  using QGraphicsWidget::updateGeometry;
  using QGraphicsWidget::itemChange;
  using QGraphicsWidget::propertyChange;
  using QGraphicsWidget::sceneEvent;
  using QGraphicsWidget::windowFrameEvent;
  using QGraphicsWidget::windowFrameSectionAt;
  using QGraphicsWidget::event;
  using QGraphicsWidget::changeEvent;
  using QGraphicsWidget::closeEvent;
  using QGraphicsWidget::focusInEvent;
  using QGraphicsWidget::focusNextPrevChild;
  using QGraphicsWidget::focusOutEvent;
  using QGraphicsWidget::hideEvent;
  using QGraphicsWidget::moveEvent;
  using QGraphicsWidget::polishEvent;
  using QGraphicsWidget::resizeEvent;
  using QGraphicsWidget::showEvent;
  using QGraphicsWidget::hoverMoveEvent;
  using QGraphicsWidget::hoverLeaveEvent;
  using QGraphicsWidget::grabMouseEvent;
  using QGraphicsWidget::ungrabMouseEvent;
  using QGraphicsWidget::grabKeyboardEvent;
  using QGraphicsWidget::ungrabKeyboardEvent;
};

//  A QGraphicsWidget that Python can take functions over in. Every QGraphicsWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall0)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall1)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsWidgetCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall3)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall4)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteQGraphicsWidgetCall5)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsWidgetCall6)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall7)(const void *, QStyleOption *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteQGraphicsWidgetCall8)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall9)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsWidgetCall10)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsWidgetCall11)(const void *, const QString *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall12)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall13)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsWidgetCall14)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall15)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall16)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall17)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall18)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall19)(const void *, bool, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall20)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall21)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall22)(const void *, QGraphicsSceneMoveEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall23)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall24)(const void *, QGraphicsSceneResizeEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall25)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall26)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall27)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall28)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall29)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall30)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall31)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsWidgetCall32)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsWidgetCall33)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsWidgetCall34)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsWidgetCall35)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsWidgetCall36)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsWidgetCall37)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall38)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall39)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall40)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall41)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall42)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall43)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsWidgetCall44)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall45)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall46)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall47)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall48)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall49)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall50)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall51)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall52)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall53)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall54)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall55)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall56)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall57)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall58)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall59)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsWidgetCall60)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsWidgetCall61)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsWidgetCall62)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsWidgetCall63)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
//  By hand on 2026-12-24 (the ledger's P281); see cute_scene_index.cpp.
QRectF cuteBounds(const QGraphicsItem *item, const QRectF &now,
                  const QRectF &base);
void cuteSceneChanged(const QGraphicsItem *item);
#endif  // QT_CONFIG(graphicsview)
class CuteQGraphicsWidget : public QGraphicsWidget {
public:
  using QGraphicsWidget::QGraphicsWidget;
  void *taken[64] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget16paintWindowFrameEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsWidget15initStyleOptionEP12QStyleOption")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget14propertyChangeERK7QStringRK8QVariant")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget16windowFrameEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsWidget20windowFrameSectionAtERK7QPointF")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget11changeEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget10closeEventEP11QCloseEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget18focusNextPrevChildEb")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget9hideEventEP10QHideEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget9moveEventEP23QGraphicsSceneMoveEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget11polishEventEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget11resizeEventEP25QGraphicsSceneResizeEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget9showEventEP10QShowEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget14grabMouseEventEP6QEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget16ungrabMouseEventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget17grabKeyboardEventEP6QEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget19ungrabKeyboardEventEP6QEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem7isEmptyEv")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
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
  //  void QGraphicsWidget::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall0 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall0>(taken[0]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::getContentsMargins(qreal *left, qreal *top,
  //      qreal *right, qreal *bottom) const
  void getContentsMargins(
      qreal *left,
      qreal *top,
      qreal *right,
      qreal *bottom) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall1 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall1>(taken[1]);
      cuteCall(this, left, top, right, bottom, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::getContentsMargins(left, top, right, bottom);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsWidget::type() const
  int type() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall2 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsWidget::type();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall3 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall3>(taken[3]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::paintWindowFrame(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paintWindowFrame(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall4 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall4>(taken[4]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::paintWindowFrame(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QRectF QGraphicsWidget::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall5 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall5>(taken[5]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        //  A copy: what Qt asks below may be the program's as well, and its
        //  answer takes the place of this one. By hand on 2026-12-26 (the
        //  ledger's P334).
        const QRectF cuteOne = *cuteGiven;
        return cuteBounds(this, cuteOne, QGraphicsWidget::boundingRect());
      }
    }
    return QGraphicsWidget::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsWidget::shape() const
  QPainterPath shape() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall6 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall6>(taken[6]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsWidget::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::initStyleOption(QStyleOption *option) const
  void initStyleOption(QStyleOption *option) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall7 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall7>(taken[7]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::initStyleOption(option);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QSizeF QGraphicsWidget::sizeHint(Qt::SizeHint which, const QSizeF
  //      &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall8 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall8>(taken[8]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsWidget::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::updateGeometry()
  void updateGeometry() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall9 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsWidget::itemChange(GraphicsItemChange change, const
  //      QVariant &value)
  QVariant itemChange(
      QGraphicsItem::GraphicsItemChange change,
      const QVariant &value) override {
    if (change == ItemSceneHasChanged) cuteSceneChanged(this);
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall10 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall10>(taken[10]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsWidget::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsWidget::propertyChange(const QString &propertyName,
  //      const QVariant &value)
  QVariant propertyChange(
      const QString &propertyName,
      const QVariant &value) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall11 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall11>(taken[11]);
      const QVariant * cuteGiven = cuteCall(this, &propertyName, &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsWidget::propertyChange(propertyName, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsWidget::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall12 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsWidget::sceneEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsWidget::windowFrameEvent(QEvent *e)
  bool windowFrameEvent(QEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall13 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsWidget::windowFrameEvent(e);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  Qt::WindowFrameSection QGraphicsWidget::windowFrameSectionAt(const
  //      QPointF &pos) const
  Qt::WindowFrameSection windowFrameSectionAt(
      const QPointF &pos) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall14 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::WindowFrameSection>(cuteGiven);
    }
    return QGraphicsWidget::windowFrameSectionAt(pos);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall15 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsWidget::event(event);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall16 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::changeEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall17 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::closeEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall18 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall19 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsWidget::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall20 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall21 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::hideEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::moveEvent(QGraphicsSceneMoveEvent *event)
  void moveEvent(QGraphicsSceneMoveEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall22 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::moveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::polishEvent()
  void polishEvent() override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall23 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall23>(taken[23]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::polishEvent();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::resizeEvent(QGraphicsSceneResizeEvent *event)
  void resizeEvent(QGraphicsSceneResizeEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall24 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::resizeEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall25 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::showEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall26 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent
  //      *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall27 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::grabMouseEvent(QEvent *event)
  void grabMouseEvent(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall28 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::grabMouseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::ungrabMouseEvent(QEvent *event)
  void ungrabMouseEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall29 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::ungrabMouseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::grabKeyboardEvent(QEvent *event)
  void grabKeyboardEvent(QEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall30 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::grabKeyboardEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::ungrabKeyboardEvent(QEvent *event)
  void ungrabKeyboardEvent(QEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall31 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::ungrabKeyboardEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall32 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall33 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall34 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall35 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall36 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall36>(taken[36]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall37 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall37>(taken[37]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall38 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall39 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall39>(taken[39]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall40 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall40>(taken[40]);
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
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall41 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall41>(taken[41]);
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
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall42 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall43 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall44 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall44>(taken[44]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEventFilter(QGraphicsItem *watched, QEvent
  //      *event)
  bool sceneEventFilter(QGraphicsItem *watched, QEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall45 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall45>(taken[45]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
  //      *event)
  void contextMenuEvent(QGraphicsSceneContextMenuEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall46 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall46>(taken[46]);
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
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall47 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall47>(taken[47]);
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
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall48 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall49 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall50 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall51 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall52 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall53 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall53>(taken[53]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall54 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall54>(taken[54]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall55 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall55>(taken[55]);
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
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall56 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall56>(taken[56]);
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
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall57 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall57>(taken[57]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall58 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall58>(taken[58]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall59 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall59>(taken[59]);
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
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall60 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall60>(taken[60]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQGraphicsWidgetCall61 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall61>(taken[61]);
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
      CuteQGraphicsWidgetCall62 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall62>(taken[62]);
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
      CuteQGraphicsWidgetCall63 cuteCall = reinterpret_cast<CuteQGraphicsWidgetCall63>(taken[63]);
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
    return cuteClassMeta ? cuteClassMeta : QGraphicsWidget::metaObject();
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
    return QGraphicsWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QGraphicsWidget10metaObjectEv(
    const QGraphicsWidget *self) {
  return self->metaObject();
}

//  void *QGraphicsWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QGraphicsWidget11qt_metacastEPKc(
    QGraphicsWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QGraphicsWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGraphicsWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QGraphicsWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGraphicsWidget::tr(s, c, n));
}

//  QGraphicsWidget::QGraphicsWidget(QGraphicsItem *parent, Qt::WindowFlags
//      wFlags)
extern "C" Q_DECL_EXPORT
QGraphicsWidget *ritual_ZN15QGraphicsWidgetC1EP13QGraphicsItem6QFlagsIN2Qt10WindowTypeEE(
    QGraphicsItem *parent,
    int wFlags) {
  return new CuteQGraphicsWidget(
      parent,
      QFlags<Qt::WindowType>::fromInt(wFlags));
}

//  QGraphicsWidget::~QGraphicsWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidgetD1Ev(QGraphicsWidget *self) {
  delete self;
}

//  QGraphicsLayout *QGraphicsWidget::layout() const
extern "C" Q_DECL_EXPORT
QGraphicsLayout *ritual_ZNK15QGraphicsWidget6layoutEv(
    const QGraphicsWidget *self) {
  return self->layout();
}

//  void QGraphicsWidget::setLayout(QGraphicsLayout *layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget9setLayoutEP15QGraphicsLayout(
    QGraphicsWidget *self,
    QGraphicsLayout *layout) {
  self->setLayout(layout);
}

//  void QGraphicsWidget::adjustSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget10adjustSizeEv(QGraphicsWidget *self) {
  self->adjustSize();
}

//  Qt::LayoutDirection QGraphicsWidget::layoutDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK15QGraphicsWidget15layoutDirectionEv(
    const QGraphicsWidget *self) {
  return self->layoutDirection();
}

//  void QGraphicsWidget::setLayoutDirection(Qt::LayoutDirection direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget18setLayoutDirectionEN2Qt15LayoutDirectionE(
    QGraphicsWidget *self,
    Qt::LayoutDirection direction) {
  self->setLayoutDirection(direction);
}

//  void QGraphicsWidget::unsetLayoutDirection()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget20unsetLayoutDirectionEv(
    QGraphicsWidget *self) {
  self->unsetLayoutDirection();
}

//  QStyle *QGraphicsWidget::style() const
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZNK15QGraphicsWidget5styleEv(const QGraphicsWidget *self) {
  return self->style();
}

//  By hand on 2026-12-24 (the ledger's P280): Qt keeps the bare address of
//  the style, and a layout went on reading it once it was gone. As the style
//  goes, the widget has that of its scene again.

//  void QGraphicsWidget::setStyle(QStyle *style)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget8setStyleEP6QStyle(
    QGraphicsWidget *self,
    QStyle *style) {
  const bool isNew = self->style() != style;
  self->setStyle(style);
  if (style && isNew)
    QObject::connect(style, &QObject::destroyed, self, [self, style] {
      if (self->style() == style)
        self->setStyle(nullptr);
    });
}

//  QFont QGraphicsWidget::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK15QGraphicsWidget4fontEv(const QGraphicsWidget *self) {
  return new QFont(self->font());
}

//  void QGraphicsWidget::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget7setFontERK5QFont(
    QGraphicsWidget *self,
    const QFont *font) {
  self->setFont(*font);
}

//  QPalette QGraphicsWidget::palette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZNK15QGraphicsWidget7paletteEv(
    const QGraphicsWidget *self) {
  return new QPalette(self->palette());
}

//  void QGraphicsWidget::setPalette(const QPalette &palette)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget10setPaletteERK8QPalette(
    QGraphicsWidget *self,
    const QPalette *palette) {
  self->setPalette(*palette);
}

//  bool QGraphicsWidget::autoFillBackground() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGraphicsWidget18autoFillBackgroundEv(
    const QGraphicsWidget *self) {
  return self->autoFillBackground();
}

//  void QGraphicsWidget::setAutoFillBackground(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget21setAutoFillBackgroundEb(
    QGraphicsWidget *self,
    bool enabled) {
  self->setAutoFillBackground(enabled);
}

//  void QGraphicsWidget::resize(const QSizeF &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget6resizeERK6QSizeF(
    QGraphicsWidget *self,
    const QSizeF *size) {
  self->resize(*size);
}

//  void QGraphicsWidget::resize(qreal w, qreal h)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget6resizeEdd(
    QGraphicsWidget *self,
    qreal w,
    qreal h) {
  self->resize(w, h);
}

//  QSizeF QGraphicsWidget::size() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK15QGraphicsWidget4sizeEv(const QGraphicsWidget *self) {
  return new QSizeF(self->size());
}

//  void QGraphicsWidget::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget11setGeometryERK6QRectF(
    QGraphicsWidget *self,
    const QRectF *rect) {
  self->setGeometry(*rect);
}

//  void QGraphicsWidget::setGeometry(qreal x, qreal y, qreal w, qreal h)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget11setGeometryEdddd(
    QGraphicsWidget *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  self->setGeometry(x, y, w, h);
}

//  QRectF QGraphicsWidget::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK15QGraphicsWidget4rectEv(const QGraphicsWidget *self) {
  return new QRectF(self->rect());
}

//  void QGraphicsWidget::setContentsMargins(qreal left, qreal top, qreal
//      right, qreal bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget18setContentsMarginsEdddd(
    QGraphicsWidget *self,
    qreal left,
    qreal top,
    qreal right,
    qreal bottom) {
  self->setContentsMargins(left, top, right, bottom);
}

//  void QGraphicsWidget::setContentsMargins(QMarginsF margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget18setContentsMarginsE9QMarginsF(
    QGraphicsWidget *self,
    const QMarginsF *margins) {
  self->setContentsMargins(*margins);
}

//  void QGraphicsWidget::getContentsMargins(qreal *left, qreal *top, qreal
//      *right, qreal *bottom) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QGraphicsWidget18getContentsMarginsEPdS0_S0_S0_(
    const QGraphicsWidget *self,
    qreal *left,
    qreal *top,
    qreal *right,
    qreal *bottom) {
  self->getContentsMargins(left, top, right, bottom);
}

//  void QGraphicsWidget::setWindowFrameMargins(qreal left, qreal top, qreal
//      right, qreal bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget21setWindowFrameMarginsEdddd(
    QGraphicsWidget *self,
    qreal left,
    qreal top,
    qreal right,
    qreal bottom) {
  self->setWindowFrameMargins(left, top, right, bottom);
}

//  void QGraphicsWidget::setWindowFrameMargins(QMarginsF margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget21setWindowFrameMarginsE9QMarginsF(
    QGraphicsWidget *self,
    const QMarginsF *margins) {
  self->setWindowFrameMargins(*margins);
}

//  void QGraphicsWidget::getWindowFrameMargins(qreal *left, qreal *top,
//      qreal *right, qreal *bottom) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QGraphicsWidget21getWindowFrameMarginsEPdS0_S0_S0_(
    const QGraphicsWidget *self,
    qreal *left,
    qreal *top,
    qreal *right,
    qreal *bottom) {
  self->getWindowFrameMargins(left, top, right, bottom);
}

//  void QGraphicsWidget::unsetWindowFrameMargins()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget23unsetWindowFrameMarginsEv(
    QGraphicsWidget *self) {
  self->unsetWindowFrameMargins();
}

//  QRectF QGraphicsWidget::windowFrameGeometry() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK15QGraphicsWidget19windowFrameGeometryEv(
    const QGraphicsWidget *self) {
  return new QRectF(self->windowFrameGeometry());
}

//  QRectF QGraphicsWidget::windowFrameRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK15QGraphicsWidget15windowFrameRectEv(
    const QGraphicsWidget *self) {
  return new QRectF(self->windowFrameRect());
}

//  Qt::WindowFlags QGraphicsWidget::windowFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QGraphicsWidget11windowFlagsEv(const QGraphicsWidget *self) {
  return static_cast<int>(self->windowFlags().toInt());
}

//  Qt::WindowType QGraphicsWidget::windowType() const
extern "C" Q_DECL_EXPORT
Qt::WindowType ritual_ZNK15QGraphicsWidget10windowTypeEv(
    const QGraphicsWidget *self) {
  return self->windowType();
}

//  void QGraphicsWidget::setWindowFlags(Qt::WindowFlags wFlags)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget14setWindowFlagsE6QFlagsIN2Qt10WindowTypeEE(
    QGraphicsWidget *self,
    int wFlags) {
  self->setWindowFlags(QFlags<Qt::WindowType>::fromInt(wFlags));
}

//  bool QGraphicsWidget::isActiveWindow() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGraphicsWidget14isActiveWindowEv(
    const QGraphicsWidget *self) {
  return self->isActiveWindow();
}

//  void QGraphicsWidget::setWindowTitle(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget14setWindowTitleERK7QString(
    QGraphicsWidget *self,
    const QString *title) {
  self->setWindowTitle(*title);
}

//  QString QGraphicsWidget::windowTitle() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QGraphicsWidget11windowTitleEv(
    const QGraphicsWidget *self) {
  return new QString(self->windowTitle());
}

//  Qt::FocusPolicy QGraphicsWidget::focusPolicy() const
extern "C" Q_DECL_EXPORT
Qt::FocusPolicy ritual_ZNK15QGraphicsWidget11focusPolicyEv(
    const QGraphicsWidget *self) {
  return self->focusPolicy();
}

//  void QGraphicsWidget::setFocusPolicy(Qt::FocusPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget14setFocusPolicyEN2Qt11FocusPolicyE(
    QGraphicsWidget *self,
    Qt::FocusPolicy policy) {
  self->setFocusPolicy(policy);
}

//  void QGraphicsWidget::setTabOrder(QGraphicsWidget *first, QGraphicsWidget
//      *second)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget11setTabOrderEPS_S0_(
    QGraphicsWidget *first,
    QGraphicsWidget *second) {
  QGraphicsWidget::setTabOrder(first, second);
}

//  QGraphicsWidget *QGraphicsWidget::focusWidget() const
extern "C" Q_DECL_EXPORT
QGraphicsWidget *ritual_ZNK15QGraphicsWidget11focusWidgetEv(
    const QGraphicsWidget *self) {
  return self->focusWidget();
}

#if !defined(QT_NO_SHORTCUT)
//  int QGraphicsWidget::grabShortcut(const QKeySequence &sequence,
//      Qt::ShortcutContext context)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QGraphicsWidget12grabShortcutERK12QKeySequenceN2Qt15ShortcutContextE(
    QGraphicsWidget *self,
    const QKeySequence *sequence,
    Qt::ShortcutContext context) {
  return self->grabShortcut(*sequence, context);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  void QGraphicsWidget::releaseShortcut(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget15releaseShortcutEi(
    QGraphicsWidget *self,
    int id) {
  self->releaseShortcut(id);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  void QGraphicsWidget::setShortcutEnabled(int id, bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget18setShortcutEnabledEib(
    QGraphicsWidget *self,
    int id,
    bool enabled) {
  self->setShortcutEnabled(id, enabled);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_SHORTCUT)
//  void QGraphicsWidget::setShortcutAutoRepeat(int id, bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget21setShortcutAutoRepeatEib(
    QGraphicsWidget *self,
    int id,
    bool enabled) {
  self->setShortcutAutoRepeat(id, enabled);
}
#endif  // !defined(QT_NO_SHORTCUT)

#if !defined(QT_NO_ACTION)
//  void QGraphicsWidget::addAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget9addActionEP7QAction(
    QGraphicsWidget *self,
    QAction *action) {
  self->addAction(action);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QGraphicsWidget::addActions(const QList<QAction *> &actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget10addActionsERK5QListIP7QActionE(
    QGraphicsWidget *self,
    const QList<QAction *> *actions) {
  self->addActions(*actions);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QGraphicsWidget::insertActions(QAction *before, const QList<QAction
//      *> &actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget13insertActionsEP7QActionRK5QListIS1_E(
    QGraphicsWidget *self,
    QAction *before,
    const QList<QAction *> *actions) {
  self->insertActions(before, *actions);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QGraphicsWidget::insertAction(QAction *before, QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget12insertActionEP7QActionS1_(
    QGraphicsWidget *self,
    QAction *before,
    QAction *action) {
  self->insertAction(before, action);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  void QGraphicsWidget::removeAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget12removeActionEP7QAction(
    QGraphicsWidget *self,
    QAction *action) {
  self->removeAction(action);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  QList<QAction *> QGraphicsWidget::actions() const
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_ZNK15QGraphicsWidget7actionsEv(
    const QGraphicsWidget *self) {
  return new QList<QAction *>(self->actions());
}
#endif  // !defined(QT_NO_ACTION)

//  void QGraphicsWidget::setAttribute(Qt::WidgetAttribute attribute, bool
//      on)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget12setAttributeEN2Qt15WidgetAttributeEb(
    QGraphicsWidget *self,
    Qt::WidgetAttribute attribute,
    bool on) {
  self->setAttribute(attribute, on);
}

//  bool QGraphicsWidget::testAttribute(Qt::WidgetAttribute attribute) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGraphicsWidget13testAttributeEN2Qt15WidgetAttributeE(
    const QGraphicsWidget *self,
    Qt::WidgetAttribute attribute) {
  return self->testAttribute(attribute);
}

//  int QGraphicsWidget::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QGraphicsWidget4typeEv(const QGraphicsWidget *self) {
  return self->type();
}

//  void QGraphicsWidget::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsWidget *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  void QGraphicsWidget::paintWindowFrame(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget16paintWindowFrameEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsWidget *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paintWindowFrame(painter, option, widget);
}

//  QRectF QGraphicsWidget::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK15QGraphicsWidget12boundingRectEv(
    const QGraphicsWidget *self) {
  return new QRectF(self->boundingRect());
}

//  QPainterPath QGraphicsWidget::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK15QGraphicsWidget5shapeEv(
    const QGraphicsWidget *self) {
  return new QPainterPath(self->shape());
}

//  void QGraphicsWidget::geometryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget15geometryChangedEv(QGraphicsWidget *self) {
  self->geometryChanged();
}

//  void QGraphicsWidget::layoutChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget13layoutChangedEv(QGraphicsWidget *self) {
  self->layoutChanged();
}

//  bool QGraphicsWidget::close()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGraphicsWidget5closeEv(QGraphicsWidget *self) {
  return self->close();
}

//  void QGraphicsWidget::initStyleOption(QStyleOption *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QGraphicsWidget15initStyleOptionEP12QStyleOption(
    const QGraphicsWidget *self,
    QStyleOption *option) {
  self->initStyleOption(option);
}

//  QSizeF QGraphicsWidget::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK15QGraphicsWidget8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QGraphicsWidget *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  void QGraphicsWidget::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget14updateGeometryEv(QGraphicsWidget *self) {
  self->updateGeometry();
}

//  QVariant QGraphicsWidget::itemChange(GraphicsItemChange change, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN15QGraphicsWidget10itemChangeEN13QGraphicsItem18GraphicsItemChangeERK8QVariant(
    QGraphicsWidget *self,
    QGraphicsItem::GraphicsItemChange change,
    const QVariant *value) {
  return new QVariant(self->itemChange(change, *value));
}

//  QVariant QGraphicsWidget::propertyChange(const QString &propertyName,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN15QGraphicsWidget14propertyChangeERK7QStringRK8QVariant(
    QGraphicsWidget *self,
    const QString *propertyName,
    const QVariant *value) {
  return new QVariant(self->propertyChange(*propertyName, *value));
}

//  bool QGraphicsWidget::sceneEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGraphicsWidget10sceneEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  return self->sceneEvent(event);
}

//  bool QGraphicsWidget::windowFrameEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGraphicsWidget16windowFrameEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *e) {
  return self->windowFrameEvent(e);
}

//  Qt::WindowFrameSection QGraphicsWidget::windowFrameSectionAt(const
//      QPointF &pos) const
extern "C" Q_DECL_EXPORT
Qt::WindowFrameSection ritual_ZNK15QGraphicsWidget20windowFrameSectionAtERK7QPointF(
    const QGraphicsWidget *self,
    const QPointF *pos) {
  return self->windowFrameSectionAt(*pos);
}

//  bool QGraphicsWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGraphicsWidget5eventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  return self->event(event);
}

//  void QGraphicsWidget::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget11changeEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  self->changeEvent(event);
}

//  void QGraphicsWidget::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget10closeEventEP11QCloseEvent(
    QGraphicsWidget *self,
    QCloseEvent *event) {
  self->closeEvent(event);
}

//  void QGraphicsWidget::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget12focusInEventEP11QFocusEvent(
    QGraphicsWidget *self,
    QFocusEvent *event) {
  self->focusInEvent(event);
}

//  bool QGraphicsWidget::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGraphicsWidget18focusNextPrevChildEb(
    QGraphicsWidget *self,
    bool next) {
  return self->focusNextPrevChild(next);
}

//  void QGraphicsWidget::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget13focusOutEventEP11QFocusEvent(
    QGraphicsWidget *self,
    QFocusEvent *event) {
  self->focusOutEvent(event);
}

//  void QGraphicsWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget9hideEventEP10QHideEvent(
    QGraphicsWidget *self,
    QHideEvent *event) {
  self->hideEvent(event);
}

//  void QGraphicsWidget::moveEvent(QGraphicsSceneMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget9moveEventEP23QGraphicsSceneMoveEvent(
    QGraphicsWidget *self,
    QGraphicsSceneMoveEvent *event) {
  self->moveEvent(event);
}

//  void QGraphicsWidget::polishEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget11polishEventEv(QGraphicsWidget *self) {
  self->polishEvent();
}

//  void QGraphicsWidget::resizeEvent(QGraphicsSceneResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget11resizeEventEP25QGraphicsSceneResizeEvent(
    QGraphicsWidget *self,
    QGraphicsSceneResizeEvent *event) {
  self->resizeEvent(event);
}

//  void QGraphicsWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget9showEventEP10QShowEvent(
    QGraphicsWidget *self,
    QShowEvent *event) {
  self->showEvent(event);
}

//  void QGraphicsWidget::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsWidget *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverMoveEvent(event);
}

//  void QGraphicsWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsWidget *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverLeaveEvent(event);
}

//  void QGraphicsWidget::grabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget14grabMouseEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  self->grabMouseEvent(event);
}

//  void QGraphicsWidget::ungrabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget16ungrabMouseEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  self->ungrabMouseEvent(event);
}

//  void QGraphicsWidget::grabKeyboardEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget17grabKeyboardEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  self->grabKeyboardEvent(event);
}

//  void QGraphicsWidget::ungrabKeyboardEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsWidget19ungrabKeyboardEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  self->ungrabKeyboardEvent(event);
}




//  QGraphicsWidget as the QGraphicsLayoutItem it is built on
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_cast_QGraphicsWidget_QGraphicsLayoutItem(
    QGraphicsWidget *self) {
  return static_cast<QGraphicsLayoutItem *>(self);
}

//  a Python function taken by a CuteQGraphicsWidget, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsWidget(
    QGraphicsWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsWidget, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsWidget() {
  return &QGraphicsWidget::staticMetaObject;
}

//  void QGraphicsWidget::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget11setGeometryERK6QRectF(
    QGraphicsWidget *self,
    const QRectF *rect) {
  self->QGraphicsWidget::setGeometry(*rect);
}

//  int QGraphicsWidget::type() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK15QGraphicsWidget4typeEv(const QGraphicsWidget *self) {
  return self->QGraphicsWidget::type();
}

//  void QGraphicsWidget::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsWidget *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->QGraphicsWidget::paint(painter, option, widget);
}

//  void QGraphicsWidget::paintWindowFrame(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget16paintWindowFrameEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsWidget *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->QGraphicsWidget::paintWindowFrame(painter, option, widget);
}

//  QRectF QGraphicsWidget::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK15QGraphicsWidget12boundingRectEv(
    const QGraphicsWidget *self) {
  return new QRectF(self->QGraphicsWidget::boundingRect());
}

//  QPainterPath QGraphicsWidget::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK15QGraphicsWidget5shapeEv(
    const QGraphicsWidget *self) {
  return new QPainterPath(self->QGraphicsWidget::shape());
}

//  void QGraphicsWidget::initStyleOption(QStyleOption *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK15QGraphicsWidget15initStyleOptionEP12QStyleOption(
    const QGraphicsWidget *self,
    QStyleOption *option) {
  static_cast<const OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::initStyleOption(
      option);
}

//  QSizeF QGraphicsWidget::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK15QGraphicsWidget8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QGraphicsWidget *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(
      static_cast<const OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::sizeHint(
          which,
          *constraint));
}

//  void QGraphicsWidget::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget14updateGeometryEv(
    QGraphicsWidget *self) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::updateGeometry();
}

//  QVariant QGraphicsWidget::itemChange(GraphicsItemChange change, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN15QGraphicsWidget10itemChangeEN13QGraphicsItem18GraphicsItemChangeERK8QVariant(
    QGraphicsWidget *self,
    QGraphicsItem::GraphicsItemChange change,
    const QVariant *value) {
  return new QVariant(
      static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::itemChange(
          change,
          *value));
}

//  QVariant QGraphicsWidget::propertyChange(const QString &propertyName,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN15QGraphicsWidget14propertyChangeERK7QStringRK8QVariant(
    QGraphicsWidget *self,
    const QString *propertyName,
    const QVariant *value) {
  return new QVariant(
      static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::propertyChange(
          *propertyName,
          *value));
}

//  bool QGraphicsWidget::sceneEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QGraphicsWidget10sceneEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  return static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::sceneEvent(
      event);
}

//  bool QGraphicsWidget::windowFrameEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QGraphicsWidget16windowFrameEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *e) {
  return static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::windowFrameEvent(
      e);
}

//  Qt::WindowFrameSection QGraphicsWidget::windowFrameSectionAt(const
//      QPointF &pos) const
extern "C" Q_DECL_EXPORT
Qt::WindowFrameSection ritual_own_ZNK15QGraphicsWidget20windowFrameSectionAtERK7QPointF(
    const QGraphicsWidget *self,
    const QPointF *pos) {
  return static_cast<const OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::windowFrameSectionAt(
      *pos);
}

//  bool QGraphicsWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QGraphicsWidget5eventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  return static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::event(
      event);
}

//  void QGraphicsWidget::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget11changeEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::changeEvent(
      event);
}

//  void QGraphicsWidget::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget10closeEventEP11QCloseEvent(
    QGraphicsWidget *self,
    QCloseEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::closeEvent(
      event);
}

//  void QGraphicsWidget::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget12focusInEventEP11QFocusEvent(
    QGraphicsWidget *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::focusInEvent(
      event);
}

//  bool QGraphicsWidget::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QGraphicsWidget18focusNextPrevChildEb(
    QGraphicsWidget *self,
    bool next) {
  return static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::focusNextPrevChild(
      next);
}

//  void QGraphicsWidget::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget13focusOutEventEP11QFocusEvent(
    QGraphicsWidget *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::focusOutEvent(
      event);
}

//  void QGraphicsWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget9hideEventEP10QHideEvent(
    QGraphicsWidget *self,
    QHideEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::hideEvent(
      event);
}

//  void QGraphicsWidget::moveEvent(QGraphicsSceneMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget9moveEventEP23QGraphicsSceneMoveEvent(
    QGraphicsWidget *self,
    QGraphicsSceneMoveEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::moveEvent(
      event);
}

//  void QGraphicsWidget::polishEvent()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget11polishEventEv(QGraphicsWidget *self) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::polishEvent();
}

//  void QGraphicsWidget::resizeEvent(QGraphicsSceneResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget11resizeEventEP25QGraphicsSceneResizeEvent(
    QGraphicsWidget *self,
    QGraphicsSceneResizeEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::resizeEvent(
      event);
}

//  void QGraphicsWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget9showEventEP10QShowEvent(
    QGraphicsWidget *self,
    QShowEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::showEvent(
      event);
}

//  void QGraphicsWidget::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsWidget *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::hoverMoveEvent(
      event);
}

//  void QGraphicsWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsWidget *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::hoverLeaveEvent(
      event);
}

//  void QGraphicsWidget::grabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget14grabMouseEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::grabMouseEvent(
      event);
}

//  void QGraphicsWidget::ungrabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget16ungrabMouseEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::ungrabMouseEvent(
      event);
}

//  void QGraphicsWidget::grabKeyboardEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget17grabKeyboardEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::grabKeyboardEvent(
      event);
}

//  void QGraphicsWidget::ungrabKeyboardEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsWidget19ungrabKeyboardEventEP6QEvent(
    QGraphicsWidget *self,
    QEvent *event) {
  static_cast<OwnQGraphicsWidget *>(self)->OwnQGraphicsWidget::ungrabKeyboardEvent(
      event);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QList<QGraphicsWidget *>::QList()
extern "C" Q_DECL_EXPORT
QList<QGraphicsWidget *> *ritual_list_make_QGraphicsWidget_ptr() {
  return new QList<QGraphicsWidget *>();
}

//  void QList<QGraphicsWidget *>::append(const QGraphicsWidget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGraphicsWidget_ptr(
    QList<QGraphicsWidget *> *self,
    QGraphicsWidget *element) {
  self->append(element);
}

//  qsizetype QList<QGraphicsWidget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGraphicsWidget_ptr(
    const QList<QGraphicsWidget *> *self) {
  return self->size();
}

//  const QGraphicsWidget * &QList<QGraphicsWidget *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGraphicsWidget *ritual_list_at_QGraphicsWidget_ptr(
    const QList<QGraphicsWidget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QGraphicsWidget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGraphicsWidget_ptr(QList<QGraphicsWidget *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  void QGraphicsWidget::getContentsMargins(qreal *left, qreal *top, qreal
//      *right, qreal *bottom) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK15QGraphicsWidget18getContentsMarginsEPdS0_S0_S0_(
    const QGraphicsWidget *self,
    qreal *left,
    qreal *top,
    qreal *right,
    qreal *bottom) {
  self->QGraphicsWidget::getContentsMargins(left, top, right, bottom);
}

//  the QMetaType of QList<QGraphicsWidget *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGraphicsWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QGraphicsWidget *>>());
}

//  the QMetaSequence of QList<QGraphicsWidget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGraphicsWidget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGraphicsWidget *>>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
