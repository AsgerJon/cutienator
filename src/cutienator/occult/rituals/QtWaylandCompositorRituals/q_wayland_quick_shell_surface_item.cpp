//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandquickshellsurfaceitem.h, Qt 6.12.0. Changes
//  made here are lost, save the look at some properties ('cuteChecked'),
//  written by hand on 2026-12-23, and 'setMoveItem', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#if QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
#include <QtWaylandCompositor/qwaylandquickshellsurfaceitem.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWaylandQuickShellSurfaceItem that Python can take functions over in. Every QWaylandQuickShellSurfaceItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(wayland_compositor_quick)
typedef bool (*CuteQWaylandQuickShellSurfaceItemCall0)(const void *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void * (*CuteQWaylandQuickShellSurfaceItemCall1)(const void *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
typedef const QVariant * (*CuteQWaylandQuickShellSurfaceItemCall2)(const void *, int, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall3)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall4)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall5)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall6)(const void *, QHoverEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall7)(const void *, QHoverEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall8)(const void *, QHoverEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall9)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall10)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall11)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall12)(const void *, QTouchEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall13)(const void *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall14)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall15)(const void *, QWaylandSurface *, QWaylandSurface *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall16)(const void *, QWaylandSeat *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void * (*CuteQWaylandQuickShellSurfaceItemCall17)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
typedef const QRectF * (*CuteQWaylandQuickShellSurfaceItemCall18)(const void *, int *);
typedef const QRectF * (*CuteQWaylandQuickShellSurfaceItemCall19)(const void *, int *);
typedef bool (*CuteQWaylandQuickShellSurfaceItemCall20)(const void *, const QPointF *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQuickShellSurfaceItemCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall22)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall23)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall24)(const void *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall25)(const void *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall26)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall27)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall28)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall29)(const void *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall30)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall31)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall32)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall33)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQWaylandQuickShellSurfaceItemCall34)(const void *, QQuickItem *, QEvent *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall35)(const void *, int *);
typedef void (*CuteQWaylandQuickShellSurfaceItemCall36)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQuickShellSurfaceItemCall37)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall38)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall39)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall40)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall41)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickShellSurfaceItemCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandQuickShellSurfaceItem : public QWaylandQuickShellSurfaceItem {
public:
  using QWaylandQuickShellSurfaceItem::QWaylandQuickShellSurfaceItem;
  void *taken[43] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem15mousePressEventEP11QMouseEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem14mouseMoveEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem17mouseReleaseEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverEnterEventEP11QHoverEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem14hoverMoveEventEP11QHoverEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverLeaveEventEP11QHoverEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem10wheelEventEP11QWheelEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem13keyPressEventEP9QKeyEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem15keyReleaseEventEP9QKeyEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem10touchEventEP11QTouchEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem16touchUngrabEventEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN17QWaylandQuickItem19surfaceChangedEventEP15QWaylandSurfaceS1_")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN17QWaylandQuickItem9takeFocusEP12QWaylandSeat")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[20] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12focusInEventEP11QFocusEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13focusOutEventEP11QFocusEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16mouseUngrabEventEv")) {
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
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12updatePolishEv")) {
      taken[36] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(wayland_compositor_quick)
  //  bool QWaylandQuickItem::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall0 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandQuickItem::isTextureProvider();
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  QSGTextureProvider *QWaylandQuickItem::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall1 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTextureProvider *>(cuteGiven);
    }
    return QWaylandQuickItem::textureProvider();
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
  //  QVariant QWaylandQuickItem::inputMethodQuery(Qt::InputMethodQuery
  //      query) const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall2 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWaylandQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(im)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall3 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::mousePressEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall4 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall5 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall6 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::hoverEnterEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall7 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::hoverMoveEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall8 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::hoverLeaveEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall9 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall10 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::keyPressEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall11 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall12 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::touchEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall13 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::touchUngrabEvent();
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(im)
#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall14 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::inputMethodEvent(event);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(im)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::surfaceChangedEvent(QWaylandSurface
  //      *newSurface, QWaylandSurface *oldSurface)
  void surfaceChangedEvent(
      QWaylandSurface *newSurface,
      QWaylandSurface *oldSurface) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall15 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall15>(taken[15]);
      cuteCall(this, newSurface, oldSurface, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::surfaceChangedEvent(newSurface, oldSurface);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickItem::takeFocus(QWaylandSeat *device)
  void takeFocus(QWaylandSeat *device) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall16 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall16>(taken[16]);
      cuteCall(this, device, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickItem::takeFocus(device);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  QSGNode *QWaylandQuickItem::updatePaintNode(QSGNode *oldNode,
  //      UpdatePaintNodeData *data)
  QSGNode *updatePaintNode(
      QSGNode *oldNode,
      QQuickItem::UpdatePaintNodeData *data) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall17 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, oldNode, data, &cuteHandled);
      if (cuteHandled) return static_cast<QSGNode *>(cuteGiven);
    }
    return QWaylandQuickItem::updatePaintNode(oldNode, data);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall18 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall18>(taken[18]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall19 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall19>(taken[19]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::clipRect();
  }

  //  bool QQuickItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall20 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::contains(point);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickItem::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall21 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickItem::itemChange(ItemChange a0, const ItemChangeData &a1)
  void itemChange(
      QQuickItem::ItemChange a0,
      const QQuickItem::ItemChangeData &a1) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall22 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall22>(taken[22]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::itemChange(a0, a1);
  }

  //  void QQuickItem::geometryChange(const QRectF &newGeometry, const
  //      QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall23 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall23>(taken[23]);
      cuteCall(this, &newGeometry, &oldGeometry, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::geometryChange(newGeometry, oldGeometry);
  }

  //  void QQuickItem::classBegin()
  void classBegin() override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall24 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall24>(taken[24]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::classBegin();
  }

  //  void QQuickItem::componentComplete()
  void componentComplete() override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall25 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall25>(taken[25]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::componentComplete();
  }

  //  void QQuickItem::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall26 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall26>(taken[26]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall27 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall27>(taken[27]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall28 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall29 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall29>(taken[29]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall30 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall30>(taken[30]);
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
      CuteQWaylandQuickShellSurfaceItemCall31 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall31>(taken[31]);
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
      CuteQWaylandQuickShellSurfaceItemCall32 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall32>(taken[32]);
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
      CuteQWaylandQuickShellSurfaceItemCall33 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall33>(taken[33]);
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
      CuteQWaylandQuickShellSurfaceItemCall34 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  void QQuickItem::releaseResources()
  void releaseResources() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall35 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall35>(taken[35]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::releaseResources();
  }

  //  void QQuickItem::updatePolish()
  void updatePolish() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall36 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall36>(taken[36]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::updatePolish();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall37 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall38 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall39 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall40 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall41 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall41>(taken[41]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQWaylandQuickShellSurfaceItemCall42 cuteCall = reinterpret_cast<CuteQWaylandQuickShellSurfaceItemCall42>(taken[42]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QWaylandQuickShellSurfaceItem::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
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
    return QWaylandQuickShellSurfaceItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandQuickShellSurfaceItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QWaylandQuickShellSurfaceItem10metaObjectEv(
    const QWaylandQuickShellSurfaceItem *self) {
  return self->metaObject();
}

//  void *QWaylandQuickShellSurfaceItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QWaylandQuickShellSurfaceItem11qt_metacastEPKc(
    QWaylandQuickShellSurfaceItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQuickShellSurfaceItem::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QWaylandQuickShellSurfaceItem11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQuickShellSurfaceItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQuickShellSurfaceItem::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QWaylandQuickShellSurfaceItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQuickShellSurfaceItem::tr(s, c, n));
}

//  QWaylandQuickShellSurfaceItem::QWaylandQuickShellSurfaceItem(QQuickItem
//      *parent)
extern "C" Q_DECL_EXPORT
QWaylandQuickShellSurfaceItem *ritual_ZN29QWaylandQuickShellSurfaceItemC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQWaylandQuickShellSurfaceItem(parent);
}

//  QWaylandQuickShellSurfaceItem::~QWaylandQuickShellSurfaceItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItemD1Ev(
    QWaylandQuickShellSurfaceItem *self) {
  delete self;
}

//  QWaylandShellSurface *QWaylandQuickShellSurfaceItem::shellSurface() const
extern "C" Q_DECL_EXPORT
QWaylandShellSurface *ritual_ZNK29QWaylandQuickShellSurfaceItem12shellSurfaceEv(
    const QWaylandQuickShellSurfaceItem *self) {
  return self->shellSurface();
}

//  void QWaylandQuickShellSurfaceItem::setShellSurface(QWaylandShellSurface
//      *shellSurface)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem15setShellSurfaceEP20QWaylandShellSurface(
    QWaylandQuickShellSurfaceItem *self,
    QWaylandShellSurface *shellSurface) {
  self->setShellSurface(shellSurface);
}

//  QQuickItem *QWaylandQuickShellSurfaceItem::moveItem() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK29QWaylandQuickShellSurfaceItem8moveItemEv(
    const QWaylandQuickShellSurfaceItem *self) {
  return self->moveItem();
}

//  void QWaylandQuickShellSurfaceItem::setMoveItem(QQuickItem *moveItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem11setMoveItemEP10QQuickItem(
    QWaylandQuickShellSurfaceItem *self,
    QQuickItem *moveItem) {
  self->setMoveItem(moveItem);
  //  By hand on 2026-12-24 (the ledger's P272): 'raise' and 'lower' ask it.
  if (moveItem)
    QObject::connect(moveItem, &QObject::destroyed, self, [self, moveItem] {
      if (self->moveItem() == moveItem)
        self->setMoveItem(nullptr);
    });
}

//  bool QWaylandQuickShellSurfaceItem::autoCreatePopupItems()
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QWaylandQuickShellSurfaceItem20autoCreatePopupItemsEv(
    QWaylandQuickShellSurfaceItem *self) {
  return self->autoCreatePopupItems();
}

//  void QWaylandQuickShellSurfaceItem::setAutoCreatePopupItems(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem23setAutoCreatePopupItemsEb(
    QWaylandQuickShellSurfaceItem *self,
    bool enabled) {
  self->setAutoCreatePopupItems(enabled);
}

//  bool QWaylandQuickShellSurfaceItem::staysOnTop() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QWaylandQuickShellSurfaceItem10staysOnTopEv(
    const QWaylandQuickShellSurfaceItem *self) {
  return self->staysOnTop();
}

//  void QWaylandQuickShellSurfaceItem::setStaysOnTop(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem13setStaysOnTopEb(
    QWaylandQuickShellSurfaceItem *self,
    bool on) {
  self->setStaysOnTop(on);
}

//  bool QWaylandQuickShellSurfaceItem::staysOnBottom() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QWaylandQuickShellSurfaceItem13staysOnBottomEv(
    const QWaylandQuickShellSurfaceItem *self) {
  return self->staysOnBottom();
}

//  void QWaylandQuickShellSurfaceItem::setStaysOnBottom(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem16setStaysOnBottomEb(
    QWaylandQuickShellSurfaceItem *self,
    bool on) {
  self->setStaysOnBottom(on);
}

//  void QWaylandQuickShellSurfaceItem::shellSurfaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem19shellSurfaceChangedEv(
    QWaylandQuickShellSurfaceItem *self) {
  self->shellSurfaceChanged();
}

//  void QWaylandQuickShellSurfaceItem::moveItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem15moveItemChangedEv(
    QWaylandQuickShellSurfaceItem *self) {
  self->moveItemChanged();
}

//  void QWaylandQuickShellSurfaceItem::autoCreatePopupItemsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem27autoCreatePopupItemsChangedEv(
    QWaylandQuickShellSurfaceItem *self) {
  self->autoCreatePopupItemsChanged();
}

//  void QWaylandQuickShellSurfaceItem::staysOnTopChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem17staysOnTopChangedEv(
    QWaylandQuickShellSurfaceItem *self) {
  self->staysOnTopChanged();
}

//  void QWaylandQuickShellSurfaceItem::staysOnBottomChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQuickShellSurfaceItem20staysOnBottomChangedEv(
    QWaylandQuickShellSurfaceItem *self) {
  self->staysOnBottomChanged();
}

//  a Python function taken by a CuteQWaylandQuickShellSurfaceItem, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandQuickShellSurfaceItem(
    QWaylandQuickShellSurfaceItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandQuickShellSurfaceItem *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandQuickShellSurfaceItem, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQuickShellSurfaceItem() {
  return &QWaylandQuickShellSurfaceItem::staticMetaObject;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(wayland_compositor_quick)
