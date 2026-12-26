//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicsproxywidget.h, Qt 6.12.0. Changes made here are lost,
//  save the look for a widget in 'inputMethodEvent', written by hand on
//  2026-12-23, and 'cuteBounds', 'cuteSceneChanged',
//  'CuteQGraphicsProxyWidget', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicsproxywidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QGraphicsProxyWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsProxyWidget : QGraphicsProxyWidget {
  using QGraphicsProxyWidget::itemChange;
  using QGraphicsProxyWidget::event;
  using QGraphicsProxyWidget::eventFilter;
  using QGraphicsProxyWidget::showEvent;
  using QGraphicsProxyWidget::hideEvent;
  using QGraphicsProxyWidget::contextMenuEvent;
  using QGraphicsProxyWidget::dragEnterEvent;
  using QGraphicsProxyWidget::dragLeaveEvent;
  using QGraphicsProxyWidget::dragMoveEvent;
  using QGraphicsProxyWidget::dropEvent;
  using QGraphicsProxyWidget::hoverEnterEvent;
  using QGraphicsProxyWidget::hoverLeaveEvent;
  using QGraphicsProxyWidget::hoverMoveEvent;
  using QGraphicsProxyWidget::grabMouseEvent;
  using QGraphicsProxyWidget::ungrabMouseEvent;
  using QGraphicsProxyWidget::mouseMoveEvent;
  using QGraphicsProxyWidget::mousePressEvent;
  using QGraphicsProxyWidget::mouseReleaseEvent;
  using QGraphicsProxyWidget::mouseDoubleClickEvent;
  using QGraphicsProxyWidget::wheelEvent;
  using QGraphicsProxyWidget::keyPressEvent;
  using QGraphicsProxyWidget::keyReleaseEvent;
  using QGraphicsProxyWidget::focusInEvent;
  using QGraphicsProxyWidget::focusOutEvent;
  using QGraphicsProxyWidget::focusNextPrevChild;
  using QGraphicsProxyWidget::inputMethodQuery;
  using QGraphicsProxyWidget::inputMethodEvent;
  using QGraphicsProxyWidget::sizeHint;
  using QGraphicsProxyWidget::resizeEvent;
};

//  A QGraphicsProxyWidget that Python can take functions over in. Every QGraphicsProxyWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall0)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall1)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsProxyWidgetCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsProxyWidgetCall3)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall4)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall5)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall6)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall7)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQGraphicsProxyWidgetCall8)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQGraphicsProxyWidgetCall9)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQGraphicsProxyWidgetCall10)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQGraphicsProxyWidgetCall11)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQGraphicsProxyWidgetCall12)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall13)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall14)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall15)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall16)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall17)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall18)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall19)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall20)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall21)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(wheelevent)
typedef void (*CuteQGraphicsProxyWidgetCall22)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall23)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall24)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall25)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall26)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall27)(const void *, bool, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsProxyWidgetCall28)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall29)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteQGraphicsProxyWidgetCall30)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall31)(const void *, QGraphicsSceneResizeEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall32)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall33)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteQGraphicsProxyWidgetCall34)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsProxyWidgetCall35)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall36)(const void *, QStyleOption *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall37)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsProxyWidgetCall38)(const void *, const QString *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall39)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall40)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsProxyWidgetCall41)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall42)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall43)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall44)(const void *, QGraphicsSceneMoveEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall45)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall46)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall47)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsProxyWidgetCall48)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsProxyWidgetCall49)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsProxyWidgetCall50)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsProxyWidgetCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsProxyWidgetCall52)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall53)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall54)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall55)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall56)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall57)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall58)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsProxyWidgetCall59)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall60)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsProxyWidgetCall61)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsProxyWidgetCall62)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsProxyWidgetCall63)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
//  By hand on 2026-12-24 (the ledger's P281); see cute_scene_index.cpp.
QRectF cuteBounds(const QGraphicsItem *item, const QRectF &now,
                  const QRectF &base);
void cuteSceneChanged(const QGraphicsItem *item);
#endif  // QT_CONFIG(graphicsview)
class CuteQGraphicsProxyWidget : public QGraphicsProxyWidget {
public:
  using QGraphicsProxyWidget::QGraphicsProxyWidget;
  void *taken[64] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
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
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget9showEventEP10QShowEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget9hideEventEP10QHideEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget14grabMouseEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget16ungrabMouseEventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget18focusNextPrevChildEb")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget11resizeEventEP25QGraphicsSceneResizeEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget16paintWindowFrameEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsWidget15initStyleOptionEP12QStyleOption")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget14propertyChangeERK7QStringRK8QVariant")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget16windowFrameEventEP6QEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsWidget20windowFrameSectionAtERK7QPointF")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget11changeEventEP6QEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget10closeEventEP11QCloseEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget9moveEventEP23QGraphicsSceneMoveEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget11polishEventEv")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget17grabKeyboardEventEP6QEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsWidget19ungrabKeyboardEventEP6QEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[52] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem7isEmptyEv")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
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
  //  void QGraphicsProxyWidget::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall0 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall0>(taken[0]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall1 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall1>(taken[1]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsProxyWidget::type() const
  int type() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall2 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsProxyWidget::type();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsProxyWidget::itemChange(GraphicsItemChange change,
  //      const QVariant &value)
  QVariant itemChange(
      QGraphicsItem::GraphicsItemChange change,
      const QVariant &value) override {
    if (change == ItemSceneHasChanged) cuteSceneChanged(this);
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall3 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsProxyWidget::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsProxyWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall4 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsProxyWidget::event(event);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsProxyWidget::eventFilter(QObject *object, QEvent
  //      *event)
  bool eventFilter(QObject *object, QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall5 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, object, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsProxyWidget::eventFilter(object, event);
  }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall6 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::showEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall7 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::hideEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
#if !defined(QT_NO_CONTEXTMENU)
  //  void
  //      QGraphicsProxyWidget::contextMenuEvent(QGraphicsSceneContextMenuE
  //      vent *event)
  void contextMenuEvent(QGraphicsSceneContextMenuEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall8 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
  //  void QGraphicsProxyWidget::dragEnterEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragEnterEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall9 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
  //  void QGraphicsProxyWidget::dragLeaveEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragLeaveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall10 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
  //  void QGraphicsProxyWidget::dragMoveEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall11 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(draganddrop)
  //  void QGraphicsProxyWidget::dropEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall12 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::hoverEnterEvent(QGraphicsSceneHoverEvent
  //      *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall13 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent
  //      *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall14 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::hoverMoveEvent(QGraphicsSceneHoverEvent
  //      *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall15 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::grabMouseEvent(QEvent *event)
  void grabMouseEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall16 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::grabMouseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::ungrabMouseEvent(QEvent *event)
  void ungrabMouseEvent(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall17 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::ungrabMouseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::mouseMoveEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall18 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::mousePressEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall19 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::mouseReleaseEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseReleaseEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall20 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void
  //      QGraphicsProxyWidget::mouseDoubleClickEvent(QGraphicsSceneMouseEv
  //      ent *event)
  void mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall21 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(wheelevent)
  //  void QGraphicsProxyWidget::wheelEvent(QGraphicsSceneWheelEvent
  //      *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall22 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall23 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall24 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall25 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall26 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsProxyWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall27 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsProxyWidget::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsProxyWidget::inputMethodQuery(Qt::InputMethodQuery
  //      query) const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall28 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall28>(taken[28]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsProxyWidget::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall29 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    //  Qt reads the widget without a look, as it does in no other event. By
    //  hand on 2026-12-23 (the ledger's P247).
    if (widget()) QGraphicsProxyWidget::inputMethodEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QSizeF QGraphicsProxyWidget::sizeHint(Qt::SizeHint which, const
  //      QSizeF &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall30 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall30>(taken[30]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsProxyWidget::sizeHint(which, constraint);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsProxyWidget::resizeEvent(QGraphicsSceneResizeEvent
  //      *event)
  void resizeEvent(QGraphicsSceneResizeEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall31 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsProxyWidget::resizeEvent(event);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall32 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall32>(taken[32]);
      cuteCall(this, left, top, right, bottom, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::getContentsMargins(left, top, right, bottom);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::paintWindowFrame(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paintWindowFrame(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall33 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall33>(taken[33]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::paintWindowFrame(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QRectF QGraphicsWidget::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall34 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall35 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall35>(taken[35]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsWidget::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::initStyleOption(QStyleOption *option) const
  void initStyleOption(QStyleOption *option) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall36 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall36>(taken[36]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::initStyleOption(option);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::updateGeometry()
  void updateGeometry() override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall37 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall37>(taken[37]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsWidget::propertyChange(const QString &propertyName,
  //      const QVariant &value)
  QVariant propertyChange(
      const QString &propertyName,
      const QVariant &value) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall38 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall38>(taken[38]);
      const QVariant * cuteGiven = cuteCall(this, &propertyName, &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsWidget::propertyChange(propertyName, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsWidget::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall39 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsWidget::sceneEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsWidget::windowFrameEvent(QEvent *e)
  bool windowFrameEvent(QEvent *e) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall40 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall40>(taken[40]);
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
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall41 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall41>(taken[41]);
      int cuteGiven = cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::WindowFrameSection>(cuteGiven);
    }
    return QGraphicsWidget::windowFrameSectionAt(pos);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall42 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::changeEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall43 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::closeEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::moveEvent(QGraphicsSceneMoveEvent *event)
  void moveEvent(QGraphicsSceneMoveEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall44 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::moveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::polishEvent()
  void polishEvent() override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall45 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall45>(taken[45]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::polishEvent();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::grabKeyboardEvent(QEvent *event)
  void grabKeyboardEvent(QEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall46 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::grabKeyboardEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsWidget::ungrabKeyboardEvent(QEvent *event)
  void ungrabKeyboardEvent(QEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall47 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsWidget::ungrabKeyboardEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall48 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall49 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall50 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall51 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall51>(taken[51]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall52 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall52>(taken[52]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall53 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall53>(taken[53]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall54 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall54>(taken[54]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall55 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall55>(taken[55]);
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
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall56 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall56>(taken[56]);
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
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall57 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall57>(taken[57]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall58 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall58>(taken[58]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall59 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall59>(taken[59]);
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
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall60 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall60>(taken[60]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQGraphicsProxyWidgetCall61 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall61>(taken[61]);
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
      CuteQGraphicsProxyWidgetCall62 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall62>(taken[62]);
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
      CuteQGraphicsProxyWidgetCall63 cuteCall = reinterpret_cast<CuteQGraphicsProxyWidgetCall63>(taken[63]);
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
    return cuteClassMeta ? cuteClassMeta : QGraphicsProxyWidget::metaObject();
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
    return QGraphicsProxyWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsProxyWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QGraphicsProxyWidget10metaObjectEv(
    const QGraphicsProxyWidget *self) {
  return self->metaObject();
}

//  void *QGraphicsProxyWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QGraphicsProxyWidget11qt_metacastEPKc(
    QGraphicsProxyWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsProxyWidget::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QGraphicsProxyWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsProxyWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGraphicsProxyWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QGraphicsProxyWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGraphicsProxyWidget::tr(s, c, n));
}

//  QGraphicsProxyWidget::QGraphicsProxyWidget(QGraphicsItem *parent,
//      Qt::WindowFlags wFlags)
extern "C" Q_DECL_EXPORT
QGraphicsProxyWidget *ritual_ZN20QGraphicsProxyWidgetC1EP13QGraphicsItem6QFlagsIN2Qt10WindowTypeEE(
    QGraphicsItem *parent,
    int wFlags) {
  return new CuteQGraphicsProxyWidget(
      parent,
      QFlags<Qt::WindowType>::fromInt(wFlags));
}

//  QGraphicsProxyWidget::~QGraphicsProxyWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidgetD1Ev(QGraphicsProxyWidget *self) {
  delete self;
}

//  void QGraphicsProxyWidget::setWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget9setWidgetEP7QWidget(
    QGraphicsProxyWidget *self,
    QWidget *widget) {
  self->setWidget(widget);
}

//  QWidget *QGraphicsProxyWidget::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK20QGraphicsProxyWidget6widgetEv(
    const QGraphicsProxyWidget *self) {
  return self->widget();
}

//  QRectF QGraphicsProxyWidget::subWidgetRect(const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK20QGraphicsProxyWidget13subWidgetRectEPK7QWidget(
    const QGraphicsProxyWidget *self,
    const QWidget *widget) {
  return new QRectF(self->subWidgetRect(widget));
}

//  void QGraphicsProxyWidget::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget11setGeometryERK6QRectF(
    QGraphicsProxyWidget *self,
    const QRectF *rect) {
  self->setGeometry(*rect);
}

//  void QGraphicsProxyWidget::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsProxyWidget *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  int QGraphicsProxyWidget::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QGraphicsProxyWidget4typeEv(
    const QGraphicsProxyWidget *self) {
  return self->type();
}

//  QGraphicsProxyWidget
//      *QGraphicsProxyWidget::createProxyForChildWidget(QWidget *child)
extern "C" Q_DECL_EXPORT
QGraphicsProxyWidget *ritual_ZN20QGraphicsProxyWidget25createProxyForChildWidgetEP7QWidget(
    QGraphicsProxyWidget *self,
    QWidget *child) {
  return self->createProxyForChildWidget(child);
}

//  QVariant QGraphicsProxyWidget::itemChange(GraphicsItemChange change,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN20QGraphicsProxyWidget10itemChangeEN13QGraphicsItem18GraphicsItemChangeERK8QVariant(
    QGraphicsProxyWidget *self,
    QGraphicsItem::GraphicsItemChange change,
    const QVariant *value) {
  return new QVariant(self->itemChange(change, *value));
}

//  bool QGraphicsProxyWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QGraphicsProxyWidget5eventEP6QEvent(
    QGraphicsProxyWidget *self,
    QEvent *event) {
  return self->event(event);
}

//  bool QGraphicsProxyWidget::eventFilter(QObject *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QGraphicsProxyWidget11eventFilterEP7QObjectP6QEvent(
    QGraphicsProxyWidget *self,
    QObject *object,
    QEvent *event) {
  return self->eventFilter(object, event);
}

//  void QGraphicsProxyWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget9showEventEP10QShowEvent(
    QGraphicsProxyWidget *self,
    QShowEvent *event) {
  self->showEvent(event);
}

//  void QGraphicsProxyWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget9hideEventEP10QHideEvent(
    QGraphicsProxyWidget *self,
    QHideEvent *event) {
  self->hideEvent(event);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void
//      QGraphicsProxyWidget::contextMenuEvent(QGraphicsSceneContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget16contextMenuEventEP30QGraphicsSceneContextMenuEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneContextMenuEvent *event) {
  self->contextMenuEvent(event);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dragEnterEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget14dragEnterEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragEnterEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dragLeaveEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget14dragLeaveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragLeaveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dragMoveEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget13dragMoveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragMoveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dropEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget9dropEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  void QGraphicsProxyWidget::hoverEnterEvent(QGraphicsSceneHoverEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverEnterEvent(event);
}

//  void QGraphicsProxyWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverLeaveEvent(event);
}

//  void QGraphicsProxyWidget::hoverMoveEvent(QGraphicsSceneHoverEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverMoveEvent(event);
}

//  void QGraphicsProxyWidget::grabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget14grabMouseEventEP6QEvent(
    QGraphicsProxyWidget *self,
    QEvent *event) {
  self->grabMouseEvent(event);
}

//  void QGraphicsProxyWidget::ungrabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget16ungrabMouseEventEP6QEvent(
    QGraphicsProxyWidget *self,
    QEvent *event) {
  self->ungrabMouseEvent(event);
}

//  void QGraphicsProxyWidget::mouseMoveEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget14mouseMoveEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseMoveEvent(event);
}

//  void QGraphicsProxyWidget::mousePressEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget15mousePressEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void QGraphicsProxyWidget::mouseReleaseEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void QGraphicsProxyWidget::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

#if QT_CONFIG(wheelevent)
//  void QGraphicsProxyWidget::wheelEvent(QGraphicsSceneWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget10wheelEventEP24QGraphicsSceneWheelEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneWheelEvent *event) {
  self->wheelEvent(event);
}
#endif  // QT_CONFIG(wheelevent)

//  void QGraphicsProxyWidget::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget13keyPressEventEP9QKeyEvent(
    QGraphicsProxyWidget *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

//  void QGraphicsProxyWidget::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget15keyReleaseEventEP9QKeyEvent(
    QGraphicsProxyWidget *self,
    QKeyEvent *event) {
  self->keyReleaseEvent(event);
}

//  void QGraphicsProxyWidget::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget12focusInEventEP11QFocusEvent(
    QGraphicsProxyWidget *self,
    QFocusEvent *event) {
  self->focusInEvent(event);
}

//  void QGraphicsProxyWidget::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget13focusOutEventEP11QFocusEvent(
    QGraphicsProxyWidget *self,
    QFocusEvent *event) {
  self->focusOutEvent(event);
}

//  bool QGraphicsProxyWidget::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QGraphicsProxyWidget18focusNextPrevChildEb(
    QGraphicsProxyWidget *self,
    bool next) {
  return self->focusNextPrevChild(next);
}

//  QVariant QGraphicsProxyWidget::inputMethodQuery(Qt::InputMethodQuery
//      query) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QGraphicsProxyWidget16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QGraphicsProxyWidget *self,
    Qt::InputMethodQuery query) {
  return new QVariant(self->inputMethodQuery(query));
}

//  void QGraphicsProxyWidget::inputMethodEvent(QInputMethodEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget16inputMethodEventEP17QInputMethodEvent(
    QGraphicsProxyWidget *self,
    QInputMethodEvent *event) {
  if (self->widget()) self->inputMethodEvent(event);
}

//  QSizeF QGraphicsProxyWidget::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK20QGraphicsProxyWidget8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QGraphicsProxyWidget *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(self->sizeHint(which, *constraint));
}

//  void QGraphicsProxyWidget::resizeEvent(QGraphicsSceneResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsProxyWidget11resizeEventEP25QGraphicsSceneResizeEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneResizeEvent *event) {
  self->resizeEvent(event);
}

//  QGraphicsProxyWidget *QGraphicsProxyWidget::newProxyWidget(const QWidget
//      *a0)
extern "C" Q_DECL_EXPORT
QGraphicsProxyWidget *ritual_ZN20QGraphicsProxyWidget14newProxyWidgetEPK7QWidget(
    QGraphicsProxyWidget *self,
    const QWidget *a0) {
  return self->newProxyWidget(a0);
}

//  a Python function taken by a CuteQGraphicsProxyWidget, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsProxyWidget(
    QGraphicsProxyWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsProxyWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsProxyWidget, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsProxyWidget() {
  return &QGraphicsProxyWidget::staticMetaObject;
}

//  void QGraphicsProxyWidget::setGeometry(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget11setGeometryERK6QRectF(
    QGraphicsProxyWidget *self,
    const QRectF *rect) {
  self->QGraphicsProxyWidget::setGeometry(*rect);
}

//  void QGraphicsProxyWidget::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsProxyWidget *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->QGraphicsProxyWidget::paint(painter, option, widget);
}

//  int QGraphicsProxyWidget::type() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QGraphicsProxyWidget4typeEv(
    const QGraphicsProxyWidget *self) {
  return self->QGraphicsProxyWidget::type();
}

//  QVariant QGraphicsProxyWidget::itemChange(GraphicsItemChange change,
//      const QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN20QGraphicsProxyWidget10itemChangeEN13QGraphicsItem18GraphicsItemChangeERK8QVariant(
    QGraphicsProxyWidget *self,
    QGraphicsItem::GraphicsItemChange change,
    const QVariant *value) {
  return new QVariant(
      static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::itemChange(
          change,
          *value));
}

//  bool QGraphicsProxyWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QGraphicsProxyWidget5eventEP6QEvent(
    QGraphicsProxyWidget *self,
    QEvent *event) {
  return static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::event(
      event);
}

//  bool QGraphicsProxyWidget::eventFilter(QObject *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QGraphicsProxyWidget11eventFilterEP7QObjectP6QEvent(
    QGraphicsProxyWidget *self,
    QObject *object,
    QEvent *event) {
  return static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::eventFilter(
      object,
      event);
}

//  void QGraphicsProxyWidget::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget9showEventEP10QShowEvent(
    QGraphicsProxyWidget *self,
    QShowEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::showEvent(
      event);
}

//  void QGraphicsProxyWidget::hideEvent(QHideEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget9hideEventEP10QHideEvent(
    QGraphicsProxyWidget *self,
    QHideEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::hideEvent(
      event);
}

#if !defined(QT_NO_CONTEXTMENU)
//  void
//      QGraphicsProxyWidget::contextMenuEvent(QGraphicsSceneContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget16contextMenuEventEP30QGraphicsSceneContextMenuEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneContextMenuEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::contextMenuEvent(
      event);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dragEnterEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget14dragEnterEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::dragEnterEvent(
      event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dragLeaveEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget14dragLeaveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::dragLeaveEvent(
      event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dragMoveEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget13dragMoveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::dragMoveEvent(
      event);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QGraphicsProxyWidget::dropEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget9dropEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::dropEvent(
      event);
}
#endif  // QT_CONFIG(draganddrop)

//  void QGraphicsProxyWidget::hoverEnterEvent(QGraphicsSceneHoverEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::hoverEnterEvent(
      event);
}

//  void QGraphicsProxyWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::hoverLeaveEvent(
      event);
}

//  void QGraphicsProxyWidget::hoverMoveEvent(QGraphicsSceneHoverEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::hoverMoveEvent(
      event);
}

//  void QGraphicsProxyWidget::grabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget14grabMouseEventEP6QEvent(
    QGraphicsProxyWidget *self,
    QEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::grabMouseEvent(
      event);
}

//  void QGraphicsProxyWidget::ungrabMouseEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget16ungrabMouseEventEP6QEvent(
    QGraphicsProxyWidget *self,
    QEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::ungrabMouseEvent(
      event);
}

//  void QGraphicsProxyWidget::mouseMoveEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget14mouseMoveEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::mouseMoveEvent(
      event);
}

//  void QGraphicsProxyWidget::mousePressEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget15mousePressEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::mousePressEvent(
      event);
}

//  void QGraphicsProxyWidget::mouseReleaseEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::mouseReleaseEvent(
      event);
}

//  void QGraphicsProxyWidget::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::mouseDoubleClickEvent(
      event);
}

#if QT_CONFIG(wheelevent)
//  void QGraphicsProxyWidget::wheelEvent(QGraphicsSceneWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget10wheelEventEP24QGraphicsSceneWheelEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneWheelEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::wheelEvent(
      event);
}
#endif  // QT_CONFIG(wheelevent)

//  void QGraphicsProxyWidget::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget13keyPressEventEP9QKeyEvent(
    QGraphicsProxyWidget *self,
    QKeyEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::keyPressEvent(
      event);
}

//  void QGraphicsProxyWidget::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget15keyReleaseEventEP9QKeyEvent(
    QGraphicsProxyWidget *self,
    QKeyEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::keyReleaseEvent(
      event);
}

//  void QGraphicsProxyWidget::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget12focusInEventEP11QFocusEvent(
    QGraphicsProxyWidget *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::focusInEvent(
      event);
}

//  void QGraphicsProxyWidget::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget13focusOutEventEP11QFocusEvent(
    QGraphicsProxyWidget *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::focusOutEvent(
      event);
}

//  bool QGraphicsProxyWidget::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QGraphicsProxyWidget18focusNextPrevChildEb(
    QGraphicsProxyWidget *self,
    bool next) {
  return static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::focusNextPrevChild(
      next);
}

//  QVariant QGraphicsProxyWidget::inputMethodQuery(Qt::InputMethodQuery
//      query) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK20QGraphicsProxyWidget16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QGraphicsProxyWidget *self,
    Qt::InputMethodQuery query) {
  return new QVariant(
      static_cast<const OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::inputMethodQuery(
          query));
}

//  void QGraphicsProxyWidget::inputMethodEvent(QInputMethodEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget16inputMethodEventEP17QInputMethodEvent(
    QGraphicsProxyWidget *self,
    QInputMethodEvent *event) {
  if (!self->widget()) return;
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::inputMethodEvent(
      event);
}

//  QSizeF QGraphicsProxyWidget::sizeHint(Qt::SizeHint which, const QSizeF
//      &constraint) const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK20QGraphicsProxyWidget8sizeHintEN2Qt8SizeHintERK6QSizeF(
    const QGraphicsProxyWidget *self,
    Qt::SizeHint which,
    const QSizeF *constraint) {
  return new QSizeF(
      static_cast<const OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::sizeHint(
          which,
          *constraint));
}

//  void QGraphicsProxyWidget::resizeEvent(QGraphicsSceneResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsProxyWidget11resizeEventEP25QGraphicsSceneResizeEvent(
    QGraphicsProxyWidget *self,
    QGraphicsSceneResizeEvent *event) {
  static_cast<OwnQGraphicsProxyWidget *>(self)->OwnQGraphicsProxyWidget::resizeEvent(
      event);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
