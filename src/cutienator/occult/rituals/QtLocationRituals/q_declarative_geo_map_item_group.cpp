//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapitemgroup_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapitemgroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QDeclarativeGeoMapItemGroup may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDeclarativeGeoMapItemGroup : QDeclarativeGeoMapItemGroup {
  using QDeclarativeGeoMapItemGroup::classBegin;
  using QDeclarativeGeoMapItemGroup::componentComplete;
};

//  A QDeclarativeGeoMapItemGroup that Python can take functions over in. Every QDeclarativeGeoMapItemGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativeGeoMapItemGroupCall0)(const void *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall1)(const void *, int *);
typedef const QRectF * (*CuteQDeclarativeGeoMapItemGroupCall2)(const void *, int *);
typedef const QRectF * (*CuteQDeclarativeGeoMapItemGroupCall3)(const void *, int *);
typedef bool (*CuteQDeclarativeGeoMapItemGroupCall4)(const void *, const QPointF *, int *);
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQDeclarativeGeoMapItemGroupCall5)(const void *, int, int *);
#endif  // QT_CONFIG(im)
typedef bool (*CuteQDeclarativeGeoMapItemGroupCall6)(const void *, int *);
typedef void * (*CuteQDeclarativeGeoMapItemGroupCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeGeoMapItemGroupCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall9)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall10)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall11)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall12)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(im)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall13)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall14)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall15)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall17)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall18)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall20)(const void *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall21)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall22)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall23)(const void *, QTouchEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall24)(const void *, QHoverEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall25)(const void *, QHoverEvent *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall26)(const void *, QHoverEvent *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall27)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall28)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall29)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall30)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQDeclarativeGeoMapItemGroupCall31)(const void *, QQuickItem *, QEvent *, int *);
typedef void * (*CuteQDeclarativeGeoMapItemGroupCall32)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall33)(const void *, int *);
typedef void (*CuteQDeclarativeGeoMapItemGroupCall34)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeGeoMapItemGroupCall35)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall36)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall37)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall38)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall39)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeGeoMapItemGroupCall40)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeGeoMapItemGroup : public QDeclarativeGeoMapItemGroup {
public:
  using QDeclarativeGeoMapItemGroup::QDeclarativeGeoMapItemGroup;
  void *taken[41] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[4] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13keyPressEventEP9QKeyEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15keyReleaseEventEP9QKeyEvent")) {
      taken[12] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem12focusInEventEP11QFocusEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13focusOutEventEP11QFocusEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15mousePressEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14mouseMoveEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem17mouseReleaseEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16mouseUngrabEventEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16touchUngrabEventEv")) {
      taken[21] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10wheelEventEP11QWheelEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10touchEventEP11QTouchEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverEnterEventEP11QHoverEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14hoverMoveEventEP11QHoverEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverLeaveEventEP11QHoverEvent")) {
      taken[26] = call;
      return true;
    }
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragEnterEventEP15QDragEnterEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem13dragMoveEventEP14QDragMoveEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem9dropEventEP10QDropEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem21childMouseEventFilterEPS_P6QEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12updatePolishEv")) {
      taken[34] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QDeclarativeGeoMapItemGroup::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall0 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativeGeoMapItemGroup::classBegin();
  }

  //  void QDeclarativeGeoMapItemGroup::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall1 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativeGeoMapItemGroup::componentComplete();
  }

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall2 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall2>(taken[2]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall3 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall3>(taken[3]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickItem::clipRect();
  }

  //  bool QQuickItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall4 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall4>(taken[4]);
      bool given = call(this, &point, &handled);
      if (handled) return given;
    }
    return QQuickItem::contains(point);
  }

#if QT_CONFIG(im)
  //  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall5 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall5>(taken[5]);
      const QVariant * given = call(this, static_cast<int>(query), &handled);
      if (handled && given) return *given;
    }
    return QQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

  //  bool QQuickItem::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall6 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItem::isTextureProvider();
  }

  //  QSGTextureProvider *QQuickItem::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall7 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTextureProvider *>(given);
    }
    return QQuickItem::textureProvider();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickItem::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall8 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall8>(taken[8]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QQuickItem::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickItem::itemChange(ItemChange a0, const ItemChangeData &a1)
  void itemChange(
      QQuickItem::ItemChange a0,
      const QQuickItem::ItemChangeData &a1) override {
    if (taken[9]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall9 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall9>(taken[9]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuickItem::itemChange(a0, a1);
  }

  //  void QQuickItem::geometryChange(const QRectF &newGeometry, const
  //      QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[10]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall10 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall10>(taken[10]);
      call(this, &newGeometry, &oldGeometry, &handled);
      if (handled) return;
    }
    QQuickItem::geometryChange(newGeometry, oldGeometry);
  }

  //  void QQuickItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall11 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::keyPressEvent(event);
  }

  //  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall12 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::keyReleaseEvent(event);
  }

#if QT_CONFIG(im)
  //  void QQuickItem::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[13]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall13 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall13>(taken[13]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[14]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall14 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall14>(taken[14]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[15]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall15 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall15>(taken[15]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall16 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall16>(taken[16]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mousePressEvent(event);
  }

  //  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[17]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall17 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall17>(taken[17]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mouseMoveEvent(event);
  }

  //  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall18 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall18>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mouseReleaseEvent(event);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall19 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall19>(taken[19]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[20]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall20 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall20>(taken[20]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

  //  void QQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[21]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall21 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall21>(taken[21]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::touchUngrabEvent();
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickItem::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall22 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall22>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QQuickItem::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall23 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall23>(taken[23]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::touchEvent(event);
  }

  //  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall24 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall24>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::hoverEnterEvent(event);
  }

  //  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall25 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall25>(taken[25]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::hoverMoveEvent(event);
  }

  //  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[26]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall26 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall26>(taken[26]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::hoverLeaveEvent(event);
  }

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[27]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall27 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall27>(taken[27]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragMoveEvent(QDragMoveEvent *a0)
  void dragMoveEvent(QDragMoveEvent *a0) override {
    if (taken[28]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall28 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall28>(taken[28]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dragMoveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragLeaveEvent(QDragLeaveEvent *a0)
  void dragLeaveEvent(QDragLeaveEvent *a0) override {
    if (taken[29]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall29 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall29>(taken[29]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dragLeaveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[30]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall30 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall30>(taken[30]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dropEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

  //  bool QQuickItem::childMouseEventFilter(QQuickItem *a0, QEvent *a1)
  bool childMouseEventFilter(QQuickItem *a0, QEvent *a1) override {
    if (taken[31]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall31 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall31>(taken[31]);
      bool given = call(this, a0, a1, &handled);
      if (handled) return given;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  QSGNode *QQuickItem::updatePaintNode(QSGNode *a0, UpdatePaintNodeData
  //      *a1)
  QSGNode *updatePaintNode(
      QSGNode *a0,
      QQuickItem::UpdatePaintNodeData *a1) override {
    if (taken[32]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall32 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall32>(taken[32]);
      void * given = call(this, a0, a1, &handled);
      if (handled) return static_cast<QSGNode *>(given);
    }
    return QQuickItem::updatePaintNode(a0, a1);
  }

  //  void QQuickItem::releaseResources()
  void releaseResources() override {
    if (taken[33]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall33 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall33>(taken[33]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::releaseResources();
  }

  //  void QQuickItem::updatePolish()
  void updatePolish() override {
    if (taken[34]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall34 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall34>(taken[34]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::updatePolish();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[35]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall35 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall35>(taken[35]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[36]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall36 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall36>(taken[36]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[37]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall37 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall37>(taken[37]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[38]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall38 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall38>(taken[38]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[39]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall39 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall39>(taken[39]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[40]) {
      int handled = 0;
      CuteQDeclarativeGeoMapItemGroupCall40 call = reinterpret_cast<CuteQDeclarativeGeoMapItemGroupCall40>(taken[40]);
      call(this, &signal, &handled);
      if (handled) return;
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QDeclarativeGeoMapItemGroup::metaObject();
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
    return QDeclarativeGeoMapItemGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeGeoMapItemGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QDeclarativeGeoMapItemGroup10metaObjectEv(
    const QDeclarativeGeoMapItemGroup *self) {
  return self->metaObject();
}

//  void *QDeclarativeGeoMapItemGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QDeclarativeGeoMapItemGroup11qt_metacastEPKc(
    QDeclarativeGeoMapItemGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeGeoMapItemGroup::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QDeclarativeGeoMapItemGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeGeoMapItemGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeGeoMapItemGroup::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QDeclarativeGeoMapItemGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeGeoMapItemGroup::tr(s, c, n));
}

//  QDeclarativeGeoMapItemGroup::QDeclarativeGeoMapItemGroup(QQuickItem
//      *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapItemGroup *ritual_ZN27QDeclarativeGeoMapItemGroupC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQDeclarativeGeoMapItemGroup(parent);
}

//  QDeclarativeGeoMapItemGroup::~QDeclarativeGeoMapItemGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroupD1Ev(
    QDeclarativeGeoMapItemGroup *self) {
  delete self;
}

//  void
//      QDeclarativeGeoMapItemGroup::setParentGroup(QDeclarativeGeoMapItemGro
//      up &parentGroup)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup14setParentGroupERS_(
    QDeclarativeGeoMapItemGroup *self,
    QDeclarativeGeoMapItemGroup *parentGroup) {
  self->setParentGroup(*parentGroup);
}

//  void QDeclarativeGeoMapItemGroup::setQuickMap(QDeclarativeGeoMap
//      *quickMap)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup11setQuickMapEP18QDeclarativeGeoMap(
    QDeclarativeGeoMapItemGroup *self,
    QDeclarativeGeoMap *quickMap) {
  self->setQuickMap(quickMap);
}

//  QDeclarativeGeoMap *QDeclarativeGeoMapItemGroup::quickMap() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMap *ritual_ZNK27QDeclarativeGeoMapItemGroup8quickMapEv(
    const QDeclarativeGeoMapItemGroup *self) {
  return self->quickMap();
}

//  qreal QDeclarativeGeoMapItemGroup::mapItemOpacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK27QDeclarativeGeoMapItemGroup14mapItemOpacityEv(
    const QDeclarativeGeoMapItemGroup *self) {
  return self->mapItemOpacity();
}

//  void QDeclarativeGeoMapItemGroup::mapItemOpacityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup21mapItemOpacityChangedEv(
    QDeclarativeGeoMapItemGroup *self) {
  self->mapItemOpacityChanged();
}

//  void QDeclarativeGeoMapItemGroup::addTransitionFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup21addTransitionFinishedEv(
    QDeclarativeGeoMapItemGroup *self) {
  self->addTransitionFinished();
}

//  void QDeclarativeGeoMapItemGroup::removeTransitionFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup24removeTransitionFinishedEv(
    QDeclarativeGeoMapItemGroup *self) {
  self->removeTransitionFinished();
}

//  void QDeclarativeGeoMapItemGroup::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup10classBeginEv(
    QDeclarativeGeoMapItemGroup *self) {
  self->classBegin();
}

//  void QDeclarativeGeoMapItemGroup::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup17componentCompleteEv(
    QDeclarativeGeoMapItemGroup *self) {
  self->componentComplete();
}

//  void QDeclarativeGeoMapItemGroup::onMapSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDeclarativeGeoMapItemGroup16onMapSizeChangedEv(
    QDeclarativeGeoMapItemGroup *self) {
  self->onMapSizeChanged();
}

//  a Python function taken by a CuteQDeclarativeGeoMapItemGroup, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeGeoMapItemGroup(
    QDeclarativeGeoMapItemGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeGeoMapItemGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeGeoMapItemGroup, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeGeoMapItemGroup() {
  return &QDeclarativeGeoMapItemGroup::staticMetaObject;
}

//  void QDeclarativeGeoMapItemGroup::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QDeclarativeGeoMapItemGroup10classBeginEv(
    QDeclarativeGeoMapItemGroup *self) {
  static_cast<OwnQDeclarativeGeoMapItemGroup *>(self)->OwnQDeclarativeGeoMapItemGroup::classBegin();
}

//  void QDeclarativeGeoMapItemGroup::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QDeclarativeGeoMapItemGroup17componentCompleteEv(
    QDeclarativeGeoMapItemGroup *self) {
  static_cast<OwnQDeclarativeGeoMapItemGroup *>(self)->OwnQDeclarativeGeoMapItemGroup::componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QDeclarativeGeoMap *
//      QDeclarativeGeoMapItemGroup::m_quickMap
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMap *ritual_get_27QDeclarativeGeoMapItemGroup10m_quickMap(
    QDeclarativeGeoMapItemGroup *self) {
  return self->m_quickMap;
}

//  writes the data member QDeclarativeGeoMap *
//      QDeclarativeGeoMapItemGroup::m_quickMap
extern "C" Q_DECL_EXPORT
void ritual_set_27QDeclarativeGeoMapItemGroup10m_quickMap(
    QDeclarativeGeoMapItemGroup *self,
    QDeclarativeGeoMap *value) {
  self->m_quickMap = value;
}

//  reads the data member QDeclarativeGeoMapItemGroup *
//      QDeclarativeGeoMapItemGroup::m_parentGroup
extern "C" Q_DECL_EXPORT
QDeclarativeGeoMapItemGroup *ritual_get_27QDeclarativeGeoMapItemGroup13m_parentGroup(
    QDeclarativeGeoMapItemGroup *self) {
  return self->m_parentGroup;
}

//  writes the data member QDeclarativeGeoMapItemGroup *
//      QDeclarativeGeoMapItemGroup::m_parentGroup
extern "C" Q_DECL_EXPORT
void ritual_set_27QDeclarativeGeoMapItemGroup13m_parentGroup(
    QDeclarativeGeoMapItemGroup *self,
    QDeclarativeGeoMapItemGroup *value) {
  self->m_parentGroup = value;
}
