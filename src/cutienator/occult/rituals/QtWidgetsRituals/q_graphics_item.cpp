//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicsitem.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteBounds', 'cuteSceneChanged', 'cuteSaidWord', 'cuteTakesEffect',
//  'CuteQGraphicsItem', 'setGraphicsEffect', 'prepareGeometryChange',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtCore/qset.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicsitem.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtGui/qcursor.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicstransform.h>
#endif
#include <QtGui/qpainterpath.h>
#include <QtGui/qregion.h>
#include <QtGui/qpolygon.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QGraphicsItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsItem : QGraphicsItem {
  using QGraphicsItem::sceneEventFilter;
  using QGraphicsItem::sceneEvent;
  using QGraphicsItem::contextMenuEvent;
  using QGraphicsItem::dragEnterEvent;
  using QGraphicsItem::dragLeaveEvent;
  using QGraphicsItem::dragMoveEvent;
  using QGraphicsItem::dropEvent;
  using QGraphicsItem::focusInEvent;
  using QGraphicsItem::focusOutEvent;
  using QGraphicsItem::hoverEnterEvent;
  using QGraphicsItem::hoverMoveEvent;
  using QGraphicsItem::hoverLeaveEvent;
  using QGraphicsItem::keyPressEvent;
  using QGraphicsItem::keyReleaseEvent;
  using QGraphicsItem::mousePressEvent;
  using QGraphicsItem::mouseMoveEvent;
  using QGraphicsItem::mouseReleaseEvent;
  using QGraphicsItem::mouseDoubleClickEvent;
  using QGraphicsItem::wheelEvent;
  using QGraphicsItem::inputMethodEvent;
  using QGraphicsItem::inputMethodQuery;
  using QGraphicsItem::itemChange;
  using QGraphicsItem::supportsExtension;
  using QGraphicsItem::setExtension;
  using QGraphicsItem::extension;
};

//  A QGraphicsItem that Python can take functions over in. Every QGraphicsItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall0)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteQGraphicsItemCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsItemCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemCall3)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemCall4)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemCall5)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemCall6)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsItemCall7)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall8)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsItemCall9)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemCall10)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemCall11)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall12)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall13)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall14)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall15)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall16)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall17)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall18)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall19)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall20)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall21)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall22)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall23)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall24)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall25)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall26)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall27)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall28)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall29)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsItemCall30)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsItemCall31)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsItemCall32)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsItemCall33)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsItemCall34)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtWidgets(const void *object);
#if QT_CONFIG(graphicsview)
//  By hand on 2026-12-24 (the ledger's P281); see cute_scene_index.cpp.
QRectF cuteBounds(const QGraphicsItem *item, const QRectF &now,
                  const QRectF &base);
void cuteSceneChanged(const QGraphicsItem *item);
void cuteSaidWord(const QGraphicsItem *item);
void cuteTakesEffect(const QGraphicsItem *item);
#endif  // QT_CONFIG(graphicsview)
class CuteQGraphicsItem : public QGraphicsItem {
public:
  using QGraphicsItem::QGraphicsItem;
  void *taken[35] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQGraphicsItem() override { cuteEndOfQtWidgets(this); }

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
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
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem5shapeEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem8containsERK7QPointF")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem12isObscuredByEPKS_")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem10opaqueAreaEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem4typeEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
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
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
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
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[0]) {
      int handled = 0;
      CuteQGraphicsItemCall0 call = reinterpret_cast<CuteQGraphicsItemCall0>(taken[0]);
      call(this, phase, &handled);
      if (handled) return;
    }
    QGraphicsItem::advance(phase);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QRectF QGraphicsItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQGraphicsItemCall1 call = reinterpret_cast<CuteQGraphicsItemCall1>(taken[1]);
      const QRectF * given = call(this, &handled);
      if (handled && given)
        return cuteBounds(this, *given, QRectF());
    }
    return QRectF();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::shape() const
  QPainterPath shape() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQGraphicsItemCall2 call = reinterpret_cast<CuteQGraphicsItemCall2>(taken[2]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQGraphicsItemCall3 call = reinterpret_cast<CuteQGraphicsItemCall3>(taken[3]);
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
    if (taken[4]) {
      int handled = 0;
      CuteQGraphicsItemCall4 call = reinterpret_cast<CuteQGraphicsItemCall4>(taken[4]);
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
    if (taken[5]) {
      int handled = 0;
      CuteQGraphicsItemCall5 call = reinterpret_cast<CuteQGraphicsItemCall5>(taken[5]);
      bool given = call(this, &path, static_cast<int>(mode), &handled);
      if (handled) return given;
    }
    return QGraphicsItem::collidesWithPath(path, mode);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQGraphicsItemCall6 call = reinterpret_cast<CuteQGraphicsItemCall6>(taken[6]);
      bool given = call(this, item, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQGraphicsItemCall7 call = reinterpret_cast<CuteQGraphicsItemCall7>(taken[7]);
      const QPainterPath * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[8]) {
      int handled = 0;
      CuteQGraphicsItemCall8 call = reinterpret_cast<CuteQGraphicsItemCall8>(taken[8]);
      call(this, painter, option, widget, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsItem::type() const
  int type() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQGraphicsItemCall9 call = reinterpret_cast<CuteQGraphicsItemCall9>(taken[9]);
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
    if (taken[10]) {
      int handled = 0;
      CuteQGraphicsItemCall10 call = reinterpret_cast<CuteQGraphicsItemCall10>(taken[10]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQGraphicsItemCall11 call = reinterpret_cast<CuteQGraphicsItemCall11>(taken[11]);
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
    if (taken[12]) {
      int handled = 0;
      CuteQGraphicsItemCall12 call = reinterpret_cast<CuteQGraphicsItemCall12>(taken[12]);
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
    if (taken[13]) {
      int handled = 0;
      CuteQGraphicsItemCall13 call = reinterpret_cast<CuteQGraphicsItemCall13>(taken[13]);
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
    if (taken[14]) {
      int handled = 0;
      CuteQGraphicsItemCall14 call = reinterpret_cast<CuteQGraphicsItemCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[15]) {
      int handled = 0;
      CuteQGraphicsItemCall15 call = reinterpret_cast<CuteQGraphicsItemCall15>(taken[15]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[16]) {
      int handled = 0;
      CuteQGraphicsItemCall16 call = reinterpret_cast<CuteQGraphicsItemCall16>(taken[16]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[17]) {
      int handled = 0;
      CuteQGraphicsItemCall17 call = reinterpret_cast<CuteQGraphicsItemCall17>(taken[17]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQGraphicsItemCall18 call = reinterpret_cast<CuteQGraphicsItemCall18>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      CuteQGraphicsItemCall19 call = reinterpret_cast<CuteQGraphicsItemCall19>(taken[19]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      CuteQGraphicsItemCall20 call = reinterpret_cast<CuteQGraphicsItemCall20>(taken[20]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[21]) {
      int handled = 0;
      CuteQGraphicsItemCall21 call = reinterpret_cast<CuteQGraphicsItemCall21>(taken[21]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQGraphicsItemCall22 call = reinterpret_cast<CuteQGraphicsItemCall22>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteQGraphicsItemCall23 call = reinterpret_cast<CuteQGraphicsItemCall23>(taken[23]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CuteQGraphicsItemCall24 call = reinterpret_cast<CuteQGraphicsItemCall24>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CuteQGraphicsItemCall25 call = reinterpret_cast<CuteQGraphicsItemCall25>(taken[25]);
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
    if (taken[26]) {
      int handled = 0;
      CuteQGraphicsItemCall26 call = reinterpret_cast<CuteQGraphicsItemCall26>(taken[26]);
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
    if (taken[27]) {
      int handled = 0;
      CuteQGraphicsItemCall27 call = reinterpret_cast<CuteQGraphicsItemCall27>(taken[27]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[28]) {
      int handled = 0;
      CuteQGraphicsItemCall28 call = reinterpret_cast<CuteQGraphicsItemCall28>(taken[28]);
      call(this, event, &handled);
      if (handled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[29]) {
      int handled = 0;
      CuteQGraphicsItemCall29 call = reinterpret_cast<CuteQGraphicsItemCall29>(taken[29]);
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
    if (taken[30]) {
      int handled = 0;
      CuteQGraphicsItemCall30 call = reinterpret_cast<CuteQGraphicsItemCall30>(taken[30]);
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
    if (change == ItemSceneHasChanged) cuteSceneChanged(this);
    if (taken[31]) {
      int handled = 0;
      CuteQGraphicsItemCall31 call = reinterpret_cast<CuteQGraphicsItemCall31>(taken[31]);
      const QVariant * given = call(this, static_cast<int>(change), &value, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::supportsExtension(Extension extension) const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[32]) {
      int handled = 0;
      CuteQGraphicsItemCall32 call = reinterpret_cast<CuteQGraphicsItemCall32>(taken[32]);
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
    if (taken[33]) {
      int handled = 0;
      CuteQGraphicsItemCall33 call = reinterpret_cast<CuteQGraphicsItemCall33>(taken[33]);
      call(this, static_cast<int>(extension), &variant, &handled);
      if (handled) return;
    }
    QGraphicsItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsItem::extension(const QVariant &variant) const
  QVariant extension(const QVariant &variant) const override {
    if (taken[34]) {
      int handled = 0;
      CuteQGraphicsItemCall34 call = reinterpret_cast<CuteQGraphicsItemCall34>(taken[34]);
      const QVariant * given = call(this, &variant, &handled);
      if (handled && given) return *given;
    }
    return QGraphicsItem::extension(variant);
  }
#endif  // QT_CONFIG(graphicsview)
};

//  QGraphicsItem::QGraphicsItem(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZN13QGraphicsItemC1EPS_(QGraphicsItem *parent) {
  return new CuteQGraphicsItem(parent);
}

//  QGraphicsItem::~QGraphicsItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItemD1Ev(QGraphicsItem *self) {
  delete self;
}

//  QGraphicsScene *QGraphicsItem::scene() const
extern "C" Q_DECL_EXPORT
QGraphicsScene *ritual_ZNK13QGraphicsItem5sceneEv(
    const QGraphicsItem *self) {
  return self->scene();
}

//  QGraphicsItem *QGraphicsItem::parentItem() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK13QGraphicsItem10parentItemEv(
    const QGraphicsItem *self) {
  return self->parentItem();
}

//  QGraphicsItem *QGraphicsItem::topLevelItem() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK13QGraphicsItem12topLevelItemEv(
    const QGraphicsItem *self) {
  return self->topLevelItem();
}

//  QGraphicsObject *QGraphicsItem::parentObject() const
extern "C" Q_DECL_EXPORT
QGraphicsObject *ritual_ZNK13QGraphicsItem12parentObjectEv(
    const QGraphicsItem *self) {
  return self->parentObject();
}

//  QGraphicsWidget *QGraphicsItem::parentWidget() const
extern "C" Q_DECL_EXPORT
QGraphicsWidget *ritual_ZNK13QGraphicsItem12parentWidgetEv(
    const QGraphicsItem *self) {
  return self->parentWidget();
}

//  QGraphicsWidget *QGraphicsItem::topLevelWidget() const
extern "C" Q_DECL_EXPORT
QGraphicsWidget *ritual_ZNK13QGraphicsItem14topLevelWidgetEv(
    const QGraphicsItem *self) {
  return self->topLevelWidget();
}

//  QGraphicsWidget *QGraphicsItem::window() const
extern "C" Q_DECL_EXPORT
QGraphicsWidget *ritual_ZNK13QGraphicsItem6windowEv(
    const QGraphicsItem *self) {
  return self->window();
}

//  QGraphicsItem *QGraphicsItem::panel() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK13QGraphicsItem5panelEv(const QGraphicsItem *self) {
  return self->panel();
}

//  void QGraphicsItem::setParentItem(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem13setParentItemEPS_(
    QGraphicsItem *self,
    QGraphicsItem *parent) {
  self->setParentItem(parent);
}

//  QList<QGraphicsItem *> QGraphicsItem::childItems() const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK13QGraphicsItem10childItemsEv(
    const QGraphicsItem *self) {
  return new QList<QGraphicsItem *>(self->childItems());
}

//  bool QGraphicsItem::isWidget() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem8isWidgetEv(const QGraphicsItem *self) {
  return self->isWidget();
}

//  bool QGraphicsItem::isWindow() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem8isWindowEv(const QGraphicsItem *self) {
  return self->isWindow();
}

//  bool QGraphicsItem::isPanel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem7isPanelEv(const QGraphicsItem *self) {
  return self->isPanel();
}

//  QGraphicsObject *QGraphicsItem::toGraphicsObject()
extern "C" Q_DECL_EXPORT
QGraphicsObject *ritual_ZN13QGraphicsItem16toGraphicsObjectEv(
    QGraphicsItem *self) {
  return self->toGraphicsObject();
}

//  const QGraphicsObject *QGraphicsItem::toGraphicsObject() const
extern "C" Q_DECL_EXPORT
const QGraphicsObject *ritual_ZNK13QGraphicsItem16toGraphicsObjectEv(
    const QGraphicsItem *self) {
  return self->toGraphicsObject();
}

//  QGraphicsItemGroup *QGraphicsItem::group() const
extern "C" Q_DECL_EXPORT
QGraphicsItemGroup *ritual_ZNK13QGraphicsItem5groupEv(
    const QGraphicsItem *self) {
  return self->group();
}

//  void QGraphicsItem::setGroup(QGraphicsItemGroup *group)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem8setGroupEP18QGraphicsItemGroup(
    QGraphicsItem *self,
    QGraphicsItemGroup *group) {
  self->setGroup(group);
}

//  GraphicsItemFlags QGraphicsItem::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QGraphicsItem5flagsEv(const QGraphicsItem *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QGraphicsItem::setFlag(GraphicsItemFlag flag, bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem7setFlagENS_16GraphicsItemFlagEb(
    QGraphicsItem *self,
    QGraphicsItem::GraphicsItemFlag flag,
    bool enabled) {
  self->setFlag(flag, enabled);
}

//  void QGraphicsItem::setFlags(GraphicsItemFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem8setFlagsE6QFlagsINS_16GraphicsItemFlagEE(
    QGraphicsItem *self,
    int flags) {
  self->setFlags(QFlags<QGraphicsItem::GraphicsItemFlag>::fromInt(flags));
}

//  CacheMode QGraphicsItem::cacheMode() const
extern "C" Q_DECL_EXPORT
QGraphicsItem::CacheMode ritual_ZNK13QGraphicsItem9cacheModeEv(
    const QGraphicsItem *self) {
  return self->cacheMode();
}

//  void QGraphicsItem::setCacheMode(CacheMode mode, const QSize &cacheSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem12setCacheModeENS_9CacheModeERK5QSize(
    QGraphicsItem *self,
    QGraphicsItem::CacheMode mode,
    const QSize *cacheSize) {
  self->setCacheMode(mode, *cacheSize);
}

//  PanelModality QGraphicsItem::panelModality() const
extern "C" Q_DECL_EXPORT
QGraphicsItem::PanelModality ritual_ZNK13QGraphicsItem13panelModalityEv(
    const QGraphicsItem *self) {
  return self->panelModality();
}

//  void QGraphicsItem::setPanelModality(PanelModality panelModality)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem16setPanelModalityENS_13PanelModalityE(
    QGraphicsItem *self,
    QGraphicsItem::PanelModality panelModality) {
  self->setPanelModality(panelModality);
}

//  bool QGraphicsItem::isBlockedByModalPanel(QGraphicsItem **blockingPanel)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem21isBlockedByModalPanelEPPS_(
    const QGraphicsItem *self,
    QGraphicsItem **blockingPanel) {
  return self->isBlockedByModalPanel(blockingPanel);
}

#if QT_CONFIG(tooltip)
//  QString QGraphicsItem::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QGraphicsItem7toolTipEv(const QGraphicsItem *self) {
  return new QString(self->toolTip());
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  void QGraphicsItem::setToolTip(const QString &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem10setToolTipERK7QString(
    QGraphicsItem *self,
    const QString *toolTip) {
  self->setToolTip(*toolTip);
}
#endif  // QT_CONFIG(tooltip)

#if !defined(QT_NO_CURSOR)
//  QCursor QGraphicsItem::cursor() const
extern "C" Q_DECL_EXPORT
QCursor *ritual_ZNK13QGraphicsItem6cursorEv(const QGraphicsItem *self) {
  return new QCursor(self->cursor());
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  void QGraphicsItem::setCursor(const QCursor &cursor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem9setCursorERK7QCursor(
    QGraphicsItem *self,
    const QCursor *cursor) {
  self->setCursor(*cursor);
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  bool QGraphicsItem::hasCursor() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem9hasCursorEv(const QGraphicsItem *self) {
  return self->hasCursor();
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  void QGraphicsItem::unsetCursor()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem11unsetCursorEv(QGraphicsItem *self) {
  self->unsetCursor();
}
#endif  // !defined(QT_NO_CURSOR)

//  bool QGraphicsItem::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem9isVisibleEv(const QGraphicsItem *self) {
  return self->isVisible();
}

//  bool QGraphicsItem::isVisibleTo(const QGraphicsItem *parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem11isVisibleToEPKS_(
    const QGraphicsItem *self,
    const QGraphicsItem *parent) {
  return self->isVisibleTo(parent);
}

//  void QGraphicsItem::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem10setVisibleEb(
    QGraphicsItem *self,
    bool visible) {
  self->setVisible(visible);
}

//  void QGraphicsItem::hide()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem4hideEv(QGraphicsItem *self) {
  self->hide();
}

//  void QGraphicsItem::show()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem4showEv(QGraphicsItem *self) {
  self->show();
}

//  bool QGraphicsItem::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem9isEnabledEv(const QGraphicsItem *self) {
  return self->isEnabled();
}

//  void QGraphicsItem::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem10setEnabledEb(
    QGraphicsItem *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  bool QGraphicsItem::isSelected() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem10isSelectedEv(const QGraphicsItem *self) {
  return self->isSelected();
}

//  void QGraphicsItem::setSelected(bool selected)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem11setSelectedEb(
    QGraphicsItem *self,
    bool selected) {
  self->setSelected(selected);
}

//  bool QGraphicsItem::acceptDrops() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem11acceptDropsEv(const QGraphicsItem *self) {
  return self->acceptDrops();
}

//  void QGraphicsItem::setAcceptDrops(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem14setAcceptDropsEb(
    QGraphicsItem *self,
    bool on) {
  self->setAcceptDrops(on);
}

//  qreal QGraphicsItem::opacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem7opacityEv(const QGraphicsItem *self) {
  return self->opacity();
}

//  qreal QGraphicsItem::effectiveOpacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem16effectiveOpacityEv(
    const QGraphicsItem *self) {
  return self->effectiveOpacity();
}

//  void QGraphicsItem::setOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem10setOpacityEd(
    QGraphicsItem *self,
    qreal opacity) {
  self->setOpacity(opacity);
}

#if QT_CONFIG(graphicseffect)
//  QGraphicsEffect *QGraphicsItem::graphicsEffect() const
extern "C" Q_DECL_EXPORT
QGraphicsEffect *ritual_ZNK13QGraphicsItem14graphicsEffectEv(
    const QGraphicsItem *self) {
  return self->graphicsEffect();
}
#endif  // QT_CONFIG(graphicseffect)

#if QT_CONFIG(graphicseffect)
//  void QGraphicsItem::setGraphicsEffect(QGraphicsEffect *effect)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem17setGraphicsEffectEP15QGraphicsEffect(
    QGraphicsItem *self,
    QGraphicsEffect *effect) {
  self->setGraphicsEffect(effect);
  cuteTakesEffect(self);
}
#endif  // QT_CONFIG(graphicseffect)

//  Qt::MouseButtons QGraphicsItem::acceptedMouseButtons() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QGraphicsItem20acceptedMouseButtonsEv(
    const QGraphicsItem *self) {
  return static_cast<int>(self->acceptedMouseButtons().toInt());
}

//  void QGraphicsItem::setAcceptedMouseButtons(Qt::MouseButtons buttons)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem23setAcceptedMouseButtonsE6QFlagsIN2Qt11MouseButtonEE(
    QGraphicsItem *self,
    int buttons) {
  self->setAcceptedMouseButtons(QFlags<Qt::MouseButton>::fromInt(buttons));
}

//  bool QGraphicsItem::acceptHoverEvents() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem17acceptHoverEventsEv(
    const QGraphicsItem *self) {
  return self->acceptHoverEvents();
}

//  void QGraphicsItem::setAcceptHoverEvents(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem20setAcceptHoverEventsEb(
    QGraphicsItem *self,
    bool enabled) {
  self->setAcceptHoverEvents(enabled);
}

//  bool QGraphicsItem::acceptTouchEvents() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem17acceptTouchEventsEv(
    const QGraphicsItem *self) {
  return self->acceptTouchEvents();
}

//  void QGraphicsItem::setAcceptTouchEvents(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem20setAcceptTouchEventsEb(
    QGraphicsItem *self,
    bool enabled) {
  self->setAcceptTouchEvents(enabled);
}

//  bool QGraphicsItem::filtersChildEvents() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem18filtersChildEventsEv(
    const QGraphicsItem *self) {
  return self->filtersChildEvents();
}

//  void QGraphicsItem::setFiltersChildEvents(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem21setFiltersChildEventsEb(
    QGraphicsItem *self,
    bool enabled) {
  self->setFiltersChildEvents(enabled);
}

//  bool QGraphicsItem::handlesChildEvents() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem18handlesChildEventsEv(
    const QGraphicsItem *self) {
  return self->handlesChildEvents();
}

//  void QGraphicsItem::setHandlesChildEvents(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem21setHandlesChildEventsEb(
    QGraphicsItem *self,
    bool enabled) {
  self->setHandlesChildEvents(enabled);
}

//  bool QGraphicsItem::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem8isActiveEv(const QGraphicsItem *self) {
  return self->isActive();
}

//  void QGraphicsItem::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem9setActiveEb(QGraphicsItem *self, bool active) {
  self->setActive(active);
}

//  bool QGraphicsItem::hasFocus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem8hasFocusEv(const QGraphicsItem *self) {
  return self->hasFocus();
}

//  void QGraphicsItem::setFocus(Qt::FocusReason focusReason)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem8setFocusEN2Qt11FocusReasonE(
    QGraphicsItem *self,
    Qt::FocusReason focusReason) {
  self->setFocus(focusReason);
}

//  void QGraphicsItem::clearFocus()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem10clearFocusEv(QGraphicsItem *self) {
  self->clearFocus();
}

//  QGraphicsItem *QGraphicsItem::focusProxy() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK13QGraphicsItem10focusProxyEv(
    const QGraphicsItem *self) {
  return self->focusProxy();
}

//  void QGraphicsItem::setFocusProxy(QGraphicsItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem13setFocusProxyEPS_(
    QGraphicsItem *self,
    QGraphicsItem *item) {
  self->setFocusProxy(item);
}

//  QGraphicsItem *QGraphicsItem::focusItem() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK13QGraphicsItem9focusItemEv(
    const QGraphicsItem *self) {
  return self->focusItem();
}

//  QGraphicsItem *QGraphicsItem::focusScopeItem() const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK13QGraphicsItem14focusScopeItemEv(
    const QGraphicsItem *self) {
  return self->focusScopeItem();
}

//  void QGraphicsItem::grabMouse()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem9grabMouseEv(QGraphicsItem *self) {
  self->grabMouse();
}

//  void QGraphicsItem::ungrabMouse()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem11ungrabMouseEv(QGraphicsItem *self) {
  self->ungrabMouse();
}

//  void QGraphicsItem::grabKeyboard()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem12grabKeyboardEv(QGraphicsItem *self) {
  self->grabKeyboard();
}

//  void QGraphicsItem::ungrabKeyboard()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem14ungrabKeyboardEv(QGraphicsItem *self) {
  self->ungrabKeyboard();
}

//  QPointF QGraphicsItem::pos() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem3posEv(const QGraphicsItem *self) {
  return new QPointF(self->pos());
}

//  qreal QGraphicsItem::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem1xEv(const QGraphicsItem *self) {
  return self->x();
}

//  void QGraphicsItem::setX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem4setXEd(QGraphicsItem *self, qreal x) {
  self->setX(x);
}

//  qreal QGraphicsItem::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem1yEv(const QGraphicsItem *self) {
  return self->y();
}

//  void QGraphicsItem::setY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem4setYEd(QGraphicsItem *self, qreal y) {
  self->setY(y);
}

//  QPointF QGraphicsItem::scenePos() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem8scenePosEv(const QGraphicsItem *self) {
  return new QPointF(self->scenePos());
}

//  void QGraphicsItem::setPos(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem6setPosERK7QPointF(
    QGraphicsItem *self,
    const QPointF *pos) {
  self->setPos(*pos);
}

//  void QGraphicsItem::setPos(qreal x, qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem6setPosEdd(
    QGraphicsItem *self,
    qreal x,
    qreal y) {
  self->setPos(x, y);
}

//  void QGraphicsItem::moveBy(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem6moveByEdd(
    QGraphicsItem *self,
    qreal dx,
    qreal dy) {
  self->moveBy(dx, dy);
}

//  void QGraphicsItem::ensureVisible(const QRectF &rect, int xmargin, int
//      ymargin)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem13ensureVisibleERK6QRectFii(
    QGraphicsItem *self,
    const QRectF *rect,
    int xmargin,
    int ymargin) {
  self->ensureVisible(*rect, xmargin, ymargin);
}

//  void QGraphicsItem::ensureVisible(qreal x, qreal y, qreal w, qreal h, int
//      xmargin, int ymargin)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem13ensureVisibleEddddii(
    QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h,
    int xmargin,
    int ymargin) {
  self->ensureVisible(x, y, w, h, xmargin, ymargin);
}

//  QTransform QGraphicsItem::transform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK13QGraphicsItem9transformEv(
    const QGraphicsItem *self) {
  return new QTransform(self->transform());
}

//  QTransform QGraphicsItem::sceneTransform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK13QGraphicsItem14sceneTransformEv(
    const QGraphicsItem *self) {
  return new QTransform(self->sceneTransform());
}

//  QTransform QGraphicsItem::deviceTransform(const QTransform
//      &viewportTransform) const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK13QGraphicsItem15deviceTransformERK10QTransform(
    const QGraphicsItem *self,
    const QTransform *viewportTransform) {
  return new QTransform(self->deviceTransform(*viewportTransform));
}

//  QTransform QGraphicsItem::itemTransform(const QGraphicsItem *other, bool
//      *ok) const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK13QGraphicsItem13itemTransformEPKS_Pb(
    const QGraphicsItem *self,
    const QGraphicsItem *other,
    bool *ok) {
  return new QTransform(self->itemTransform(other, ok));
}

//  void QGraphicsItem::setTransform(const QTransform &matrix, bool combine)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem12setTransformERK10QTransformb(
    QGraphicsItem *self,
    const QTransform *matrix,
    bool combine) {
  self->setTransform(*matrix, combine);
}

//  void QGraphicsItem::resetTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem14resetTransformEv(QGraphicsItem *self) {
  self->resetTransform();
}

//  void QGraphicsItem::setRotation(qreal angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem11setRotationEd(
    QGraphicsItem *self,
    qreal angle) {
  self->setRotation(angle);
}

//  qreal QGraphicsItem::rotation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem8rotationEv(const QGraphicsItem *self) {
  return self->rotation();
}

//  void QGraphicsItem::setScale(qreal scale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem8setScaleEd(QGraphicsItem *self, qreal scale) {
  self->setScale(scale);
}

//  qreal QGraphicsItem::scale() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem5scaleEv(const QGraphicsItem *self) {
  return self->scale();
}

//  QList<QGraphicsTransform *> QGraphicsItem::transformations() const
extern "C" Q_DECL_EXPORT
QList<QGraphicsTransform *> *ritual_ZNK13QGraphicsItem15transformationsEv(
    const QGraphicsItem *self) {
  return new QList<QGraphicsTransform *>(self->transformations());
}

//  void QGraphicsItem::setTransformations(const QList<QGraphicsTransform *>
//      &transformations)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem18setTransformationsERK5QListIP18QGraphicsTransformE(
    QGraphicsItem *self,
    const QList<QGraphicsTransform *> *transformations) {
  self->setTransformations(*transformations);
}

//  QPointF QGraphicsItem::transformOriginPoint() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem20transformOriginPointEv(
    const QGraphicsItem *self) {
  return new QPointF(self->transformOriginPoint());
}

//  void QGraphicsItem::setTransformOriginPoint(const QPointF &origin)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem23setTransformOriginPointERK7QPointF(
    QGraphicsItem *self,
    const QPointF *origin) {
  self->setTransformOriginPoint(*origin);
}

//  void QGraphicsItem::setTransformOriginPoint(qreal ax, qreal ay)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem23setTransformOriginPointEdd(
    QGraphicsItem *self,
    qreal ax,
    qreal ay) {
  self->setTransformOriginPoint(ax, ay);
}

//  void QGraphicsItem::advance(int phase)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem7advanceEi(QGraphicsItem *self, int phase) {
  self->advance(phase);
}

//  qreal QGraphicsItem::zValue() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem6zValueEv(const QGraphicsItem *self) {
  return self->zValue();
}

//  void QGraphicsItem::setZValue(qreal z)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem9setZValueEd(QGraphicsItem *self, qreal z) {
  self->setZValue(z);
}

//  void QGraphicsItem::stackBefore(const QGraphicsItem *sibling)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem11stackBeforeEPKS_(
    QGraphicsItem *self,
    const QGraphicsItem *sibling) {
  self->stackBefore(sibling);
}

//  QRectF QGraphicsItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem12boundingRectEv(
    const QGraphicsItem *self) {
  return new QRectF(self->boundingRect());
}

//  QRectF QGraphicsItem::childrenBoundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem20childrenBoundingRectEv(
    const QGraphicsItem *self) {
  return new QRectF(self->childrenBoundingRect());
}

//  QRectF QGraphicsItem::sceneBoundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem17sceneBoundingRectEv(
    const QGraphicsItem *self) {
  return new QRectF(self->sceneBoundingRect());
}

//  QPainterPath QGraphicsItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem5shapeEv(const QGraphicsItem *self) {
  return new QPainterPath(self->shape());
}

//  bool QGraphicsItem::isClipped() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem9isClippedEv(const QGraphicsItem *self) {
  return self->isClipped();
}

//  QPainterPath QGraphicsItem::clipPath() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem8clipPathEv(
    const QGraphicsItem *self) {
  return new QPainterPath(self->clipPath());
}

//  bool QGraphicsItem::contains(const QPointF &point) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem8containsERK7QPointF(
    const QGraphicsItem *self,
    const QPointF *point) {
  return self->contains(*point);
}

//  bool QGraphicsItem::collidesWithItem(const QGraphicsItem *other,
//      Qt::ItemSelectionMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE(
    const QGraphicsItem *self,
    const QGraphicsItem *other,
    Qt::ItemSelectionMode mode) {
  return self->collidesWithItem(other, mode);
}

//  bool QGraphicsItem::collidesWithPath(const QPainterPath &path,
//      Qt::ItemSelectionMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE(
    const QGraphicsItem *self,
    const QPainterPath *path,
    Qt::ItemSelectionMode mode) {
  return self->collidesWithPath(*path, mode);
}

//  QList<QGraphicsItem *>
//      QGraphicsItem::collidingItems(Qt::ItemSelectionMode mode) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_ZNK13QGraphicsItem14collidingItemsEN2Qt17ItemSelectionModeE(
    const QGraphicsItem *self,
    Qt::ItemSelectionMode mode) {
  return new QList<QGraphicsItem *>(self->collidingItems(mode));
}

//  bool QGraphicsItem::isObscured(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem10isObscuredERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return self->isObscured(*rect);
}

//  bool QGraphicsItem::isObscured(qreal x, qreal y, qreal w, qreal h) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem10isObscuredEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return self->isObscured(x, y, w, h);
}

//  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem12isObscuredByEPKS_(
    const QGraphicsItem *self,
    const QGraphicsItem *item) {
  return self->isObscuredBy(item);
}

//  QPainterPath QGraphicsItem::opaqueArea() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem10opaqueAreaEv(
    const QGraphicsItem *self) {
  return new QPainterPath(self->opaqueArea());
}

//  QRegion QGraphicsItem::boundingRegion(const QTransform
//      &itemToDeviceTransform) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK13QGraphicsItem14boundingRegionERK10QTransform(
    const QGraphicsItem *self,
    const QTransform *itemToDeviceTransform) {
  return new QRegion(self->boundingRegion(*itemToDeviceTransform));
}

//  qreal QGraphicsItem::boundingRegionGranularity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QGraphicsItem25boundingRegionGranularityEv(
    const QGraphicsItem *self) {
  return self->boundingRegionGranularity();
}

//  void QGraphicsItem::setBoundingRegionGranularity(qreal granularity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem28setBoundingRegionGranularityEd(
    QGraphicsItem *self,
    qreal granularity) {
  self->setBoundingRegionGranularity(granularity);
}

//  void QGraphicsItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  void QGraphicsItem::update(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem6updateERK6QRectF(
    QGraphicsItem *self,
    const QRectF *rect) {
  self->update(*rect);
}

//  void QGraphicsItem::update(qreal x, qreal y, qreal width, qreal height)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem6updateEdddd(
    QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal width,
    qreal height) {
  self->update(x, y, width, height);
}

//  void QGraphicsItem::scroll(qreal dx, qreal dy, const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem6scrollEddRK6QRectF(
    QGraphicsItem *self,
    qreal dx,
    qreal dy,
    const QRectF *rect) {
  self->scroll(dx, dy, *rect);
}

//  QPointF QGraphicsItem::mapToItem(const QGraphicsItem *item, const QPointF
//      &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem9mapToItemEPKS_RK7QPointF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QPointF *point) {
  return new QPointF(self->mapToItem(item, *point));
}

//  QPointF QGraphicsItem::mapToParent(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem11mapToParentERK7QPointF(
    const QGraphicsItem *self,
    const QPointF *point) {
  return new QPointF(self->mapToParent(*point));
}

//  QPointF QGraphicsItem::mapToScene(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem10mapToSceneERK7QPointF(
    const QGraphicsItem *self,
    const QPointF *point) {
  return new QPointF(self->mapToScene(*point));
}

//  QPolygonF QGraphicsItem::mapToItem(const QGraphicsItem *item, const
//      QRectF &rect) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem9mapToItemEPKS_RK6QRectF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QRectF *rect) {
  return new QPolygonF(self->mapToItem(item, *rect));
}

//  QPolygonF QGraphicsItem::mapToParent(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem11mapToParentERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QPolygonF(self->mapToParent(*rect));
}

//  QPolygonF QGraphicsItem::mapToScene(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem10mapToSceneERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QPolygonF(self->mapToScene(*rect));
}

//  QRectF QGraphicsItem::mapRectToItem(const QGraphicsItem *item, const
//      QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem13mapRectToItemEPKS_RK6QRectF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QRectF *rect) {
  return new QRectF(self->mapRectToItem(item, *rect));
}

//  QRectF QGraphicsItem::mapRectToParent(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem15mapRectToParentERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QRectF(self->mapRectToParent(*rect));
}

//  QRectF QGraphicsItem::mapRectToScene(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem14mapRectToSceneERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QRectF(self->mapRectToScene(*rect));
}

//  QPolygonF QGraphicsItem::mapToItem(const QGraphicsItem *item, const
//      QPolygonF &polygon) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem9mapToItemEPKS_RK9QPolygonF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QPolygonF *polygon) {
  return new QPolygonF(self->mapToItem(item, *polygon));
}

//  QPolygonF QGraphicsItem::mapToParent(const QPolygonF &polygon) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem11mapToParentERK9QPolygonF(
    const QGraphicsItem *self,
    const QPolygonF *polygon) {
  return new QPolygonF(self->mapToParent(*polygon));
}

//  QPolygonF QGraphicsItem::mapToScene(const QPolygonF &polygon) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem10mapToSceneERK9QPolygonF(
    const QGraphicsItem *self,
    const QPolygonF *polygon) {
  return new QPolygonF(self->mapToScene(*polygon));
}

//  QPainterPath QGraphicsItem::mapToItem(const QGraphicsItem *item, const
//      QPainterPath &path) const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem9mapToItemEPKS_RK12QPainterPath(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QPainterPath *path) {
  return new QPainterPath(self->mapToItem(item, *path));
}

//  QPainterPath QGraphicsItem::mapToParent(const QPainterPath &path) const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem11mapToParentERK12QPainterPath(
    const QGraphicsItem *self,
    const QPainterPath *path) {
  return new QPainterPath(self->mapToParent(*path));
}

//  QPainterPath QGraphicsItem::mapToScene(const QPainterPath &path) const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem10mapToSceneERK12QPainterPath(
    const QGraphicsItem *self,
    const QPainterPath *path) {
  return new QPainterPath(self->mapToScene(*path));
}

//  QPointF QGraphicsItem::mapFromItem(const QGraphicsItem *item, const
//      QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem11mapFromItemEPKS_RK7QPointF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QPointF *point) {
  return new QPointF(self->mapFromItem(item, *point));
}

//  QPointF QGraphicsItem::mapFromParent(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem13mapFromParentERK7QPointF(
    const QGraphicsItem *self,
    const QPointF *point) {
  return new QPointF(self->mapFromParent(*point));
}

//  QPointF QGraphicsItem::mapFromScene(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem12mapFromSceneERK7QPointF(
    const QGraphicsItem *self,
    const QPointF *point) {
  return new QPointF(self->mapFromScene(*point));
}

//  QPolygonF QGraphicsItem::mapFromItem(const QGraphicsItem *item, const
//      QRectF &rect) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem11mapFromItemEPKS_RK6QRectF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QRectF *rect) {
  return new QPolygonF(self->mapFromItem(item, *rect));
}

//  QPolygonF QGraphicsItem::mapFromParent(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem13mapFromParentERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QPolygonF(self->mapFromParent(*rect));
}

//  QPolygonF QGraphicsItem::mapFromScene(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem12mapFromSceneERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QPolygonF(self->mapFromScene(*rect));
}

//  QRectF QGraphicsItem::mapRectFromItem(const QGraphicsItem *item, const
//      QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem15mapRectFromItemEPKS_RK6QRectF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QRectF *rect) {
  return new QRectF(self->mapRectFromItem(item, *rect));
}

//  QRectF QGraphicsItem::mapRectFromParent(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem17mapRectFromParentERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QRectF(self->mapRectFromParent(*rect));
}

//  QRectF QGraphicsItem::mapRectFromScene(const QRectF &rect) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem16mapRectFromSceneERK6QRectF(
    const QGraphicsItem *self,
    const QRectF *rect) {
  return new QRectF(self->mapRectFromScene(*rect));
}

//  QPolygonF QGraphicsItem::mapFromItem(const QGraphicsItem *item, const
//      QPolygonF &polygon) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem11mapFromItemEPKS_RK9QPolygonF(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QPolygonF *polygon) {
  return new QPolygonF(self->mapFromItem(item, *polygon));
}

//  QPolygonF QGraphicsItem::mapFromParent(const QPolygonF &polygon) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem13mapFromParentERK9QPolygonF(
    const QGraphicsItem *self,
    const QPolygonF *polygon) {
  return new QPolygonF(self->mapFromParent(*polygon));
}

//  QPolygonF QGraphicsItem::mapFromScene(const QPolygonF &polygon) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem12mapFromSceneERK9QPolygonF(
    const QGraphicsItem *self,
    const QPolygonF *polygon) {
  return new QPolygonF(self->mapFromScene(*polygon));
}

//  QPainterPath QGraphicsItem::mapFromItem(const QGraphicsItem *item, const
//      QPainterPath &path) const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem11mapFromItemEPKS_RK12QPainterPath(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    const QPainterPath *path) {
  return new QPainterPath(self->mapFromItem(item, *path));
}

//  QPainterPath QGraphicsItem::mapFromParent(const QPainterPath &path) const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem13mapFromParentERK12QPainterPath(
    const QGraphicsItem *self,
    const QPainterPath *path) {
  return new QPainterPath(self->mapFromParent(*path));
}

//  QPainterPath QGraphicsItem::mapFromScene(const QPainterPath &path) const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK13QGraphicsItem12mapFromSceneERK12QPainterPath(
    const QGraphicsItem *self,
    const QPainterPath *path) {
  return new QPainterPath(self->mapFromScene(*path));
}

//  QPointF QGraphicsItem::mapToItem(const QGraphicsItem *item, qreal x,
//      qreal y) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem9mapToItemEPKS_dd(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    qreal x,
    qreal y) {
  return new QPointF(self->mapToItem(item, x, y));
}

//  QPointF QGraphicsItem::mapToParent(qreal x, qreal y) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem11mapToParentEdd(
    const QGraphicsItem *self,
    qreal x,
    qreal y) {
  return new QPointF(self->mapToParent(x, y));
}

//  QPointF QGraphicsItem::mapToScene(qreal x, qreal y) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem10mapToSceneEdd(
    const QGraphicsItem *self,
    qreal x,
    qreal y) {
  return new QPointF(self->mapToScene(x, y));
}

//  QPolygonF QGraphicsItem::mapToItem(const QGraphicsItem *item, qreal x,
//      qreal y, qreal w, qreal h) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem9mapToItemEPKS_dddd(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QPolygonF(self->mapToItem(item, x, y, w, h));
}

//  QPolygonF QGraphicsItem::mapToParent(qreal x, qreal y, qreal w, qreal h)
//      const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem11mapToParentEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QPolygonF(self->mapToParent(x, y, w, h));
}

//  QPolygonF QGraphicsItem::mapToScene(qreal x, qreal y, qreal w, qreal h)
//      const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem10mapToSceneEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QPolygonF(self->mapToScene(x, y, w, h));
}

//  QRectF QGraphicsItem::mapRectToItem(const QGraphicsItem *item, qreal x,
//      qreal y, qreal w, qreal h) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem13mapRectToItemEPKS_dddd(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QRectF(self->mapRectToItem(item, x, y, w, h));
}

//  QRectF QGraphicsItem::mapRectToParent(qreal x, qreal y, qreal w, qreal h)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem15mapRectToParentEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QRectF(self->mapRectToParent(x, y, w, h));
}

//  QRectF QGraphicsItem::mapRectToScene(qreal x, qreal y, qreal w, qreal h)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem14mapRectToSceneEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QRectF(self->mapRectToScene(x, y, w, h));
}

//  QPointF QGraphicsItem::mapFromItem(const QGraphicsItem *item, qreal x,
//      qreal y) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem11mapFromItemEPKS_dd(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    qreal x,
    qreal y) {
  return new QPointF(self->mapFromItem(item, x, y));
}

//  QPointF QGraphicsItem::mapFromParent(qreal x, qreal y) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem13mapFromParentEdd(
    const QGraphicsItem *self,
    qreal x,
    qreal y) {
  return new QPointF(self->mapFromParent(x, y));
}

//  QPointF QGraphicsItem::mapFromScene(qreal x, qreal y) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGraphicsItem12mapFromSceneEdd(
    const QGraphicsItem *self,
    qreal x,
    qreal y) {
  return new QPointF(self->mapFromScene(x, y));
}

//  QPolygonF QGraphicsItem::mapFromItem(const QGraphicsItem *item, qreal x,
//      qreal y, qreal w, qreal h) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem11mapFromItemEPKS_dddd(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QPolygonF(self->mapFromItem(item, x, y, w, h));
}

//  QPolygonF QGraphicsItem::mapFromParent(qreal x, qreal y, qreal w, qreal
//      h) const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem13mapFromParentEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QPolygonF(self->mapFromParent(x, y, w, h));
}

//  QPolygonF QGraphicsItem::mapFromScene(qreal x, qreal y, qreal w, qreal h)
//      const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK13QGraphicsItem12mapFromSceneEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QPolygonF(self->mapFromScene(x, y, w, h));
}

//  QRectF QGraphicsItem::mapRectFromItem(const QGraphicsItem *item, qreal x,
//      qreal y, qreal w, qreal h) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem15mapRectFromItemEPKS_dddd(
    const QGraphicsItem *self,
    const QGraphicsItem *item,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QRectF(self->mapRectFromItem(item, x, y, w, h));
}

//  QRectF QGraphicsItem::mapRectFromParent(qreal x, qreal y, qreal w, qreal
//      h) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem17mapRectFromParentEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QRectF(self->mapRectFromParent(x, y, w, h));
}

//  QRectF QGraphicsItem::mapRectFromScene(qreal x, qreal y, qreal w, qreal
//      h) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK13QGraphicsItem16mapRectFromSceneEdddd(
    const QGraphicsItem *self,
    qreal x,
    qreal y,
    qreal w,
    qreal h) {
  return new QRectF(self->mapRectFromScene(x, y, w, h));
}

//  bool QGraphicsItem::isAncestorOf(const QGraphicsItem *child) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem12isAncestorOfEPKS_(
    const QGraphicsItem *self,
    const QGraphicsItem *child) {
  return self->isAncestorOf(child);
}

//  QGraphicsItem *QGraphicsItem::commonAncestorItem(const QGraphicsItem
//      *other) const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_ZNK13QGraphicsItem18commonAncestorItemEPKS_(
    const QGraphicsItem *self,
    const QGraphicsItem *other) {
  return self->commonAncestorItem(other);
}

//  bool QGraphicsItem::isUnderMouse() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem12isUnderMouseEv(const QGraphicsItem *self) {
  return self->isUnderMouse();
}

//  QVariant QGraphicsItem::data(int key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QGraphicsItem4dataEi(
    const QGraphicsItem *self,
    int key) {
  return new QVariant(self->data(key));
}

//  void QGraphicsItem::setData(int key, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem7setDataEiRK8QVariant(
    QGraphicsItem *self,
    int key,
    const QVariant *value) {
  self->setData(key, *value);
}

//  Qt::InputMethodHints QGraphicsItem::inputMethodHints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QGraphicsItem16inputMethodHintsEv(
    const QGraphicsItem *self) {
  return static_cast<int>(self->inputMethodHints().toInt());
}

//  void QGraphicsItem::setInputMethodHints(Qt::InputMethodHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem19setInputMethodHintsE6QFlagsIN2Qt15InputMethodHintEE(
    QGraphicsItem *self,
    int hints) {
  self->setInputMethodHints(QFlags<Qt::InputMethodHint>::fromInt(hints));
}

//  int QGraphicsItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QGraphicsItem4typeEv(const QGraphicsItem *self) {
  return self->type();
}

//  void QGraphicsItem::installSceneEventFilter(QGraphicsItem *filterItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem23installSceneEventFilterEPS_(
    QGraphicsItem *self,
    QGraphicsItem *filterItem) {
  self->installSceneEventFilter(filterItem);
}

//  void QGraphicsItem::removeSceneEventFilter(QGraphicsItem *filterItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem22removeSceneEventFilterEPS_(
    QGraphicsItem *self,
    QGraphicsItem *filterItem) {
  self->removeSceneEventFilter(filterItem);
}

//  void QGraphicsItem::updateMicroFocus()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem16updateMicroFocusEv(QGraphicsItem *self) {
  self->updateMicroFocus();
}

//  bool QGraphicsItem::sceneEventFilter(QGraphicsItem *watched, QEvent
//      *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent(
    QGraphicsItem *self,
    QGraphicsItem *watched,
    QEvent *event) {
  return self->sceneEventFilter(watched, event);
}

//  bool QGraphicsItem::sceneEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QGraphicsItem10sceneEventEP6QEvent(
    QGraphicsItem *self,
    QEvent *event) {
  return self->sceneEvent(event);
}

//  void QGraphicsItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent(
    QGraphicsItem *self,
    QGraphicsSceneContextMenuEvent *event) {
  self->contextMenuEvent(event);
}

//  void QGraphicsItem::dragEnterEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragEnterEvent(event);
}

//  void QGraphicsItem::dragLeaveEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragLeaveEvent(event);
}

//  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dragMoveEvent(event);
}

//  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  self->dropEvent(event);
}

//  void QGraphicsItem::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem12focusInEventEP11QFocusEvent(
    QGraphicsItem *self,
    QFocusEvent *event) {
  self->focusInEvent(event);
}

//  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent(
    QGraphicsItem *self,
    QFocusEvent *event) {
  self->focusOutEvent(event);
}

//  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    QGraphicsItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverEnterEvent(event);
}

//  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverMoveEvent(event);
}

//  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsItem *self,
    QGraphicsSceneHoverEvent *event) {
  self->hoverLeaveEvent(event);
}

//  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent(
    QGraphicsItem *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

//  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent(
    QGraphicsItem *self,
    QKeyEvent *event) {
  self->keyReleaseEvent(event);
}

//  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseMoveEvent(event);
}

//  void QGraphicsItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void QGraphicsItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent(
    QGraphicsItem *self,
    QGraphicsSceneWheelEvent *event) {
  self->wheelEvent(event);
}

//  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent(
    QGraphicsItem *self,
    QInputMethodEvent *event) {
  self->inputMethodEvent(event);
}

//  QVariant QGraphicsItem::inputMethodQuery(Qt::InputMethodQuery query)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QGraphicsItem *self,
    Qt::InputMethodQuery query) {
  return new QVariant(self->inputMethodQuery(query));
}

//  QVariant QGraphicsItem::itemChange(GraphicsItemChange change, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant(
    QGraphicsItem *self,
    QGraphicsItem::GraphicsItemChange change,
    const QVariant *value) {
  return new QVariant(self->itemChange(change, *value));
}

//  bool QGraphicsItem::supportsExtension(Extension extension) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE(
    const QGraphicsItem *self,
    QGraphicsItem::Extension extension) {
  return self->supportsExtension(extension);
}

//  void QGraphicsItem::setExtension(Extension extension, const QVariant
//      &variant)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant(
    QGraphicsItem *self,
    QGraphicsItem::Extension extension,
    const QVariant *variant) {
  self->setExtension(extension, *variant);
}

//  QVariant QGraphicsItem::extension(const QVariant &variant) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QGraphicsItem9extensionERK8QVariant(
    const QGraphicsItem *self,
    const QVariant *variant) {
  return new QVariant(self->extension(*variant));
}


//  void QGraphicsItem::addToIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem10addToIndexEv(QGraphicsItem *self) {
  self->addToIndex();
}

//  void QGraphicsItem::removeFromIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem15removeFromIndexEv(QGraphicsItem *self) {
  self->removeFromIndex();
}

//  void QGraphicsItem::prepareGeometryChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGraphicsItem21prepareGeometryChangeEv(QGraphicsItem *self) {
  self->prepareGeometryChange();
  cuteSaidWord(self);
}



//  a Python function taken by a CuteQGraphicsItem, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsItem(
    QGraphicsItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsItem *>(self)->take(key, call);
}

//  void QGraphicsItem::advance(int phase)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem7advanceEi(QGraphicsItem *self, int phase) {
  self->QGraphicsItem::advance(phase);
}

//  QPainterPath QGraphicsItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK13QGraphicsItem5shapeEv(
    const QGraphicsItem *self) {
  return new QPainterPath(self->QGraphicsItem::shape());
}

//  bool QGraphicsItem::contains(const QPointF &point) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QGraphicsItem8containsERK7QPointF(
    const QGraphicsItem *self,
    const QPointF *point) {
  return self->QGraphicsItem::contains(*point);
}

//  bool QGraphicsItem::collidesWithItem(const QGraphicsItem *other,
//      Qt::ItemSelectionMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE(
    const QGraphicsItem *self,
    const QGraphicsItem *other,
    Qt::ItemSelectionMode mode) {
  return self->QGraphicsItem::collidesWithItem(other, mode);
}

//  bool QGraphicsItem::collidesWithPath(const QPainterPath &path,
//      Qt::ItemSelectionMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE(
    const QGraphicsItem *self,
    const QPainterPath *path,
    Qt::ItemSelectionMode mode) {
  return self->QGraphicsItem::collidesWithPath(*path, mode);
}

//  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QGraphicsItem12isObscuredByEPKS_(
    const QGraphicsItem *self,
    const QGraphicsItem *item) {
  return self->QGraphicsItem::isObscuredBy(item);
}

//  QPainterPath QGraphicsItem::opaqueArea() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK13QGraphicsItem10opaqueAreaEv(
    const QGraphicsItem *self) {
  return new QPainterPath(self->QGraphicsItem::opaqueArea());
}

//  int QGraphicsItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QGraphicsItem4typeEv(const QGraphicsItem *self) {
  return self->QGraphicsItem::type();
}

//  bool QGraphicsItem::sceneEventFilter(QGraphicsItem *watched, QEvent
//      *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent(
    QGraphicsItem *self,
    QGraphicsItem *watched,
    QEvent *event) {
  return static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::sceneEventFilter(
      watched,
      event);
}

//  bool QGraphicsItem::sceneEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QGraphicsItem10sceneEventEP6QEvent(
    QGraphicsItem *self,
    QEvent *event) {
  return static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::sceneEvent(
      event);
}

//  void QGraphicsItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent(
    QGraphicsItem *self,
    QGraphicsSceneContextMenuEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::contextMenuEvent(
      event);
}

//  void QGraphicsItem::dragEnterEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::dragEnterEvent(
      event);
}

//  void QGraphicsItem::dragLeaveEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::dragLeaveEvent(
      event);
}

//  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::dragMoveEvent(
      event);
}

//  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent(
    QGraphicsItem *self,
    QGraphicsSceneDragDropEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::dropEvent(event);
}

//  void QGraphicsItem::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem12focusInEventEP11QFocusEvent(
    QGraphicsItem *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::focusInEvent(
      event);
}

//  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent(
    QGraphicsItem *self,
    QFocusEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::focusOutEvent(
      event);
}

//  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem15hoverEnterEventEP24QGraphicsSceneHoverEvent(
    QGraphicsItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::hoverEnterEvent(
      event);
}

//  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem14hoverMoveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::hoverMoveEvent(
      event);
}

//  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem15hoverLeaveEventEP24QGraphicsSceneHoverEvent(
    QGraphicsItem *self,
    QGraphicsSceneHoverEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::hoverLeaveEvent(
      event);
}

//  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent(
    QGraphicsItem *self,
    QKeyEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::keyPressEvent(
      event);
}

//  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent(
    QGraphicsItem *self,
    QKeyEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::keyReleaseEvent(
      event);
}

//  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::mousePressEvent(
      event);
}

//  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::mouseMoveEvent(
      event);
}

//  void QGraphicsItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::mouseReleaseEvent(
      event);
}

//  void QGraphicsItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent(
    QGraphicsItem *self,
    QGraphicsSceneMouseEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::mouseDoubleClickEvent(
      event);
}

//  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent(
    QGraphicsItem *self,
    QGraphicsSceneWheelEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::wheelEvent(event);
}

//  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent(
    QGraphicsItem *self,
    QInputMethodEvent *event) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::inputMethodEvent(
      event);
}

//  QVariant QGraphicsItem::inputMethodQuery(Qt::InputMethodQuery query)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QGraphicsItem *self,
    Qt::InputMethodQuery query) {
  return new QVariant(
      static_cast<const OwnQGraphicsItem *>(self)->OwnQGraphicsItem::inputMethodQuery(
          query));
}

//  QVariant QGraphicsItem::itemChange(GraphicsItemChange change, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant(
    QGraphicsItem *self,
    QGraphicsItem::GraphicsItemChange change,
    const QVariant *value) {
  return new QVariant(
      static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::itemChange(
          change,
          *value));
}

//  QVariant QGraphicsItem::extension(const QVariant &variant) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK13QGraphicsItem9extensionERK8QVariant(
    const QGraphicsItem *self,
    const QVariant *variant) {
  return new QVariant(
      static_cast<const OwnQGraphicsItem *>(self)->OwnQGraphicsItem::extension(
          *variant));
}

//  QList<QGraphicsItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_list_make_QGraphicsItem_ptr() {
  return new QList<QGraphicsItem *>();
}

//  void QList<QGraphicsItem *>::append(const QGraphicsItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGraphicsItem_ptr(
    QList<QGraphicsItem *> *self,
    QGraphicsItem *element) {
  self->append(element);
}

//  qsizetype QList<QGraphicsItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGraphicsItem_ptr(
    const QList<QGraphicsItem *> *self) {
  return self->size();
}

//  const QGraphicsItem * &QList<QGraphicsItem *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_list_at_QGraphicsItem_ptr(
    const QList<QGraphicsItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QGraphicsItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGraphicsItem_ptr(QList<QGraphicsItem *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by hand on 2026-11-30: the rituals of QMap<int, QGraphicsItem *>,
//  which the cute class calls; written as the generator writes those of
//  other maps.
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QGraphicsItem *>: QMap<int, QGraphicsItem *>()
extern "C" Q_DECL_EXPORT
QMap<int, QGraphicsItem *> *ritual_map_make_QMap_int_QGraphicsItem_ptr() {
  return new QMap<int, QGraphicsItem *>();
}

//  QMap<int, QGraphicsItem *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QGraphicsItem_ptr(
    QMap<int, QGraphicsItem *> *self,
    int key,
    QGraphicsItem *value) {
  self->insert(key, value);
}

//  QMap<int, QGraphicsItem *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QGraphicsItem_ptr(
    const QMap<int, QGraphicsItem *> *self) {
  return self->size();
}

//  QMap<int, QGraphicsItem *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QGraphicsItem_ptr(
    const QMap<int, QGraphicsItem *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QGraphicsItem *>: the value at a place
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_map_value_QMap_int_QGraphicsItem_ptr(
    const QMap<int, QGraphicsItem *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<int, QGraphicsItem *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QGraphicsItem_ptr(
    const QMap<int, QGraphicsItem *> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QGraphicsItem *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_map_get_QMap_int_QGraphicsItem_ptr(
    const QMap<int, QGraphicsItem *> *self,
    int key) {
  return self->value(key);
}

//  QMap<int, QGraphicsItem *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QGraphicsItem_ptr(QMap<int, QGraphicsItem *> *self) {
  delete self;
}
#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  bool QGraphicsItem::supportsExtension(Extension extension) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE(
    const QGraphicsItem *self,
    QGraphicsItem::Extension extension) {
  return static_cast<const OwnQGraphicsItem *>(self)->OwnQGraphicsItem::supportsExtension(
      extension);
}

//  void QGraphicsItem::setExtension(Extension extension, const QVariant
//      &variant)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant(
    QGraphicsItem *self,
    QGraphicsItem::Extension extension,
    const QVariant *variant) {
  static_cast<OwnQGraphicsItem *>(self)->OwnQGraphicsItem::setExtension(
      extension,
      *variant);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QSet<QGraphicsItem *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QGraphicsItem *> *ritual_qset_make_QGraphicsItem_ptr() {
  return new QSet<QGraphicsItem *>();
}

//  void QSet<QGraphicsItem *>::insert(const QGraphicsItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QGraphicsItem_ptr(
    QSet<QGraphicsItem *> *self,
    QGraphicsItem *element) {
  self->insert(element);
}

//  qsizetype QSet<QGraphicsItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QGraphicsItem_ptr(
    const QSet<QGraphicsItem *> *self) {
  return self->size();
}

//  const QGraphicsItem * &QSet<QGraphicsItem *>::const_iterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_qset_at_QGraphicsItem_ptr(
    const QSet<QGraphicsItem *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QGraphicsItem *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QGraphicsItem_ptr(QSet<QGraphicsItem *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qhash.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QList<QList<QGraphicsItem *>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QGraphicsItem *>> *ritual_list_make_QList_QGraphicsItem_ptr() {
  return new QList<QList<QGraphicsItem *>>();
}

//  void QList<QList<QGraphicsItem *>>::append(const QList<QGraphicsItem *>
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QGraphicsItem_ptr(
    QList<QList<QGraphicsItem *>> *self,
    const QList<QGraphicsItem *> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QGraphicsItem *>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QGraphicsItem_ptr(
    const QList<QList<QGraphicsItem *>> *self) {
  return self->size();
}

//  const QList<QGraphicsItem *> &QList<QList<QGraphicsItem *>>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QList<QGraphicsItem *> *ritual_list_at_QList_QGraphicsItem_ptr(
    const QList<QList<QGraphicsItem *>> *self,
    long long index) {
  return new QList<QGraphicsItem *>(self->at(index));
}

//  QList<QList<QGraphicsItem *>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QGraphicsItem_ptr(
    QList<QList<QGraphicsItem *>> *self) {
  delete self;
}

//  QHash<QGraphicsItem *, QPointF>: QHash<QGraphicsItem *, QPointF>()
extern "C" Q_DECL_EXPORT
QHash<QGraphicsItem *, QPointF> *ritual_map_make_QHash_QGraphicsItem_ptr_QPointF() {
  return new QHash<QGraphicsItem *, QPointF>();
}

//  QHash<QGraphicsItem *, QPointF>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QGraphicsItem_ptr_QPointF(
    QHash<QGraphicsItem *, QPointF> *self,
    QGraphicsItem *key,
    const QPointF *value) {
  self->insert(key, *value);
}

//  QHash<QGraphicsItem *, QPointF>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QGraphicsItem_ptr_QPointF(
    const QHash<QGraphicsItem *, QPointF> *self) {
  return self->size();
}

//  QHash<QGraphicsItem *, QPointF>: the key at a place
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_map_key_QHash_QGraphicsItem_ptr_QPointF(
    const QHash<QGraphicsItem *, QPointF> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QGraphicsItem *, QPointF>: the value at a place
extern "C" Q_DECL_EXPORT
QPointF *ritual_map_value_QHash_QGraphicsItem_ptr_QPointF(
    const QHash<QGraphicsItem *, QPointF> *self,
    long long index) {
  return new QPointF(*std::next(self->constBegin(), index));
}

//  QHash<QGraphicsItem *, QPointF>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QGraphicsItem_ptr_QPointF(
    const QHash<QGraphicsItem *, QPointF> *self,
    QGraphicsItem *key) {
  return self->contains(key);
}

//  QHash<QGraphicsItem *, QPointF>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_map_get_QHash_QGraphicsItem_ptr_QPointF(
    const QHash<QGraphicsItem *, QPointF> *self,
    QGraphicsItem *key) {
  return new QPointF(self->value(key));
}

//  QHash<QGraphicsItem *, QPointF>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QGraphicsItem_ptr_QPointF(
    QHash<QGraphicsItem *, QPointF> *self) {
  delete self;
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: QMultiMap<QGraphicsItem *,
//      QGraphicsItem *>()
extern "C" Q_DECL_EXPORT
QMultiMap<QGraphicsItem *, QGraphicsItem *> *ritual_map_make_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr() {
  return new QMultiMap<QGraphicsItem *, QGraphicsItem *>();
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: insert(const Key &key, const
//      T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr(
    QMultiMap<QGraphicsItem *, QGraphicsItem *> *self,
    QGraphicsItem *key,
    QGraphicsItem *value) {
  self->insert(key, value);
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr(
    const QMultiMap<QGraphicsItem *, QGraphicsItem *> *self) {
  return self->size();
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: the key at a place
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_map_key_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr(
    const QMultiMap<QGraphicsItem *, QGraphicsItem *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: the value at a place
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_map_value_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr(
    const QMultiMap<QGraphicsItem *, QGraphicsItem *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr(
    const QMultiMap<QGraphicsItem *, QGraphicsItem *> *self,
    QGraphicsItem *key) {
  return self->contains(key);
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QGraphicsItem *ritual_map_get_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr(
    const QMultiMap<QGraphicsItem *, QGraphicsItem *> *self,
    QGraphicsItem *key) {
  return self->value(key);
}

//  QMultiMap<QGraphicsItem *, QGraphicsItem *>: ~QMultiMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr(
    QMultiMap<QGraphicsItem *, QGraphicsItem *> *self) {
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

//  the QMetaType of QGraphicsItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsItem() {
  return new QMetaType(QMetaType::fromType<QGraphicsItem>());
}

//  the QMetaType of QList<QGraphicsItem *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGraphicsItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QGraphicsItem *>>());
}

//  the QMetaSequence of QList<QGraphicsItem *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGraphicsItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGraphicsItem *>>());
}

//  the QMetaType of QSet<QGraphicsItem *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QGraphicsItem_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QGraphicsItem *>>());
}

//  the QMetaSequence of QSet<QGraphicsItem *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QGraphicsItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QGraphicsItem *>>());
}

//  the QMetaAssociation of QSet<QGraphicsItem *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QGraphicsItem_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QGraphicsItem *>>());
}

//  the QMetaType of QList<QList<QGraphicsItem *>>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QGraphicsItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QList<QGraphicsItem *>>>());
}

//  the QMetaSequence of QList<QList<QGraphicsItem *>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QGraphicsItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QGraphicsItem *>>>());
}

//  the QMetaType of QHash<QGraphicsItem *, QPointF>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QGraphicsItem_ptr_QPointF() {
  return new QMetaType(QMetaType::fromType<QHash<QGraphicsItem *, QPointF>>());
}

//  the QMetaAssociation of QHash<QGraphicsItem *, QPointF>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QGraphicsItem_ptr_QPointF() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QGraphicsItem *, QPointF>>());
}

//  the QMetaType of QMultiMap<QGraphicsItem *, QGraphicsItem *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr() {
  return new QMetaType(QMetaType::fromType<QMultiMap<QGraphicsItem *, QGraphicsItem *>>());
}

//  the QMetaAssociation of QMultiMap<QGraphicsItem *, QGraphicsItem *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiMap_QGraphicsItem_ptr_QGraphicsItem_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiMap<QGraphicsItem *, QGraphicsItem *>>());
}

//  the QMetaType of QMap<int, QGraphicsItem *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QGraphicsItem_ptr() {
  return new QMetaType(QMetaType::fromType<QMap<int, QGraphicsItem *>>());
}

//  the QMetaAssociation of QMap<int, QGraphicsItem *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QGraphicsItem_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QGraphicsItem *>>());
}

//  the QMetaType of QGraphicsItem::GraphicsItemFlags,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsItem_GraphicsItemFlag() {
  return new QMetaType(QMetaType::fromType<QGraphicsItem::GraphicsItemFlags>());
}

//  the QMetaType of QGraphicsItem::GraphicsItemChange,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsItem_GraphicsItemChange() {
  return new QMetaType(QMetaType::fromType<QGraphicsItem::GraphicsItemChange>());
}

//  An address of a QGraphicsItem and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQGraphicsItem {
  QGraphicsItem *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQGraphicsItem &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QGraphicsItem() {
  return new QMetaType(QMetaType::fromType<CuteSaidQGraphicsItem>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
