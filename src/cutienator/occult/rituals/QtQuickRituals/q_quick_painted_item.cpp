//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickpainteditem.h, Qt 6.12.0. Edited by hand on 2026-12-16 (the
//  ledger's P128): the Cute++ class answers for the properties of a class of
//  Python and for what QML adds to one object, and
//  'ritual_cute_placed_size_QQuickPaintedItem' and
//  'ritual_cute_place_QQuickPaintedItem' added, for a class of Python that
//  is a type of QML. Kept as it is when RitualGenerator writes the file
//  again.
#include <QtGui/qtguiglobal.h>
#include <QtQml/qqml.h>
#include <new>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickpainteditem.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qcolor.h>
#include <QtQuick/qquickitem.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickPaintedItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickPaintedItem : QQuickPaintedItem {
  using QQuickPaintedItem::updatePaintNode;
  using QQuickPaintedItem::releaseResources;
  using QQuickPaintedItem::itemChange;
};

//  A QQuickPaintedItem that Python can take functions over in. Every QQuickPaintedItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickPaintedItemCall0)(const void *, QPainter *, int *);
typedef bool (*CuteQQuickPaintedItemCall1)(const void *, int *);
typedef void * (*CuteQQuickPaintedItemCall2)(const void *, int *);
typedef void * (*CuteQQuickPaintedItemCall3)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef void (*CuteQQuickPaintedItemCall4)(const void *, int *);
typedef void (*CuteQQuickPaintedItemCall5)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef const QRectF * (*CuteQQuickPaintedItemCall6)(const void *, int *);
typedef const QRectF * (*CuteQQuickPaintedItemCall7)(const void *, int *);
typedef bool (*CuteQQuickPaintedItemCall8)(const void *, const QPointF *, int *);
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQQuickPaintedItemCall9)(const void *, int, int *);
#endif  // QT_CONFIG(im)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPaintedItemCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPaintedItemCall11)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQQuickPaintedItemCall12)(const void *, int *);
typedef void (*CuteQQuickPaintedItemCall13)(const void *, int *);
typedef void (*CuteQQuickPaintedItemCall14)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall15)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(im)
typedef void (*CuteQQuickPaintedItemCall16)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQQuickPaintedItemCall17)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall18)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall23)(const void *, int *);
typedef void (*CuteQQuickPaintedItemCall24)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQQuickPaintedItemCall25)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQQuickPaintedItemCall26)(const void *, QTouchEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall27)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall28)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall29)(const void *, QHoverEvent *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickPaintedItemCall30)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickPaintedItemCall31)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickPaintedItemCall32)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickPaintedItemCall33)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQQuickPaintedItemCall34)(const void *, QQuickItem *, QEvent *, int *);
typedef void (*CuteQQuickPaintedItemCall35)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPaintedItemCall36)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPaintedItemCall37)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPaintedItemCall38)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPaintedItemCall39)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPaintedItemCall40)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPaintedItemCall41)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickPaintedItem : public QQuickPaintedItem {
public:
  using QQuickPaintedItem::QQuickPaintedItem;
  void *taken[42] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQuickPaintedItem5paintEP8QPainter")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[8] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13keyPressEventEP9QKeyEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15keyReleaseEventEP9QKeyEvent")) {
      taken[15] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem12focusInEventEP11QFocusEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13focusOutEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15mousePressEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14mouseMoveEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem17mouseReleaseEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16mouseUngrabEventEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16touchUngrabEventEv")) {
      taken[24] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10wheelEventEP11QWheelEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10touchEventEP11QTouchEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverEnterEventEP11QHoverEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14hoverMoveEventEP11QHoverEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverLeaveEventEP11QHoverEvent")) {
      taken[29] = call;
      return true;
    }
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragEnterEventEP15QDragEnterEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem13dragMoveEventEP14QDragMoveEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem9dropEventEP10QDropEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem21childMouseEventFilterEPS_P6QEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12updatePolishEv")) {
      taken[35] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuickPaintedItem::paint(QPainter *painter)
  void paint(QPainter *painter) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall0 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall0>(taken[0]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QQuickPaintedItem::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall1 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickPaintedItem::isTextureProvider();
  }

  //  QSGTextureProvider *QQuickPaintedItem::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall2 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTextureProvider *>(cuteGiven);
    }
    return QQuickPaintedItem::textureProvider();
  }

  //  QSGNode *QQuickPaintedItem::updatePaintNode(QSGNode *a0,
  //      UpdatePaintNodeData *a1)
  QSGNode *updatePaintNode(
      QSGNode *a0,
      QQuickItem::UpdatePaintNodeData *a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall3 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return static_cast<QSGNode *>(cuteGiven);
    }
    return QQuickPaintedItem::updatePaintNode(a0, a1);
  }

  //  void QQuickPaintedItem::releaseResources()
  void releaseResources() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall4 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPaintedItem::releaseResources();
  }

  //  void QQuickPaintedItem::itemChange(ItemChange a0, const
  //      ItemChangeData &a1)
  void itemChange(
      QQuickItem::ItemChange a0,
      const QQuickItem::ItemChangeData &a1) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall5 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall5>(taken[5]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPaintedItem::itemChange(a0, a1);
  }

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall6 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall6>(taken[6]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall7 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall7>(taken[7]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::clipRect();
  }

  //  bool QQuickItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall8 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::contains(point);
  }

#if QT_CONFIG(im)
  //  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall9 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall9>(taken[9]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickItem::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall10 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickItem::geometryChange(const QRectF &newGeometry, const
  //      QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall11 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall11>(taken[11]);
      cuteCall(this, &newGeometry, &oldGeometry, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::geometryChange(newGeometry, oldGeometry);
  }

  //  void QQuickItem::classBegin()
  void classBegin() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall12 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::classBegin();
  }

  //  void QQuickItem::componentComplete()
  void componentComplete() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall13 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::componentComplete();
  }

  //  void QQuickItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall14 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyPressEvent(event);
  }

  //  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall15 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyReleaseEvent(event);
  }

#if QT_CONFIG(im)
  //  void QQuickItem::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall16 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall17 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall18 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall19 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mousePressEvent(event);
  }

  //  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall20 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseMoveEvent(event);
  }

  //  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall21 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseReleaseEvent(event);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall22 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall23 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall23>(taken[23]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

  //  void QQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall24 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall24>(taken[24]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchUngrabEvent();
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickItem::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall25 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QQuickItem::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall26 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchEvent(event);
  }

  //  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall27 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverEnterEvent(event);
  }

  //  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall28 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverMoveEvent(event);
  }

  //  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall29 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverLeaveEvent(event);
  }

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall30 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall30>(taken[30]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragMoveEvent(QDragMoveEvent *a0)
  void dragMoveEvent(QDragMoveEvent *a0) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall31 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall31>(taken[31]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragMoveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragLeaveEvent(QDragLeaveEvent *a0)
  void dragLeaveEvent(QDragLeaveEvent *a0) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall32 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall32>(taken[32]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragLeaveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall33 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall33>(taken[33]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dropEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

  //  bool QQuickItem::childMouseEventFilter(QQuickItem *a0, QEvent *a1)
  bool childMouseEventFilter(QQuickItem *a0, QEvent *a1) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall34 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  void QQuickItem::updatePolish()
  void updatePolish() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall35 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall35>(taken[35]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::updatePolish();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall36 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall37 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall38 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall39 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall40 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall40>(taken[40]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQQuickPaintedItemCall41 cuteCall = reinterpret_cast<CuteQQuickPaintedItemCall41>(taken[41]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  //  By hand on 2026-12-16: what QML adds to one object, as the
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QQuickPaintedItem::metaObject();
  }
  //  The function reading and writing the properties of the list
  //  (cuteMetaProperty of cute_slot_object), handed over by
  //  ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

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
    //  By hand on 2026-12-16: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QQuickPaintedItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickPaintedItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuickPaintedItem10metaObjectEv(
    const QQuickPaintedItem *self) {
  return self->metaObject();
}

//  void *QQuickPaintedItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuickPaintedItem11qt_metacastEPKc(
    QQuickPaintedItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPaintedItem::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuickPaintedItem11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPaintedItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPaintedItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickPaintedItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPaintedItem::tr(s, c, n));
}

//  QQuickPaintedItem::QQuickPaintedItem(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickPaintedItem *ritual_ZN17QQuickPaintedItemC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQQuickPaintedItem(parent);
}

//  By hand on 2026-12-16 (the ledger's P128): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQQuickPaintedItem final : public CuteQQuickPaintedItem {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQQuickPaintedItem(CuteEnd end)
      : CuteQQuickPaintedItem(nullptr), cuteEnd(end) {}
  ~CutePlacedQQuickPaintedItem() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. How many bytes into it its
//  QQmlParserStatus begins is written to 'status', as 'qmlRegisterType'
//  of C++ finds it: by it QML says when the object is complete.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QQuickPaintedItem(int *status) {
  *status = QQmlPrivate::StaticCastSelector<
      QQuickPaintedItem, QQmlParserStatus>::cast();
  return static_cast<int>(sizeof(CutePlacedQQuickPaintedItem));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QQuickPaintedItem *ritual_cute_place_QQuickPaintedItem(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQQuickPaintedItem(
      reinterpret_cast<CutePlacedQQuickPaintedItem::CuteEnd>(end));
}

//  QQuickPaintedItem::~QQuickPaintedItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItemD1Ev(QQuickPaintedItem *self) {
  delete self;
}

//  void QQuickPaintedItem::update(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem6updateERK5QRect(
    QQuickPaintedItem *self,
    const QRect *rect) {
  self->update(*rect);
}

//  bool QQuickPaintedItem::opaquePainting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickPaintedItem14opaquePaintingEv(
    const QQuickPaintedItem *self) {
  return self->opaquePainting();
}

//  void QQuickPaintedItem::setOpaquePainting(bool opaque)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem17setOpaquePaintingEb(
    QQuickPaintedItem *self,
    bool opaque) {
  self->setOpaquePainting(opaque);
}

//  bool QQuickPaintedItem::antialiasing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickPaintedItem12antialiasingEv(
    const QQuickPaintedItem *self) {
  return self->antialiasing();
}

//  void QQuickPaintedItem::setAntialiasing(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem15setAntialiasingEb(
    QQuickPaintedItem *self,
    bool enable) {
  self->setAntialiasing(enable);
}

//  bool QQuickPaintedItem::mipmap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickPaintedItem6mipmapEv(const QQuickPaintedItem *self) {
  return self->mipmap();
}

//  void QQuickPaintedItem::setMipmap(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem9setMipmapEb(
    QQuickPaintedItem *self,
    bool enable) {
  self->setMipmap(enable);
}

//  PerformanceHints QQuickPaintedItem::performanceHints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickPaintedItem16performanceHintsEv(
    const QQuickPaintedItem *self) {
  return static_cast<int>(self->performanceHints().toInt());
}

//  void QQuickPaintedItem::setPerformanceHint(PerformanceHint hint, bool
//      enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem18setPerformanceHintENS_15PerformanceHintEb(
    QQuickPaintedItem *self,
    QQuickPaintedItem::PerformanceHint hint,
    bool enabled) {
  self->setPerformanceHint(hint, enabled);
}

//  void QQuickPaintedItem::setPerformanceHints(PerformanceHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem19setPerformanceHintsE6QFlagsINS_15PerformanceHintEE(
    QQuickPaintedItem *self,
    int hints) {
  self->setPerformanceHints(
      QFlags<QQuickPaintedItem::PerformanceHint>::fromInt(hints));
}

//  QRectF QQuickPaintedItem::contentsBoundingRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QQuickPaintedItem20contentsBoundingRectEv(
    const QQuickPaintedItem *self) {
  return new QRectF(self->contentsBoundingRect());
}

//  QSize QQuickPaintedItem::contentsSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK17QQuickPaintedItem12contentsSizeEv(
    const QQuickPaintedItem *self) {
  return new QSize(self->contentsSize());
}

//  void QQuickPaintedItem::setContentsSize(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem15setContentsSizeERK5QSize(
    QQuickPaintedItem *self,
    const QSize *a0) {
  self->setContentsSize(*a0);
}

//  void QQuickPaintedItem::resetContentsSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem17resetContentsSizeEv(
    QQuickPaintedItem *self) {
  self->resetContentsSize();
}

//  qreal QQuickPaintedItem::contentsScale() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickPaintedItem13contentsScaleEv(
    const QQuickPaintedItem *self) {
  return self->contentsScale();
}

//  void QQuickPaintedItem::setContentsScale(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem16setContentsScaleEd(
    QQuickPaintedItem *self,
    qreal a0) {
  self->setContentsScale(a0);
}

//  QSize QQuickPaintedItem::textureSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK17QQuickPaintedItem11textureSizeEv(
    const QQuickPaintedItem *self) {
  return new QSize(self->textureSize());
}

//  void QQuickPaintedItem::setTextureSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem14setTextureSizeERK5QSize(
    QQuickPaintedItem *self,
    const QSize *size) {
  self->setTextureSize(*size);
}

//  QColor QQuickPaintedItem::fillColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK17QQuickPaintedItem9fillColorEv(
    const QQuickPaintedItem *self) {
  return new QColor(self->fillColor());
}

//  void QQuickPaintedItem::setFillColor(const QColor &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem12setFillColorERK6QColor(
    QQuickPaintedItem *self,
    const QColor *a0) {
  self->setFillColor(*a0);
}

//  RenderTarget QQuickPaintedItem::renderTarget() const
extern "C" Q_DECL_EXPORT
QQuickPaintedItem::RenderTarget ritual_ZNK17QQuickPaintedItem12renderTargetEv(
    const QQuickPaintedItem *self) {
  return self->renderTarget();
}

//  void QQuickPaintedItem::setRenderTarget(RenderTarget target)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem15setRenderTargetENS_12RenderTargetE(
    QQuickPaintedItem *self,
    QQuickPaintedItem::RenderTarget target) {
  self->setRenderTarget(target);
}

//  void QQuickPaintedItem::paint(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem5paintEP8QPainter(
    QQuickPaintedItem *self,
    QPainter *painter) {
  self->paint(painter);
}

//  bool QQuickPaintedItem::isTextureProvider() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickPaintedItem17isTextureProviderEv(
    const QQuickPaintedItem *self) {
  return self->isTextureProvider();
}

//  QSGTextureProvider *QQuickPaintedItem::textureProvider() const
extern "C" Q_DECL_EXPORT
QSGTextureProvider *ritual_ZNK17QQuickPaintedItem15textureProviderEv(
    const QQuickPaintedItem *self) {
  return self->textureProvider();
}

//  void QQuickPaintedItem::fillColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem16fillColorChangedEv(
    QQuickPaintedItem *self) {
  self->fillColorChanged();
}

//  void QQuickPaintedItem::contentsSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem19contentsSizeChangedEv(
    QQuickPaintedItem *self) {
  self->contentsSizeChanged();
}

//  void QQuickPaintedItem::contentsScaleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem20contentsScaleChangedEv(
    QQuickPaintedItem *self) {
  self->contentsScaleChanged();
}

//  void QQuickPaintedItem::renderTargetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem19renderTargetChangedEv(
    QQuickPaintedItem *self) {
  self->renderTargetChanged();
}

//  void QQuickPaintedItem::textureSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem18textureSizeChangedEv(
    QQuickPaintedItem *self) {
  self->textureSizeChanged();
}

//  QSGNode *QQuickPaintedItem::updatePaintNode(QSGNode *a0,
//      UpdatePaintNodeData *a1)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN17QQuickPaintedItem15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickPaintedItem *self,
    QSGNode *a0,
    QQuickItem::UpdatePaintNodeData *a1) {
  return self->updatePaintNode(a0, a1);
}

//  void QQuickPaintedItem::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem16releaseResourcesEv(
    QQuickPaintedItem *self) {
  self->releaseResources();
}

//  void QQuickPaintedItem::itemChange(ItemChange a0, const ItemChangeData
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPaintedItem10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE(
    QQuickPaintedItem *self,
    QQuickItem::ItemChange a0,
    const QQuickItem::ItemChangeData *a1) {
  self->itemChange(a0, *a1);
}

//  a Python function taken by a CuteQQuickPaintedItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPaintedItem(
    QQuickPaintedItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPaintedItem *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickPaintedItem, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickPaintedItem() {
  return &QQuickPaintedItem::staticMetaObject;
}

//  bool QQuickPaintedItem::isTextureProvider() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QQuickPaintedItem17isTextureProviderEv(
    const QQuickPaintedItem *self) {
  return self->QQuickPaintedItem::isTextureProvider();
}

//  QSGTextureProvider *QQuickPaintedItem::textureProvider() const
extern "C" Q_DECL_EXPORT
QSGTextureProvider *ritual_own_ZNK17QQuickPaintedItem15textureProviderEv(
    const QQuickPaintedItem *self) {
  return self->QQuickPaintedItem::textureProvider();
}

//  QSGNode *QQuickPaintedItem::updatePaintNode(QSGNode *a0,
//      UpdatePaintNodeData *a1)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_own_ZN17QQuickPaintedItem15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickPaintedItem *self,
    QSGNode *a0,
    QQuickItem::UpdatePaintNodeData *a1) {
  return static_cast<OwnQQuickPaintedItem *>(self)->OwnQQuickPaintedItem::updatePaintNode(
      a0,
      a1);
}

//  void QQuickPaintedItem::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPaintedItem16releaseResourcesEv(
    QQuickPaintedItem *self) {
  static_cast<OwnQQuickPaintedItem *>(self)->OwnQQuickPaintedItem::releaseResources();
}

//  void QQuickPaintedItem::itemChange(ItemChange a0, const ItemChangeData
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPaintedItem10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE(
    QQuickPaintedItem *self,
    QQuickItem::ItemChange a0,
    const QQuickItem::ItemChangeData *a1) {
  static_cast<OwnQQuickPaintedItem *>(self)->OwnQQuickPaintedItem::itemChange(
      a0,
      *a1);
}
