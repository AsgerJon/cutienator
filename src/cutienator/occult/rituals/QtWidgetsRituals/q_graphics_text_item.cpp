//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicsitem.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteHaveText', written by hand on 2026-12-23, and 'cuteBounds',
//  'cuteSceneChanged', 'CuteQGraphicsTextItem', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicsitem.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>
#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtGui/qtextcursor.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QGraphicsTextItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsTextItem : QGraphicsTextItem {
  using QGraphicsTextItem::sceneEvent;
  using QGraphicsTextItem::mousePressEvent;
  using QGraphicsTextItem::mouseMoveEvent;
  using QGraphicsTextItem::mouseReleaseEvent;
  using QGraphicsTextItem::mouseDoubleClickEvent;
  using QGraphicsTextItem::contextMenuEvent;
  using QGraphicsTextItem::keyPressEvent;
  using QGraphicsTextItem::keyReleaseEvent;
  using QGraphicsTextItem::focusInEvent;
  using QGraphicsTextItem::focusOutEvent;
  using QGraphicsTextItem::dragEnterEvent;
  using QGraphicsTextItem::dragLeaveEvent;
  using QGraphicsTextItem::dragMoveEvent;
  using QGraphicsTextItem::dropEvent;
  using QGraphicsTextItem::inputMethodEvent;
  using QGraphicsTextItem::hoverEnterEvent;
  using QGraphicsTextItem::hoverMoveEvent;
  using QGraphicsTextItem::hoverLeaveEvent;
  using QGraphicsTextItem::inputMethodQuery;
  using QGraphicsTextItem::supportsExtension;
  using QGraphicsTextItem::setExtension;
  using QGraphicsTextItem::extension;
};

//  Has an item make what holds its text, if there is none yet. Qt makes it as
//  a text is set, and reads it as a button of the mouse is pressed or let go
//  without a look. By hand on 2026-12-23 (the ledger's P247).
#if QT_CONFIG(graphicsview)
static void cuteHaveText(const QGraphicsTextItem *item) { item->document(); }
#endif  // QT_CONFIG(graphicsview)

//  A QGraphicsTextItem that Python can take functions over in. Every QGraphicsTextItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteQGraphicsTextItemCall0)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsTextItemCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall2)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall3)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall4)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsTextItemCall5)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsTextItemCall6)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall7)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall8)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall9)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall10)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall11)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall12)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall13)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall14)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall15)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall16)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall17)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall18)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall19)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall20)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall21)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall22)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall23)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall24)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsTextItemCall25)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall26)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall27)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsTextItemCall28)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall29)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsTextItemCall30)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsTextItemCall31)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsTextItemCall32)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsTextItemCall33)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsTextItemCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsTextItemCall35)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall36)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall37)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall38)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsTextItemCall39)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsTextItemCall40)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsTextItemCall41)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
//  By hand on 2026-12-23 (the ledger's P227); see cute_ends.cpp. It is a
//  QObject too, but removes its text before Qt tells of its end.
void cuteEndOfQtWidgets(const void *object);
#if QT_CONFIG(graphicsview)
//  By hand on 2026-12-24 (the ledger's P281); see cute_scene_index.cpp.
QRectF cuteBounds(const QGraphicsItem *item, const QRectF &now,
                  const QRectF &base);
void cuteSceneChanged(const QGraphicsItem *item);
#endif  // QT_CONFIG(graphicsview)
class CuteQGraphicsTextItem : public QGraphicsTextItem {
public:
  using QGraphicsTextItem::QGraphicsTextItem;
  void *taken[42] = {};
  //  By hand on 2026-12-23 (the ledger's P227): Qt tells of its end.
  ~CuteQGraphicsTextItem() override {
    cuteEndOfQtWidgets(static_cast<QObject *>(this));
  }

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12boundingRectEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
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
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[35] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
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
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  QRectF QGraphicsTextItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall0 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall0>(taken[0]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        //  A copy: what Qt asks below may be the program's as well, and its
        //  answer takes the place of this one. By hand on 2026-12-26 (the
        //  ledger's P334).
        const QRectF cuteOne = *cuteGiven;
        return cuteBounds(this, cuteOne, QGraphicsTextItem::boundingRect());
      }
    }
    return QGraphicsTextItem::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsTextItem::shape() const
  QPainterPath shape() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall1 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall1>(taken[1]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsTextItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsTextItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall2 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsTextItem::contains(point);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall3 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall3>(taken[3]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsTextItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall4 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsTextItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsTextItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall5 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall5>(taken[5]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsTextItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsTextItem::type() const
  int type() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall6 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsTextItem::type();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsTextItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall7 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsTextItem::sceneEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::mousePressEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall8 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    cuteHaveText(this);
    QGraphicsTextItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::mouseMoveEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall9 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseReleaseEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall10 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    cuteHaveText(this);
    QGraphicsTextItem::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void
  //      QGraphicsTextItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
  //      *event)
  void mouseDoubleClickEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall11 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    cuteHaveText(this);
    QGraphicsTextItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void
  //      QGraphicsTextItem::contextMenuEvent(QGraphicsSceneContextMenuEven
  //      t *event)
  void contextMenuEvent(QGraphicsSceneContextMenuEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall12 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::contextMenuEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall13 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall14 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall15 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall16 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::dragEnterEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragEnterEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall17 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::dragLeaveEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragLeaveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall18 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::dragMoveEvent(QGraphicsSceneDragDropEvent
  //      *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall19 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall20 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall21 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::inputMethodEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::hoverEnterEvent(QGraphicsSceneHoverEvent
  //      *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall22 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::hoverMoveEvent(QGraphicsSceneHoverEvent
  //      *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall23 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::hoverLeaveEvent(QGraphicsSceneHoverEvent
  //      *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall24 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsTextItem::inputMethodQuery(Qt::InputMethodQuery
  //      query) const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall25 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall25>(taken[25]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsTextItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsTextItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall26 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, static_cast<int>(extension), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsTextItem::supportsExtension(extension);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsTextItem::setExtension(Extension extension, const
  //      QVariant &variant)
  void setExtension(
      QGraphicsItem::Extension extension,
      const QVariant &variant) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall27 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall27>(taken[27]);
      cuteCall(this, static_cast<int>(extension), &variant, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsTextItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsTextItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall28 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall28>(taken[28]);
      const QVariant * cuteGiven = cuteCall(this, &variant, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsTextItem::extension(variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(graphicsview)
  //  bool QGraphicsObject::event(QEvent *ev)
  bool event(QEvent *ev) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall29 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall30 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall31 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall32 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall33 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall34 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall34>(taken[34]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall35 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall35>(taken[35]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall36 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall36>(taken[36]);
      cuteCall(this, phase, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::collidesWithItem(const QGraphicsItem *other,
  //      Qt::ItemSelectionMode mode) const
  bool collidesWithItem(
      const QGraphicsItem *other,
      Qt::ItemSelectionMode mode) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall37 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall38 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &path, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEventFilter(QGraphicsItem *watched, QEvent
  //      *event)
  bool sceneEventFilter(QGraphicsItem *watched, QEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall39 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall40 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::itemChange(GraphicsItemChange change, const
  //      QVariant &value)
  QVariant itemChange(
      QGraphicsItem::GraphicsItemChange change,
      const QVariant &value) override {
    if (change == ItemSceneHasChanged) cuteSceneChanged(this);
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQGraphicsTextItemCall41 cuteCall = reinterpret_cast<CuteQGraphicsTextItemCall41>(taken[41]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::itemChange(change, value);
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
    return cuteClassMeta ? cuteClassMeta : QGraphicsTextItem::metaObject();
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
    return QGraphicsTextItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsTextItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QGraphicsTextItem10metaObjectEv(
    const QGraphicsTextItem *self) {
  return self->metaObject();
}

//  void *QGraphicsTextItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QGraphicsTextItem11qt_metacastEPKc(
    QGraphicsTextItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsTextItem::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QGraphicsTextItem11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsTextItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGraphicsTextItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QGraphicsTextItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGraphicsTextItem::tr(s, c, n));
}

//  QGraphicsTextItem::QGraphicsTextItem(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
QGraphicsTextItem *ritual_ZN17QGraphicsTextItemC1EP13QGraphicsItem(
    QGraphicsItem *parent) {
  return new CuteQGraphicsTextItem(parent);
}

//  QGraphicsTextItem::QGraphicsTextItem(const QString &text, QGraphicsItem
//      *parent)
extern "C" Q_DECL_EXPORT
QGraphicsTextItem *ritual_ZN17QGraphicsTextItemC1ERK7QStringP13QGraphicsItem(
    const QString *text,
    QGraphicsItem *parent) {
  return new CuteQGraphicsTextItem(*text, parent);
}

//  QGraphicsTextItem::~QGraphicsTextItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItemD1Ev(QGraphicsTextItem *self) {
  delete self;
}

//  QString QGraphicsTextItem::toHtml() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QGraphicsTextItem6toHtmlEv(
    const QGraphicsTextItem *self) {
  return new QString(self->toHtml());
}

//  void QGraphicsTextItem::setHtml(const QString &html)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem7setHtmlERK7QString(
    QGraphicsTextItem *self,
    const QString *html) {
  self->setHtml(*html);
}

//  QString QGraphicsTextItem::toPlainText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QGraphicsTextItem11toPlainTextEv(
    const QGraphicsTextItem *self) {
  return new QString(self->toPlainText());
}

//  void QGraphicsTextItem::setPlainText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem12setPlainTextERK7QString(
    QGraphicsTextItem *self,
    const QString *text) {
  self->setPlainText(*text);
}

//  QFont QGraphicsTextItem::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK17QGraphicsTextItem4fontEv(const QGraphicsTextItem *self) {
  return new QFont(self->font());
}

//  void QGraphicsTextItem::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem7setFontERK5QFont(
    QGraphicsTextItem *self,
    const QFont *font) {
  self->setFont(*font);
}

//  void QGraphicsTextItem::setDefaultTextColor(const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem19setDefaultTextColorERK6QColor(
    QGraphicsTextItem *self,
    const QColor *c) {
  self->setDefaultTextColor(*c);
}

//  QColor QGraphicsTextItem::defaultTextColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK17QGraphicsTextItem16defaultTextColorEv(
    const QGraphicsTextItem *self) {
  return new QColor(self->defaultTextColor());
}

//  QRectF QGraphicsTextItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QGraphicsTextItem12boundingRectEv(
    const QGraphicsTextItem *self) {
  return new QRectF(self->boundingRect());
}

//  QPainterPath QGraphicsTextItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK17QGraphicsTextItem5shapeEv(
    const QGraphicsTextItem *self) {
  return new QPainterPath(self->shape());
}

//  bool QGraphicsTextItem::contains(const QPointF &point) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGraphicsTextItem8containsERK7QPointF(
    const QGraphicsTextItem *self,
    const QPointF *point) {
  return self->contains(*point);
}

//  void QGraphicsTextItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsTextItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  bool QGraphicsTextItem::isObscuredBy(const QGraphicsItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGraphicsTextItem12isObscuredByEPK13QGraphicsItem(
    const QGraphicsTextItem *self,
    const QGraphicsItem *item) {
  return self->isObscuredBy(item);
}

//  QPainterPath QGraphicsTextItem::opaqueArea() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK17QGraphicsTextItem10opaqueAreaEv(
    const QGraphicsTextItem *self) {
  return new QPainterPath(self->opaqueArea());
}

//  int QGraphicsTextItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QGraphicsTextItem4typeEv(const QGraphicsTextItem *self) {
  return self->type();
}

//  void QGraphicsTextItem::setTextWidth(qreal width)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem12setTextWidthEd(
    QGraphicsTextItem *self,
    qreal width) {
  self->setTextWidth(width);
}

//  qreal QGraphicsTextItem::textWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QGraphicsTextItem9textWidthEv(
    const QGraphicsTextItem *self) {
  return self->textWidth();
}

//  void QGraphicsTextItem::adjustSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem10adjustSizeEv(QGraphicsTextItem *self) {
  self->adjustSize();
}

//  void QGraphicsTextItem::setDocument(QTextDocument *document)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem11setDocumentEP13QTextDocument(
    QGraphicsTextItem *self,
    QTextDocument *document) {
  self->setDocument(document);
  //  By hand on 2026-12-23 (the ledger's P245): Qt reads through the address
  //  of a document that is gone. With none, an item makes one of its own.
  if (document)
    QObject::connect(
        document, &QObject::destroyed, self,
        [self](const QObject *gone) {
          //  One that goes itself has let go of what knows its document.
          if (!QObjectPrivate::get(self)->isDeletingChildren &&
              self->document() == gone)
            self->setDocument(nullptr);
        },
        Qt::DirectConnection);
}

//  QTextDocument *QGraphicsTextItem::document() const
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_ZNK17QGraphicsTextItem8documentEv(
    const QGraphicsTextItem *self) {
  return self->document();
}

//  void QGraphicsTextItem::setTextInteractionFlags(Qt::TextInteractionFlags
//      flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem23setTextInteractionFlagsE6QFlagsIN2Qt19TextInteractionFlagEE(
    QGraphicsTextItem *self,
    int flags) {
  self->setTextInteractionFlags(
      QFlags<Qt::TextInteractionFlag>::fromInt(flags));
}

//  Qt::TextInteractionFlags QGraphicsTextItem::textInteractionFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QGraphicsTextItem20textInteractionFlagsEv(
    const QGraphicsTextItem *self) {
  return static_cast<int>(self->textInteractionFlags().toInt());
}

//  void QGraphicsTextItem::setTabChangesFocus(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem18setTabChangesFocusEb(
    QGraphicsTextItem *self,
    bool b) {
  self->setTabChangesFocus(b);
}

//  bool QGraphicsTextItem::tabChangesFocus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGraphicsTextItem15tabChangesFocusEv(
    const QGraphicsTextItem *self) {
  return self->tabChangesFocus();
}

//  void QGraphicsTextItem::setOpenExternalLinks(bool open)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem20setOpenExternalLinksEb(
    QGraphicsTextItem *self,
    bool open) {
  self->setOpenExternalLinks(open);
}

//  bool QGraphicsTextItem::openExternalLinks() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGraphicsTextItem17openExternalLinksEv(
    const QGraphicsTextItem *self) {
  return self->openExternalLinks();
}

//  void QGraphicsTextItem::setTextCursor(const QTextCursor &cursor)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem13setTextCursorERK11QTextCursor(
    QGraphicsTextItem *self,
    const QTextCursor *cursor) {
  self->setTextCursor(*cursor);
}

//  QTextCursor QGraphicsTextItem::textCursor() const
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_ZNK17QGraphicsTextItem10textCursorEv(
    const QGraphicsTextItem *self) {
  return new QTextCursor(self->textCursor());
}

//  void QGraphicsTextItem::linkActivated(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem13linkActivatedERK7QString(
    QGraphicsTextItem *self,
    const QString *a0) {
  self->linkActivated(*a0);
}

//  void QGraphicsTextItem::linkHovered(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem11linkHoveredERK7QString(
    QGraphicsTextItem *self,
    const QString *a0) {
  self->linkHovered(*a0);
}

//  bool QGraphicsTextItem::sceneEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QGraphicsTextItem10sceneEventEP6QEvent(
    QGraphicsTextItem *self,
    QEvent *event) {
  return self->sceneEvent(event);
}

//  void QGraphicsTextItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  cuteHaveText(self);
  self->mousePressEvent(event);
}

//  void QGraphicsTextItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem14mouseMoveEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseMoveEvent(event);
}

//  void QGraphicsTextItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  cuteHaveText(self);
  self->mouseReleaseEvent(event);
}

//  void QGraphicsTextItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  cuteHaveText(self);
  self->mouseDoubleClickEvent(event);
}

//  void QGraphicsTextItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneContextMenuEvent *event) {
  self->contextMenuEvent(event);
}

//  void QGraphicsTextItem::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem13keyPressEventEP9QKeyEvent(
    QGraphicsTextItem *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

//  void QGraphicsTextItem::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem15keyReleaseEventEP9QKeyEvent(
    QGraphicsTextItem *self,
    QKeyEvent *event) {
  self->keyReleaseEvent(event);
}

//  void QGraphicsTextItem::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem12focusInEventEP11QFocusEvent(
    QGraphicsTextItem *self,
    QFocusEvent *event) {
  self->focusInEvent(event);
}

//  void QGraphicsTextItem::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem13focusOutEventEP11QFocusEvent(
    QGraphicsTextItem *self,
    QFocusEvent *event) {
  self->focusOutEvent(event);
}

//  void QGraphicsTextItem::dragEnterEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem14dragEnterEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragEnterEvent(event);
}

//  void QGraphicsTextItem::dragLeaveEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragLeaveEvent(event);
}

//  void QGraphicsTextItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem13dragMoveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragMoveEvent(event);
}

//  void QGraphicsTextItem::dropEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem9dropEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dropEvent(event);
}

//  void QGraphicsTextItem::inputMethodEvent(QInputMethodEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem16inputMethodEventEP17QInputMethodEvent(
    QGraphicsTextItem *self,
    QInputMethodEvent *event) {
  self->inputMethodEvent(event);
}

//  void QGraphicsTextItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverEnterEvent(event);
}

//  void QGraphicsTextItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverMoveEvent(event);
}

//  void QGraphicsTextItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverLeaveEvent(event);
}

//  QVariant QGraphicsTextItem::inputMethodQuery(Qt::InputMethodQuery query)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QGraphicsTextItem16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QGraphicsTextItem *self,
    Qt::InputMethodQuery query) {
  return new QVariant(self->inputMethodQuery(query));
}

//  bool QGraphicsTextItem::supportsExtension(Extension extension) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGraphicsTextItem17supportsExtensionEN13QGraphicsItem9ExtensionE(
    const QGraphicsTextItem *self,
    QGraphicsItem::Extension extension) {
  return self->supportsExtension(extension);
}

//  void QGraphicsTextItem::setExtension(Extension extension, const QVariant
//      &variant)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsTextItem12setExtensionEN13QGraphicsItem9ExtensionERK8QVariant(
    QGraphicsTextItem *self,
    QGraphicsItem::Extension extension,
    const QVariant *variant) {
  self->setExtension(extension, *variant);
}

//  QVariant QGraphicsTextItem::extension(const QVariant &variant) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QGraphicsTextItem9extensionERK8QVariant(
    const QGraphicsTextItem *self,
    const QVariant *variant) {
  return new QVariant(self->extension(*variant));
}

//  a Python function taken by a CuteQGraphicsTextItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsTextItem(
    QGraphicsTextItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsTextItem *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsTextItem, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsTextItem() {
  return &QGraphicsTextItem::staticMetaObject;
}

//  QRectF QGraphicsTextItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK17QGraphicsTextItem12boundingRectEv(
    const QGraphicsTextItem *self) {
  return new QRectF(self->QGraphicsTextItem::boundingRect());
}

//  QPainterPath QGraphicsTextItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK17QGraphicsTextItem5shapeEv(
    const QGraphicsTextItem *self) {
  return new QPainterPath(self->QGraphicsTextItem::shape());
}

//  bool QGraphicsTextItem::contains(const QPointF &point) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QGraphicsTextItem8containsERK7QPointF(
    const QGraphicsTextItem *self,
    const QPointF *point) {
  return self->QGraphicsTextItem::contains(*point);
}

//  void QGraphicsTextItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsTextItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->QGraphicsTextItem::paint(painter, option, widget);
}

//  bool QGraphicsTextItem::isObscuredBy(const QGraphicsItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QGraphicsTextItem12isObscuredByEPK13QGraphicsItem(
    const QGraphicsTextItem *self,
    const QGraphicsItem *item) {
  return self->QGraphicsTextItem::isObscuredBy(item);
}

//  QPainterPath QGraphicsTextItem::opaqueArea() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK17QGraphicsTextItem10opaqueAreaEv(
    const QGraphicsTextItem *self) {
  return new QPainterPath(self->QGraphicsTextItem::opaqueArea());
}

//  int QGraphicsTextItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK17QGraphicsTextItem4typeEv(const QGraphicsTextItem *self) {
  return self->QGraphicsTextItem::type();
}

//  bool QGraphicsTextItem::sceneEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QGraphicsTextItem10sceneEventEP6QEvent(
    QGraphicsTextItem *self,
    QEvent *event) {
  return static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::sceneEvent(
      event);
}

//  void QGraphicsTextItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  cuteHaveText(self);
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::mousePressEvent(
      event);
}

//  void QGraphicsTextItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem14mouseMoveEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::mouseMoveEvent(
      event);
}

//  void QGraphicsTextItem::mouseReleaseEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  cuteHaveText(self);
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::mouseReleaseEvent(
      event);
}

//  void QGraphicsTextItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneMouseEvent *event) {
  cuteHaveText(self);
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::mouseDoubleClickEvent(
      event);
}

//  void QGraphicsTextItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneContextMenuEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::contextMenuEvent(
      event);
}

//  void QGraphicsTextItem::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem13keyPressEventEP9QKeyEvent(
    QGraphicsTextItem *self,
    QKeyEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::keyPressEvent(
      event);
}

//  void QGraphicsTextItem::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem15keyReleaseEventEP9QKeyEvent(
    QGraphicsTextItem *self,
    QKeyEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::keyReleaseEvent(
      event);
}

//  void QGraphicsTextItem::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem12focusInEventEP11QFocusEvent(
    QGraphicsTextItem *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::focusInEvent(
      event);
}

//  void QGraphicsTextItem::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem13focusOutEventEP11QFocusEvent(
    QGraphicsTextItem *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::focusOutEvent(
      event);
}

//  void QGraphicsTextItem::dragEnterEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem14dragEnterEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::dragEnterEvent(
      event);
}

//  void QGraphicsTextItem::dragLeaveEvent(QGraphicsSceneDragDropEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::dragLeaveEvent(
      event);
}

//  void QGraphicsTextItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem13dragMoveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::dragMoveEvent(
      event);
}

//  void QGraphicsTextItem::dropEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem9dropEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::dropEvent(
      event);
}

//  void QGraphicsTextItem::inputMethodEvent(QInputMethodEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem16inputMethodEventEP17QInputMethodEvent(
    QGraphicsTextItem *self,
    QInputMethodEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::inputMethodEvent(
      event);
}

//  void QGraphicsTextItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::hoverEnterEvent(
      event);
}

//  void QGraphicsTextItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::hoverMoveEvent(
      event);
}

//  void QGraphicsTextItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsTextItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::hoverLeaveEvent(
      event);
}

//  QVariant QGraphicsTextItem::inputMethodQuery(Qt::InputMethodQuery query)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK17QGraphicsTextItem16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QGraphicsTextItem *self,
    Qt::InputMethodQuery query) {
  return new QVariant(
      static_cast<const OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::inputMethodQuery(
          query));
}

//  bool QGraphicsTextItem::supportsExtension(Extension extension) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QGraphicsTextItem17supportsExtensionEN13QGraphicsItem9ExtensionE(
    const QGraphicsTextItem *self,
    QGraphicsItem::Extension extension) {
  return static_cast<const OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::supportsExtension(
      extension);
}

//  void QGraphicsTextItem::setExtension(Extension extension, const QVariant
//      &variant)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QGraphicsTextItem12setExtensionEN13QGraphicsItem9ExtensionERK8QVariant(
    QGraphicsTextItem *self,
    QGraphicsItem::Extension extension,
    const QVariant *variant) {
  static_cast<OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::setExtension(
      extension,
      *variant);
}

//  QVariant QGraphicsTextItem::extension(const QVariant &variant) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK17QGraphicsTextItem9extensionERK8QVariant(
    const QGraphicsTextItem *self,
    const QVariant *variant) {
  return new QVariant(
      static_cast<const OwnQGraphicsTextItem *>(self)->OwnQGraphicsTextItem::extension(
          *variant));
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
