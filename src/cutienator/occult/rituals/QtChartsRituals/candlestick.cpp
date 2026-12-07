//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/candlestick_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCharts/qchartglobal.h>
#include <QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/candlestick_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/candlestickdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  A Candlestick that Python can take functions over in. Every Candlestick
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall0)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall1)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall2)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall3)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall4)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteCandlestickCall5)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall6)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall7)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteCandlestickCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall14)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteCandlestickCall15)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall16)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall17)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall18)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall19)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteCandlestickCall20)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteCandlestickCall21)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall22)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall23)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall24)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall25)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall26)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall27)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall28)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall29)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall30)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall31)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall32)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall33)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall34)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall35)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall36)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteCandlestickCall37)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteCandlestickCall38)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteCandlestickCall39)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteCandlestickCall40)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteCandlestickCall41)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteCandlestick : public Candlestick {
public:
  using Candlestick::Candlestick;
  void *taken[42] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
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
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void Candlestick::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteCandlestickCall0 call = reinterpret_cast<CuteCandlestickCall0>(taken[0]);
      call(this, event, &handled);
      if (handled) return;
    }
    Candlestick::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void Candlestick::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteCandlestickCall1 call = reinterpret_cast<CuteCandlestickCall1>(taken[1]);
      call(this, event, &handled);
      if (handled) return;
    }
    Candlestick::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void Candlestick::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteCandlestickCall2 call = reinterpret_cast<CuteCandlestickCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    Candlestick::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void Candlestick::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
  void mouseReleaseEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteCandlestickCall3 call = reinterpret_cast<CuteCandlestickCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    Candlestick::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void Candlestick::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteCandlestickCall4 call = reinterpret_cast<CuteCandlestickCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    Candlestick::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QRectF Candlestick::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[5]) {
      int handled = 0;
      CuteCandlestickCall5 call = reinterpret_cast<CuteCandlestickCall5>(taken[5]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return Candlestick::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void Candlestick::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[6]) {
      int handled = 0;
      CuteCandlestickCall6 call = reinterpret_cast<CuteCandlestickCall6>(taken[6]);
      call(this, painter, option, widget, &handled);
      if (handled) return;
    }
    Candlestick::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[7]) {
      int handled = 0;
      CuteCandlestickCall7 call = reinterpret_cast<CuteCandlestickCall7>(taken[7]);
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
    if (taken[8]) {
      int handled = 0;
      CuteCandlestickCall8 call = reinterpret_cast<CuteCandlestickCall8>(taken[8]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteCandlestickCall9 call = reinterpret_cast<CuteCandlestickCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteCandlestickCall10 call = reinterpret_cast<CuteCandlestickCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteCandlestickCall11 call = reinterpret_cast<CuteCandlestickCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteCandlestickCall12 call = reinterpret_cast<CuteCandlestickCall12>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      CuteCandlestickCall13 call = reinterpret_cast<CuteCandlestickCall13>(taken[13]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[14]) {
      int handled = 0;
      CuteCandlestickCall14 call = reinterpret_cast<CuteCandlestickCall14>(taken[14]);
      call(this, phase, &handled);
      if (handled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::shape() const
  QPainterPath shape() const override {
    if (taken[15]) {
      int handled = 0;
      CuteCandlestickCall15 call = reinterpret_cast<CuteCandlestickCall15>(taken[15]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[16]) {
      int handled = 0;
      CuteCandlestickCall16 call = reinterpret_cast<CuteCandlestickCall16>(taken[16]);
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
    if (taken[17]) {
      int handled = 0;
      CuteCandlestickCall17 call = reinterpret_cast<CuteCandlestickCall17>(taken[17]);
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
    if (taken[18]) {
      int handled = 0;
      CuteCandlestickCall18 call = reinterpret_cast<CuteCandlestickCall18>(taken[18]);
      bool given = call(this, &path, static_cast<int>(mode), &handled);
      if (handled) return given;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[19]) {
      int handled = 0;
      CuteCandlestickCall19 call = reinterpret_cast<CuteCandlestickCall19>(taken[19]);
      bool given = call(this, item, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[20]) {
      int handled = 0;
      CuteCandlestickCall20 call = reinterpret_cast<CuteCandlestickCall20>(taken[20]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[21]) {
      int handled = 0;
      CuteCandlestickCall21 call = reinterpret_cast<CuteCandlestickCall21>(taken[21]);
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
    if (taken[22]) {
      int handled = 0;
      CuteCandlestickCall22 call = reinterpret_cast<CuteCandlestickCall22>(taken[22]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteCandlestickCall23 call = reinterpret_cast<CuteCandlestickCall23>(taken[23]);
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
    if (taken[24]) {
      int handled = 0;
      CuteCandlestickCall24 call = reinterpret_cast<CuteCandlestickCall24>(taken[24]);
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
    if (taken[25]) {
      int handled = 0;
      CuteCandlestickCall25 call = reinterpret_cast<CuteCandlestickCall25>(taken[25]);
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
    if (taken[26]) {
      int handled = 0;
      CuteCandlestickCall26 call = reinterpret_cast<CuteCandlestickCall26>(taken[26]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[27]) {
      int handled = 0;
      CuteCandlestickCall27 call = reinterpret_cast<CuteCandlestickCall27>(taken[27]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[28]) {
      int handled = 0;
      CuteCandlestickCall28 call = reinterpret_cast<CuteCandlestickCall28>(taken[28]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[29]) {
      int handled = 0;
      CuteCandlestickCall29 call = reinterpret_cast<CuteCandlestickCall29>(taken[29]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[30]) {
      int handled = 0;
      CuteCandlestickCall30 call = reinterpret_cast<CuteCandlestickCall30>(taken[30]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[31]) {
      int handled = 0;
      CuteCandlestickCall31 call = reinterpret_cast<CuteCandlestickCall31>(taken[31]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[32]) {
      int handled = 0;
      CuteCandlestickCall32 call = reinterpret_cast<CuteCandlestickCall32>(taken[32]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[33]) {
      int handled = 0;
      CuteCandlestickCall33 call = reinterpret_cast<CuteCandlestickCall33>(taken[33]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[34]) {
      int handled = 0;
      CuteCandlestickCall34 call = reinterpret_cast<CuteCandlestickCall34>(taken[34]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[35]) {
      int handled = 0;
      CuteCandlestickCall35 call = reinterpret_cast<CuteCandlestickCall35>(taken[35]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[36]) {
      int handled = 0;
      CuteCandlestickCall36 call = reinterpret_cast<CuteCandlestickCall36>(taken[36]);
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
    if (taken[37]) {
      int handled = 0;
      CuteCandlestickCall37 call = reinterpret_cast<CuteCandlestickCall37>(taken[37]);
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
    if (taken[38]) {
      int handled = 0;
      CuteCandlestickCall38 call = reinterpret_cast<CuteCandlestickCall38>(taken[38]);
      const QVariant * given = call(this, static_cast<int>(change), &value, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[39]) {
      int handled = 0;
      CuteCandlestickCall39 call = reinterpret_cast<CuteCandlestickCall39>(taken[39]);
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
    if (taken[40]) {
      int handled = 0;
      CuteCandlestickCall40 call = reinterpret_cast<CuteCandlestickCall40>(taken[40]);
      call(this, static_cast<int>(extension), &variant, &handled);
      if (handled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[41]) {
      int handled = 0;
      CuteCandlestickCall41 call = reinterpret_cast<CuteCandlestickCall41>(taken[41]);
      const QVariant * given = call(this, &variant, &handled);
      if (handled && given) return *given;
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
    return cuteClassMeta ? cuteClassMeta : Candlestick::metaObject();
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
    return Candlestick::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Candlestick::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11Candlestick10metaObjectEv(
    const Candlestick *self) {
  return self->metaObject();
}

//  void *Candlestick::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11Candlestick11qt_metacastEPKc(
    Candlestick *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Candlestick::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11Candlestick11qt_metacallEN11QMetaObject4CallEiPPv(
    Candlestick *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Candlestick::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11Candlestick2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Candlestick::tr(s, c, n));
}

//  Candlestick::Candlestick(QCandlestickSet *set, AbstractDomain *domain,
//      QGraphicsObject *parent)
extern "C" Q_DECL_EXPORT
Candlestick *ritual_ZN11CandlestickC1EP15QCandlestickSetP14AbstractDomainP15QGraphicsObject(
    QCandlestickSet *set,
    AbstractDomain *domain,
    QGraphicsObject *parent) {
  return new CuteCandlestick(set, domain, parent);
}

//  Candlestick::~Candlestick()
extern "C" Q_DECL_EXPORT
void ritual_ZN11CandlestickD1Ev(Candlestick *self) {
  delete self;
}

//  void Candlestick::setTimePeriod(qreal timePeriod)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick13setTimePeriodEd(
    Candlestick *self,
    qreal timePeriod) {
  self->setTimePeriod(timePeriod);
}

//  void Candlestick::setMaximumColumnWidth(qreal maximumColumnWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick21setMaximumColumnWidthEd(
    Candlestick *self,
    qreal maximumColumnWidth) {
  self->setMaximumColumnWidth(maximumColumnWidth);
}

//  void Candlestick::setMinimumColumnWidth(qreal minimumColumnWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick21setMinimumColumnWidthEd(
    Candlestick *self,
    qreal minimumColumnWidth) {
  self->setMinimumColumnWidth(minimumColumnWidth);
}

//  void Candlestick::setBodyWidth(qreal bodyWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick12setBodyWidthEd(
    Candlestick *self,
    qreal bodyWidth) {
  self->setBodyWidth(bodyWidth);
}

//  void Candlestick::setBodyOutlineVisible(bool bodyOutlineVisible)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick21setBodyOutlineVisibleEb(
    Candlestick *self,
    bool bodyOutlineVisible) {
  self->setBodyOutlineVisible(bodyOutlineVisible);
}

//  void Candlestick::setCapsWidth(qreal capsWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick12setCapsWidthEd(
    Candlestick *self,
    qreal capsWidth) {
  self->setCapsWidth(capsWidth);
}

//  void Candlestick::setCapsVisible(bool capsVisible)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick14setCapsVisibleEb(
    Candlestick *self,
    bool capsVisible) {
  self->setCapsVisible(capsVisible);
}

//  void Candlestick::setIncreasingColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick18setIncreasingColorERK6QColor(
    Candlestick *self,
    const QColor *color) {
  self->setIncreasingColor(*color);
}

//  void Candlestick::setDecreasingColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick18setDecreasingColorERK6QColor(
    Candlestick *self,
    const QColor *color) {
  self->setDecreasingColor(*color);
}

//  void Candlestick::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick8setBrushERK6QBrush(
    Candlestick *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  void Candlestick::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick6setPenERK4QPen(
    Candlestick *self,
    const QPen *pen) {
  self->setPen(*pen);
}

//  void Candlestick::setLayout(const CandlestickData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick9setLayoutERK15CandlestickData(
    Candlestick *self,
    const CandlestickData *data) {
  self->setLayout(*data);
}

//  void Candlestick::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick15mousePressEventEP24QGraphicsSceneMouseEvent(
    Candlestick *self,
    QGraphicsSceneMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void Candlestick::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    Candlestick *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverEnterEvent(event);
}

//  void Candlestick::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    Candlestick *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverLeaveEvent(event);
}

//  void Candlestick::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    Candlestick *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void Candlestick::mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    Candlestick *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  QRectF Candlestick::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11Candlestick12boundingRectEv(const Candlestick *self) {
  return new QRectF(self->boundingRect());
}

//  void Candlestick::paint(QPainter *painter, const QStyleOptionGraphicsItem
//      *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    Candlestick *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  void Candlestick::clicked(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick7clickedEP15QCandlestickSet(
    Candlestick *self,
    QCandlestickSet *set) {
  self->clicked(set);
}

//  void Candlestick::hovered(bool status, QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick7hoveredEbP15QCandlestickSet(
    Candlestick *self,
    bool status,
    QCandlestickSet *set) {
  self->hovered(status, set);
}

//  void Candlestick::pressed(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick7pressedEP15QCandlestickSet(
    Candlestick *self,
    QCandlestickSet *set) {
  self->pressed(set);
}

//  void Candlestick::released(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick8releasedEP15QCandlestickSet(
    Candlestick *self,
    QCandlestickSet *set) {
  self->released(set);
}

//  void Candlestick::doubleClicked(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick13doubleClickedEP15QCandlestickSet(
    Candlestick *self,
    QCandlestickSet *set) {
  self->doubleClicked(set);
}

//  void Candlestick::updateGeometry(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_ZN11Candlestick14updateGeometryEP14AbstractDomain(
    Candlestick *self,
    AbstractDomain *domain) {
  self->updateGeometry(domain);
}

//  a Python function taken by a CuteCandlestick, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Candlestick(
    Candlestick *self,
    const char *key,
    void *call) {
  return static_cast<CuteCandlestick *>(self)->take(key, call);
}

//  the method list moc wrote for Candlestick, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Candlestick() {
  return &Candlestick::staticMetaObject;
}

//  void Candlestick::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11Candlestick15mousePressEventEP24QGraphicsSceneMouseEvent(
    Candlestick *self,
    QGraphicsSceneMouseEvent *event) {
  self->Candlestick::mousePressEvent(event);
}

//  void Candlestick::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11Candlestick15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    Candlestick *self,
    QGraphicsSceneHoverEvent *event) {
  self->Candlestick::hoverEnterEvent(event);
}

//  void Candlestick::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11Candlestick15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    Candlestick *self,
    QGraphicsSceneHoverEvent *event) {
  self->Candlestick::hoverLeaveEvent(event);
}

//  void Candlestick::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11Candlestick17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    Candlestick *self,
    QGraphicsSceneMouseEvent *event) {
  self->Candlestick::mouseReleaseEvent(event);
}

//  void Candlestick::mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11Candlestick21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    Candlestick *self,
    QGraphicsSceneMouseEvent *event) {
  self->Candlestick::mouseDoubleClickEvent(event);
}

//  QRectF Candlestick::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK11Candlestick12boundingRectEv(
    const Candlestick *self) {
  return new QRectF(self->Candlestick::boundingRect());
}

//  void Candlestick::paint(QPainter *painter, const QStyleOptionGraphicsItem
//      *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11Candlestick5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    Candlestick *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->Candlestick::paint(painter, option, widget);
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  reads the data member QCandlestickSet * Candlestick::m_set
extern "C" Q_DECL_EXPORT
QCandlestickSet *ritual_get_11Candlestick5m_set(Candlestick *self) {
  return self->m_set;
}

//  writes the data member QCandlestickSet * Candlestick::m_set
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick5m_set(
    Candlestick *self,
    QCandlestickSet *value) {
  self->m_set = value;
}

//  reads the data member AbstractDomain * Candlestick::m_domain
extern "C" Q_DECL_EXPORT
AbstractDomain *ritual_get_11Candlestick8m_domain(Candlestick *self) {
  return self->m_domain;
}

//  writes the data member AbstractDomain * Candlestick::m_domain
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick8m_domain(
    Candlestick *self,
    AbstractDomain *value) {
  self->m_domain = value;
}

//  reads the data member qreal Candlestick::m_timePeriod
extern "C" Q_DECL_EXPORT
qreal ritual_get_11Candlestick12m_timePeriod(Candlestick *self) {
  return self->m_timePeriod;
}

//  writes the data member qreal Candlestick::m_timePeriod
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick12m_timePeriod(Candlestick *self, qreal value) {
  self->m_timePeriod = value;
}

//  reads the data member qreal Candlestick::m_maximumColumnWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_11Candlestick20m_maximumColumnWidth(Candlestick *self) {
  return self->m_maximumColumnWidth;
}

//  writes the data member qreal Candlestick::m_maximumColumnWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick20m_maximumColumnWidth(
    Candlestick *self,
    qreal value) {
  self->m_maximumColumnWidth = value;
}

//  reads the data member qreal Candlestick::m_minimumColumnWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_11Candlestick20m_minimumColumnWidth(Candlestick *self) {
  return self->m_minimumColumnWidth;
}

//  writes the data member qreal Candlestick::m_minimumColumnWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick20m_minimumColumnWidth(
    Candlestick *self,
    qreal value) {
  self->m_minimumColumnWidth = value;
}

//  reads the data member qreal Candlestick::m_bodyWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_11Candlestick11m_bodyWidth(Candlestick *self) {
  return self->m_bodyWidth;
}

//  writes the data member qreal Candlestick::m_bodyWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick11m_bodyWidth(Candlestick *self, qreal value) {
  self->m_bodyWidth = value;
}

//  reads the data member bool Candlestick::m_bodyOutlineVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_11Candlestick20m_bodyOutlineVisible(Candlestick *self) {
  return self->m_bodyOutlineVisible;
}

//  writes the data member bool Candlestick::m_bodyOutlineVisible
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick20m_bodyOutlineVisible(
    Candlestick *self,
    bool value) {
  self->m_bodyOutlineVisible = value;
}

//  reads the data member qreal Candlestick::m_capsWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_11Candlestick11m_capsWidth(Candlestick *self) {
  return self->m_capsWidth;
}

//  writes the data member qreal Candlestick::m_capsWidth
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick11m_capsWidth(Candlestick *self, qreal value) {
  self->m_capsWidth = value;
}

//  reads the data member bool Candlestick::m_capsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_11Candlestick13m_capsVisible(Candlestick *self) {
  return self->m_capsVisible;
}

//  writes the data member bool Candlestick::m_capsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick13m_capsVisible(Candlestick *self, bool value) {
  self->m_capsVisible = value;
}

//  reads the data member QColor Candlestick::m_increasingColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_11Candlestick17m_increasingColor(Candlestick *self) {
  return &self->m_increasingColor;
}

//  writes the data member QColor Candlestick::m_increasingColor
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick17m_increasingColor(
    Candlestick *self,
    const QColor *value) {
  self->m_increasingColor = *value;
}

//  reads the data member QColor Candlestick::m_decreasingColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_11Candlestick17m_decreasingColor(Candlestick *self) {
  return &self->m_decreasingColor;
}

//  writes the data member QColor Candlestick::m_decreasingColor
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick17m_decreasingColor(
    Candlestick *self,
    const QColor *value) {
  self->m_decreasingColor = *value;
}

//  reads the data member QBrush Candlestick::m_brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_11Candlestick7m_brush(Candlestick *self) {
  return &self->m_brush;
}

//  writes the data member QBrush Candlestick::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick7m_brush(
    Candlestick *self,
    const QBrush *value) {
  self->m_brush = *value;
}

//  reads the data member QPen Candlestick::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_11Candlestick5m_pen(Candlestick *self) {
  return &self->m_pen;
}

//  writes the data member QPen Candlestick::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick5m_pen(Candlestick *self, const QPen *value) {
  self->m_pen = *value;
}

//  reads the data member CandlestickData Candlestick::m_data
extern "C" Q_DECL_EXPORT
CandlestickData *ritual_get_11Candlestick6m_data(Candlestick *self) {
  return &self->m_data;
}

//  writes the data member CandlestickData Candlestick::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick6m_data(
    Candlestick *self,
    const CandlestickData *value) {
  self->m_data = *value;
}

//  reads the data member bool Candlestick::m_hovering
extern "C" Q_DECL_EXPORT
bool ritual_get_11Candlestick10m_hovering(Candlestick *self) {
  return self->m_hovering;
}

//  writes the data member bool Candlestick::m_hovering
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick10m_hovering(Candlestick *self, bool value) {
  self->m_hovering = value;
}

//  reads the data member bool Candlestick::m_mousePressed
extern "C" Q_DECL_EXPORT
bool ritual_get_11Candlestick14m_mousePressed(Candlestick *self) {
  return self->m_mousePressed;
}

//  writes the data member bool Candlestick::m_mousePressed
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick14m_mousePressed(
    Candlestick *self,
    bool value) {
  self->m_mousePressed = value;
}

//  reads the data member QRectF Candlestick::m_boundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_11Candlestick14m_boundingRect(Candlestick *self) {
  return &self->m_boundingRect;
}

//  writes the data member QRectF Candlestick::m_boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick14m_boundingRect(
    Candlestick *self,
    const QRectF *value) {
  self->m_boundingRect = *value;
}

//  reads the data member QRectF Candlestick::m_bodyRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_11Candlestick10m_bodyRect(Candlestick *self) {
  return &self->m_bodyRect;
}

//  writes the data member QRectF Candlestick::m_bodyRect
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick10m_bodyRect(
    Candlestick *self,
    const QRectF *value) {
  self->m_bodyRect = *value;
}

//  reads the data member QPainterPath Candlestick::m_wicksPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_11Candlestick11m_wicksPath(Candlestick *self) {
  return &self->m_wicksPath;
}

//  writes the data member QPainterPath Candlestick::m_wicksPath
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick11m_wicksPath(
    Candlestick *self,
    const QPainterPath *value) {
  self->m_wicksPath = *value;
}

//  reads the data member QPainterPath Candlestick::m_capsPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_11Candlestick10m_capsPath(Candlestick *self) {
  return &self->m_capsPath;
}

//  writes the data member QPainterPath Candlestick::m_capsPath
extern "C" Q_DECL_EXPORT
void ritual_set_11Candlestick10m_capsPath(
    Candlestick *self,
    const QPainterPath *value) {
  self->m_capsPath = *value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(charts_candlestick_chart)

//  QHash<QCandlestickSet *, Candlestick *>: QHash<QCandlestickSet *,
//      Candlestick *>()
extern "C" Q_DECL_EXPORT
QHash<QCandlestickSet *, Candlestick *> *ritual_map_make_QHash_QCandlestickSet_ptr_Candlestick_ptr() {
  return new QHash<QCandlestickSet *, Candlestick *>();
}

//  QHash<QCandlestickSet *, Candlestick *>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QCandlestickSet_ptr_Candlestick_ptr(
    QHash<QCandlestickSet *, Candlestick *> *self,
    QCandlestickSet *key,
    Candlestick *value) {
  self->insert(key, value);
}

//  QHash<QCandlestickSet *, Candlestick *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QCandlestickSet_ptr_Candlestick_ptr(
    const QHash<QCandlestickSet *, Candlestick *> *self) {
  return self->size();
}

//  QHash<QCandlestickSet *, Candlestick *>: the key at a place
extern "C" Q_DECL_EXPORT
QCandlestickSet *ritual_map_key_QHash_QCandlestickSet_ptr_Candlestick_ptr(
    const QHash<QCandlestickSet *, Candlestick *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QCandlestickSet *, Candlestick *>: the value at a place
extern "C" Q_DECL_EXPORT
Candlestick *ritual_map_value_QHash_QCandlestickSet_ptr_Candlestick_ptr(
    const QHash<QCandlestickSet *, Candlestick *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QCandlestickSet *, Candlestick *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QCandlestickSet_ptr_Candlestick_ptr(
    const QHash<QCandlestickSet *, Candlestick *> *self,
    QCandlestickSet *key) {
  return self->contains(key);
}

//  QHash<QCandlestickSet *, Candlestick *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
Candlestick *ritual_map_get_QHash_QCandlestickSet_ptr_Candlestick_ptr(
    const QHash<QCandlestickSet *, Candlestick *> *self,
    QCandlestickSet *key) {
  return self->value(key);
}

//  QHash<QCandlestickSet *, Candlestick *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QCandlestickSet_ptr_Candlestick_ptr(
    QHash<QCandlestickSet *, Candlestick *> *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(charts_candlestick_chart)

//  the QMetaType of QHash<QCandlestickSet *, Candlestick *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QCandlestickSet_ptr_Candlestick_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QCandlestickSet *, Candlestick *>>());
}

//  the QMetaAssociation of QHash<QCandlestickSet *, Candlestick *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QCandlestickSet_ptr_Candlestick_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QCandlestickSet *, Candlestick *>>());
}

#endif  // QT_CONFIG(charts_candlestick_chart)
