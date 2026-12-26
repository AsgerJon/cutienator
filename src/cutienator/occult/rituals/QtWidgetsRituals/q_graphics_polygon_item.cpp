//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicsitem.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteBounds', 'cuteSceneChanged', 'CuteQGraphicsPolygonItem', written by
//  hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicsitem.h>
#include <QtGui/qpolygon.h>
#include <QtCore/qrect.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Only a class built on QGraphicsPolygonItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGraphicsPolygonItem : QGraphicsPolygonItem {
  using QGraphicsPolygonItem::supportsExtension;
  using QGraphicsPolygonItem::setExtension;
  using QGraphicsPolygonItem::extension;
};

//  A QGraphicsPolygonItem that Python can take functions over in. Every QGraphicsPolygonItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef const QRectF * (*CuteQGraphicsPolygonItemCall0)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsPolygonItemCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsPolygonItemCall2)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall3)(const void *, QPainter *, const QStyleOptionGraphicsItem *, QWidget *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsPolygonItemCall4)(const void *, const QGraphicsItem *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QPainterPath * (*CuteQGraphicsPolygonItemCall5)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsPolygonItemCall6)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsPolygonItemCall7)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall8)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsPolygonItemCall9)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall10)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsPolygonItemCall11)(const void *, const QGraphicsItem *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsPolygonItemCall12)(const void *, const QPainterPath *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsPolygonItemCall13)(const void *, QGraphicsItem *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsPolygonItemCall14)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall15)(const void *, QGraphicsSceneContextMenuEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall16)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall17)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall18)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall19)(const void *, QGraphicsSceneDragDropEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall20)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall21)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall22)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall23)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall24)(const void *, QGraphicsSceneHoverEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall25)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall26)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall27)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall28)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall29)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall30)(const void *, QGraphicsSceneMouseEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall31)(const void *, QGraphicsSceneWheelEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsPolygonItemCall32)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsPolygonItemCall33)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QVariant * (*CuteQGraphicsPolygonItemCall34)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(graphicsview)
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtWidgets(const void *object);
#if QT_CONFIG(graphicsview)
//  By hand on 2026-12-24 (the ledger's P281); see cute_scene_index.cpp.
QRectF cuteBounds(const QGraphicsItem *item, const QRectF &now,
                  const QRectF &base);
void cuteSceneChanged(const QGraphicsItem *item);
#endif  // QT_CONFIG(graphicsview)
class CuteQGraphicsPolygonItem : public QGraphicsPolygonItem {
public:
  using QGraphicsPolygonItem::QGraphicsPolygonItem;
  void *taken[35] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQGraphicsPolygonItem() override { cuteEndOfQtWidgets(this); }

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
    if (!std::strcmp(key, "_ZNK13QGraphicsItem17supportsExtensionENS_9ExtensionE")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12setExtensionENS_9ExtensionERK8QVariant")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem9extensionERK8QVariant")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem7advanceEi")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithItemEPKS_N2Qt17ItemSelectionModeE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16collidesWithPathERK12QPainterPathN2Qt17ItemSelectionModeE")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16sceneEventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10sceneEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16contextMenuEventEP30QGraphicsSceneContextMenuEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragEnterEventEP27QGraphicsSceneDragDropEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14dragLeaveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13dragMoveEventEP27QGraphicsSceneDragDropEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem9dropEventEP27QGraphicsSceneDragDropEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem12focusInEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem13focusOutEventEP11QFocusEvent")) {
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
    if (!std::strcmp(key, "_ZN13QGraphicsItem13keyPressEventEP9QKeyEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15keyReleaseEventEP9QKeyEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem15mousePressEventEP24QGraphicsSceneMouseEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem14mouseMoveEventEP24QGraphicsSceneMouseEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem17mouseReleaseEventEP24QGraphicsSceneMouseEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem21mouseDoubleClickEventEP24QGraphicsSceneMouseEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10wheelEventEP24QGraphicsSceneWheelEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK13QGraphicsItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN13QGraphicsItem10itemChangeENS_18GraphicsItemChangeERK8QVariant")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  QRectF QGraphicsPolygonItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall0 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall0>(taken[0]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        //  A copy: what Qt asks below may be the program's as well, and its
        //  answer takes the place of this one. By hand on 2026-12-26 (the
        //  ledger's P334).
        const QRectF cuteOne = *cuteGiven;
        return cuteBounds(
            this, cuteOne, QGraphicsPolygonItem::boundingRect());
      }
    }
    return QGraphicsPolygonItem::boundingRect();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsPolygonItem::shape() const
  QPainterPath shape() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall1 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall1>(taken[1]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsPolygonItem::shape();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsPolygonItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall2 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsPolygonItem::contains(point);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsPolygonItem::paint(QPainter *painter, const
  //      QStyleOptionGraphicsItem *option, QWidget *widget)
  void paint(
      QPainter *painter,
      const QStyleOptionGraphicsItem *option,
      QWidget *widget) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall3 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall3>(taken[3]);
      cuteCall(this, painter, option, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsPolygonItem::paint(painter, option, widget);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsPolygonItem::isObscuredBy(const QGraphicsItem *item)
  //      const
  bool isObscuredBy(const QGraphicsItem *item) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall4 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsPolygonItem::isObscuredBy(item);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QPainterPath QGraphicsPolygonItem::opaqueArea() const
  QPainterPath opaqueArea() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall5 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall5>(taken[5]);
      const QPainterPath * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsPolygonItem::opaqueArea();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsPolygonItem::type() const
  int type() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall6 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsPolygonItem::type();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsPolygonItem::supportsExtension(Extension extension)
  //      const
  bool supportsExtension(QGraphicsItem::Extension extension) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall7 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, static_cast<int>(extension), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsPolygonItem::supportsExtension(extension);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsPolygonItem::setExtension(Extension extension, const
  //      QVariant &variant)
  void setExtension(
      QGraphicsItem::Extension extension,
      const QVariant &variant) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall8 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall8>(taken[8]);
      cuteCall(this, static_cast<int>(extension), &variant, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsPolygonItem::setExtension(extension, variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QVariant QGraphicsPolygonItem::extension(const QVariant &variant)
  //      const
  QVariant extension(const QVariant &variant) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall9 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall9>(taken[9]);
      const QVariant * cuteGiven = cuteCall(this, &variant, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsPolygonItem::extension(variant);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::advance(int phase)
  void advance(int phase) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall10 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall11 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall12 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall13 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsItem::sceneEventFilter(watched, event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsItem::sceneEvent(QEvent *event)
  bool sceneEvent(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall14 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall14>(taken[14]);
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
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall15 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall16 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall17 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
  void dragMoveEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall18 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
  void dropEvent(QGraphicsSceneDragDropEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall19 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::dropEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall20 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusInEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall21 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::focusOutEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
  void hoverEnterEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall22 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
  void hoverMoveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall23 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
  void hoverLeaveEvent(QGraphicsSceneHoverEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall24 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall25 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall26 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
  void mousePressEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall27 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
  void mouseMoveEvent(QGraphicsSceneMouseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall28 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall29 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall30 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
  void wheelEvent(QGraphicsSceneWheelEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall31 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall32 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall33 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall33>(taken[33]);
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
    if (change == ItemSceneHasChanged) cuteSceneChanged(this);
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQGraphicsPolygonItemCall34 cuteCall = reinterpret_cast<CuteQGraphicsPolygonItemCall34>(taken[34]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGraphicsItem::itemChange(change, value);
  }
#endif  // QT_CONFIG(graphicsview)
};

//  QGraphicsPolygonItem::QGraphicsPolygonItem(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
QGraphicsPolygonItem *ritual_ZN20QGraphicsPolygonItemC1EP13QGraphicsItem(
    QGraphicsItem *parent) {
  return new CuteQGraphicsPolygonItem(parent);
}

//  QGraphicsPolygonItem::QGraphicsPolygonItem(const QPolygonF &polygon,
//      QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
QGraphicsPolygonItem *ritual_ZN20QGraphicsPolygonItemC1ERK9QPolygonFP13QGraphicsItem(
    const QPolygonF *polygon,
    QGraphicsItem *parent) {
  return new CuteQGraphicsPolygonItem(*polygon, parent);
}

//  QGraphicsPolygonItem::~QGraphicsPolygonItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsPolygonItemD1Ev(QGraphicsPolygonItem *self) {
  delete self;
}

//  QPolygonF QGraphicsPolygonItem::polygon() const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK20QGraphicsPolygonItem7polygonEv(
    const QGraphicsPolygonItem *self) {
  return new QPolygonF(self->polygon());
}

//  void QGraphicsPolygonItem::setPolygon(const QPolygonF &polygon)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsPolygonItem10setPolygonERK9QPolygonF(
    QGraphicsPolygonItem *self,
    const QPolygonF *polygon) {
  self->setPolygon(*polygon);
}

//  Qt::FillRule QGraphicsPolygonItem::fillRule() const
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_ZNK20QGraphicsPolygonItem8fillRuleEv(
    const QGraphicsPolygonItem *self) {
  return self->fillRule();
}

//  void QGraphicsPolygonItem::setFillRule(Qt::FillRule rule)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsPolygonItem11setFillRuleEN2Qt8FillRuleE(
    QGraphicsPolygonItem *self,
    Qt::FillRule rule) {
  self->setFillRule(rule);
}

//  QRectF QGraphicsPolygonItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK20QGraphicsPolygonItem12boundingRectEv(
    const QGraphicsPolygonItem *self) {
  return new QRectF(self->boundingRect());
}

//  QPainterPath QGraphicsPolygonItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK20QGraphicsPolygonItem5shapeEv(
    const QGraphicsPolygonItem *self) {
  return new QPainterPath(self->shape());
}

//  bool QGraphicsPolygonItem::contains(const QPointF &point) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGraphicsPolygonItem8containsERK7QPointF(
    const QGraphicsPolygonItem *self,
    const QPointF *point) {
  return self->contains(*point);
}

//  void QGraphicsPolygonItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsPolygonItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsPolygonItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->paint(painter, option, widget);
}

//  bool QGraphicsPolygonItem::isObscuredBy(const QGraphicsItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGraphicsPolygonItem12isObscuredByEPK13QGraphicsItem(
    const QGraphicsPolygonItem *self,
    const QGraphicsItem *item) {
  return self->isObscuredBy(item);
}

//  QPainterPath QGraphicsPolygonItem::opaqueArea() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_ZNK20QGraphicsPolygonItem10opaqueAreaEv(
    const QGraphicsPolygonItem *self) {
  return new QPainterPath(self->opaqueArea());
}

//  int QGraphicsPolygonItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QGraphicsPolygonItem4typeEv(
    const QGraphicsPolygonItem *self) {
  return self->type();
}

//  bool QGraphicsPolygonItem::supportsExtension(Extension extension) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGraphicsPolygonItem17supportsExtensionEN13QGraphicsItem9ExtensionE(
    const QGraphicsPolygonItem *self,
    QGraphicsItem::Extension extension) {
  return self->supportsExtension(extension);
}

//  void QGraphicsPolygonItem::setExtension(Extension extension, const
//      QVariant &variant)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsPolygonItem12setExtensionEN13QGraphicsItem9ExtensionERK8QVariant(
    QGraphicsPolygonItem *self,
    QGraphicsItem::Extension extension,
    const QVariant *variant) {
  self->setExtension(extension, *variant);
}

//  QVariant QGraphicsPolygonItem::extension(const QVariant &variant) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QGraphicsPolygonItem9extensionERK8QVariant(
    const QGraphicsPolygonItem *self,
    const QVariant *variant) {
  return new QVariant(self->extension(*variant));
}

//  a Python function taken by a CuteQGraphicsPolygonItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsPolygonItem(
    QGraphicsPolygonItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsPolygonItem *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsPolygonItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsPolygonItem() {
  return new QMetaType(QMetaType::fromType<QGraphicsPolygonItem>());
}

//  QRectF QGraphicsPolygonItem::boundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK20QGraphicsPolygonItem12boundingRectEv(
    const QGraphicsPolygonItem *self) {
  return new QRectF(self->QGraphicsPolygonItem::boundingRect());
}

//  QPainterPath QGraphicsPolygonItem::shape() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK20QGraphicsPolygonItem5shapeEv(
    const QGraphicsPolygonItem *self) {
  return new QPainterPath(self->QGraphicsPolygonItem::shape());
}

//  bool QGraphicsPolygonItem::contains(const QPointF &point) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QGraphicsPolygonItem8containsERK7QPointF(
    const QGraphicsPolygonItem *self,
    const QPointF *point) {
  return self->QGraphicsPolygonItem::contains(*point);
}

//  void QGraphicsPolygonItem::paint(QPainter *painter, const
//      QStyleOptionGraphicsItem *option, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsPolygonItem5paintEP8QPainterPK24QStyleOptionGraphicsItemP7QWidget(
    QGraphicsPolygonItem *self,
    QPainter *painter,
    const QStyleOptionGraphicsItem *option,
    QWidget *widget) {
  self->QGraphicsPolygonItem::paint(painter, option, widget);
}

//  bool QGraphicsPolygonItem::isObscuredBy(const QGraphicsItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QGraphicsPolygonItem12isObscuredByEPK13QGraphicsItem(
    const QGraphicsPolygonItem *self,
    const QGraphicsItem *item) {
  return self->QGraphicsPolygonItem::isObscuredBy(item);
}

//  QPainterPath QGraphicsPolygonItem::opaqueArea() const
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_own_ZNK20QGraphicsPolygonItem10opaqueAreaEv(
    const QGraphicsPolygonItem *self) {
  return new QPainterPath(self->QGraphicsPolygonItem::opaqueArea());
}

//  int QGraphicsPolygonItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QGraphicsPolygonItem4typeEv(
    const QGraphicsPolygonItem *self) {
  return self->QGraphicsPolygonItem::type();
}

//  bool QGraphicsPolygonItem::supportsExtension(Extension extension) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QGraphicsPolygonItem17supportsExtensionEN13QGraphicsItem9ExtensionE(
    const QGraphicsPolygonItem *self,
    QGraphicsItem::Extension extension) {
  return static_cast<const OwnQGraphicsPolygonItem *>(self)->OwnQGraphicsPolygonItem::supportsExtension(
      extension);
}

//  void QGraphicsPolygonItem::setExtension(Extension extension, const
//      QVariant &variant)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QGraphicsPolygonItem12setExtensionEN13QGraphicsItem9ExtensionERK8QVariant(
    QGraphicsPolygonItem *self,
    QGraphicsItem::Extension extension,
    const QVariant *variant) {
  static_cast<OwnQGraphicsPolygonItem *>(self)->OwnQGraphicsPolygonItem::setExtension(
      extension,
      *variant);
}

//  QVariant QGraphicsPolygonItem::extension(const QVariant &variant) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK20QGraphicsPolygonItem9extensionERK8QVariant(
    const QGraphicsPolygonItem *self,
    const QVariant *variant) {
  return new QVariant(
      static_cast<const OwnQGraphicsPolygonItem *>(self)->OwnQGraphicsPolygonItem::extension(
          *variant));
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
