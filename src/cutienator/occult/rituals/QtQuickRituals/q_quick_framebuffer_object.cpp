//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickframebufferobject.h, Qt 6.12.0. Changes made here are lost,
//  save the Cute++ class CuteQQuickFramebufferObject with its typedefs,
//  'ritual_ZN23QQuickFramebufferObjectC1EP10QQuickItem',
//  'ritual_take_QQuickFramebufferObject' and
//  'ritual_method_list_QQuickFramebufferObject', written by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
//  RitualGenerator writes no Cute++ class for QQuickFramebufferObject,
//  though it has one function Qt leaves open, 'createRenderer', so the class
//  could not be made from Python. Edited by hand on 2026-12-16 (the ledger's
//  P128): the Cute++ class answers for the properties of a class of Python
//  and for what QML adds to one object, and
//  'ritual_cute_placed_size_QQuickFramebufferObject' and
//  'ritual_cute_place_QQuickFramebufferObject' added, for a class of Python
//  that is a type of QML. Kept as it is when RitualGenerator writes the file
//  again.
//  Edited by hand on 2026-12-24 (the ledger's P261): 'CuteDrawsNothing' in
//  the place of a renderer that was not given.
#include <QtGui/qtguiglobal.h>
#include <QtQml/qqml.h>
#include <new>
#include <QtQuick/qtquickglobal.h>
#if QT_CONFIG(opengl) || QT_CONFIG(opengles2) || QT_CONFIG(opengles3)
#include <QtQuick/QtQuick>
#include <QtQuick/qquickframebufferobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtQuick/qquickitem.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickFramebufferObject may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickFramebufferObject : QQuickFramebufferObject {
  using QQuickFramebufferObject::geometryChange;
  using QQuickFramebufferObject::updatePaintNode;
};

//  A QQuickFramebufferObject that Python can take functions over in, written
//  by hand on 2026-12-12 on the one RitualGenerator writes for
//  QQuickRhiItem, which is built on QQuickItem as this class is and takes
//  over the same functions, its own 'createRenderer' aside. Every
//  QQuickFramebufferObject Python makes is one. Each function below asks
//  the Python function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQQuickFramebufferObjectCall0)(const void *, int *);
typedef void * (*CuteQQuickFramebufferObjectCall1)(const void *, int *);
typedef void * (*CuteQQuickFramebufferObjectCall2)(const void *, int *);
typedef void * (*CuteQQuickFramebufferObjectCall3)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickFramebufferObjectCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickFramebufferObjectCall5)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQQuickFramebufferObjectCall6)(const void *, int *);
typedef const QRectF * (*CuteQQuickFramebufferObjectCall7)(const void *, int *);
typedef const QRectF * (*CuteQQuickFramebufferObjectCall8)(const void *, int *);
typedef bool (*CuteQQuickFramebufferObjectCall9)(const void *, const QPointF *, int *);
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQQuickFramebufferObjectCall10)(const void *, int, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQQuickFramebufferObjectCall11)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef void (*CuteQQuickFramebufferObjectCall12)(const void *, int *);
typedef void (*CuteQQuickFramebufferObjectCall13)(const void *, int *);
typedef void (*CuteQQuickFramebufferObjectCall14)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall15)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(im)
typedef void (*CuteQQuickFramebufferObjectCall16)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQQuickFramebufferObjectCall17)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall18)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall23)(const void *, int *);
typedef void (*CuteQQuickFramebufferObjectCall24)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQQuickFramebufferObjectCall25)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQQuickFramebufferObjectCall26)(const void *, QTouchEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall27)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall28)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall29)(const void *, QHoverEvent *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickFramebufferObjectCall30)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickFramebufferObjectCall31)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickFramebufferObjectCall32)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickFramebufferObjectCall33)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQQuickFramebufferObjectCall34)(const void *, QQuickItem *, QEvent *, int *);
typedef void (*CuteQQuickFramebufferObjectCall35)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickFramebufferObjectCall36)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickFramebufferObjectCall37)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickFramebufferObjectCall38)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickFramebufferObjectCall39)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickFramebufferObjectCall40)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickFramebufferObjectCall41)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  By hand on 2026-12-24 (the ledger's P261): in the place of the renderer a
//  program did not give, as where its 'createRenderer' raised. Qt goes on with
//  what it is given without a look, which ended the program. A QQuickRhiItem
//  warns in these words, and draws nothing.
class CuteDrawsNothing : public QQuickFramebufferObject::Renderer {
protected:
  void render() override {}
};

class CuteQQuickFramebufferObject : public QQuickFramebufferObject {
public:
  using QQuickFramebufferObject::QQuickFramebufferObject;
  void *taken[42] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QQuickFramebufferObject14createRendererEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[9] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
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

  //  bool QQuickFramebufferObject::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall0 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickFramebufferObject::isTextureProvider();
  }

  //  QSGTextureProvider *QQuickFramebufferObject::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall1 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTextureProvider *>(cuteGiven);
    }
    return QQuickFramebufferObject::textureProvider();
  }

  //  Renderer *QQuickFramebufferObject::createRenderer() const
  //  Qt has no function of its own here: without an answer from Python, no
  //  renderer, a null address.
  QQuickFramebufferObject::Renderer *createRenderer() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall2 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven)
        return static_cast<QQuickFramebufferObject::Renderer *>(cuteGiven);
    }
    qWarning("No Renderer was created; the item will not render");
    return new CuteDrawsNothing;
  }

  //  QSGNode *QQuickFramebufferObject::updatePaintNode(QSGNode *a0,
  //      UpdatePaintNodeData *a1)
  QSGNode *updatePaintNode(
      QSGNode *a0,
      QQuickItem::UpdatePaintNodeData *a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall3 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return static_cast<QSGNode *>(cuteGiven);
    }
    return QQuickFramebufferObject::updatePaintNode(a0, a1);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickItem::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall4 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickFramebufferObject::geometryChange(const QRectF &newGeometry, const
  //      QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall5 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall5>(taken[5]);
      cuteCall(this, &newGeometry, &oldGeometry, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickFramebufferObject::geometryChange(newGeometry, oldGeometry);
  }

  //  void QQuickFramebufferObject::releaseResources()
  void releaseResources() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall6 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickFramebufferObject::releaseResources();
  }

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall7 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall7>(taken[7]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall8 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall8>(taken[8]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::clipRect();
  }

  //  bool QQuickItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall9 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::contains(point);
  }

#if QT_CONFIG(im)
  //  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall10 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall10>(taken[10]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::itemChange(ItemChange a0, const ItemChangeData &a1)
  void itemChange(
      QQuickItem::ItemChange a0,
      const QQuickItem::ItemChangeData &a1) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall11 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall11>(taken[11]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::itemChange(a0, a1);
  }

  //  void QQuickItem::classBegin()
  void classBegin() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall12 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::classBegin();
  }

  //  void QQuickItem::componentComplete()
  void componentComplete() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall13 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::componentComplete();
  }

  //  void QQuickItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall14 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyPressEvent(event);
  }

  //  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall15 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall15>(taken[15]);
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
      CuteQQuickFramebufferObjectCall16 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall16>(taken[16]);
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
      CuteQQuickFramebufferObjectCall17 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall18 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall19 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mousePressEvent(event);
  }

  //  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall20 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseMoveEvent(event);
  }

  //  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall21 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseReleaseEvent(event);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall22 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall23 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall23>(taken[23]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

  //  void QQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall24 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall24>(taken[24]);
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
      CuteQQuickFramebufferObjectCall25 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall25>(taken[25]);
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
      CuteQQuickFramebufferObjectCall26 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchEvent(event);
  }

  //  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall27 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverEnterEvent(event);
  }

  //  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall28 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverMoveEvent(event);
  }

  //  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall29 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall29>(taken[29]);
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
      CuteQQuickFramebufferObjectCall30 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall30>(taken[30]);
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
      CuteQQuickFramebufferObjectCall31 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall31>(taken[31]);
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
      CuteQQuickFramebufferObjectCall32 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall32>(taken[32]);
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
      CuteQQuickFramebufferObjectCall33 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall33>(taken[33]);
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
      CuteQQuickFramebufferObjectCall34 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  void QQuickItem::updatePolish()
  void updatePolish() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQQuickFramebufferObjectCall35 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall35>(taken[35]);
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
      CuteQQuickFramebufferObjectCall36 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall36>(taken[36]);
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
      CuteQQuickFramebufferObjectCall37 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall37>(taken[37]);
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
      CuteQQuickFramebufferObjectCall38 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall38>(taken[38]);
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
      CuteQQuickFramebufferObjectCall39 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall39>(taken[39]);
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
      CuteQQuickFramebufferObjectCall40 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall40>(taken[40]);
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
      CuteQQuickFramebufferObjectCall41 cuteCall = reinterpret_cast<CuteQQuickFramebufferObjectCall41>(taken[41]);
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
    return QQuickFramebufferObject::metaObject();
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
    return QQuickFramebufferObject::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickFramebufferObject::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickFramebufferObject10metaObjectEv(
    const QQuickFramebufferObject *self) {
  return self->metaObject();
}

//  void *QQuickFramebufferObject::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickFramebufferObject11qt_metacastEPKc(
    QQuickFramebufferObject *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickFramebufferObject::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickFramebufferObject11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickFramebufferObject *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickFramebufferObject::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickFramebufferObject2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickFramebufferObject::tr(s, c, n));
}

//  bool QQuickFramebufferObject::textureFollowsItemSize() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickFramebufferObject22textureFollowsItemSizeEv(
    const QQuickFramebufferObject *self) {
  return self->textureFollowsItemSize();
}

//  void QQuickFramebufferObject::setTextureFollowsItemSize(bool follows)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFramebufferObject25setTextureFollowsItemSizeEb(
    QQuickFramebufferObject *self,
    bool follows) {
  self->setTextureFollowsItemSize(follows);
}

//  bool QQuickFramebufferObject::mirrorVertically() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickFramebufferObject16mirrorVerticallyEv(
    const QQuickFramebufferObject *self) {
  return self->mirrorVertically();
}

//  void QQuickFramebufferObject::setMirrorVertically(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFramebufferObject19setMirrorVerticallyEb(
    QQuickFramebufferObject *self,
    bool enable) {
  self->setMirrorVertically(enable);
}

//  Renderer *QQuickFramebufferObject::createRenderer() const
extern "C" Q_DECL_EXPORT
QQuickFramebufferObject::Renderer *ritual_ZNK23QQuickFramebufferObject14createRendererEv(
    const QQuickFramebufferObject *self) {
  return self->createRenderer();
}

//  bool QQuickFramebufferObject::isTextureProvider() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickFramebufferObject17isTextureProviderEv(
    const QQuickFramebufferObject *self) {
  return self->isTextureProvider();
}

//  QSGTextureProvider *QQuickFramebufferObject::textureProvider() const
extern "C" Q_DECL_EXPORT
QSGTextureProvider *ritual_ZNK23QQuickFramebufferObject15textureProviderEv(
    const QQuickFramebufferObject *self) {
  return self->textureProvider();
}

//  void QQuickFramebufferObject::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFramebufferObject16releaseResourcesEv(
    QQuickFramebufferObject *self) {
  self->releaseResources();
}

//  void QQuickFramebufferObject::geometryChange(const QRectF &newGeometry,
//      const QRectF &oldGeometry)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFramebufferObject14geometryChangeERK6QRectFS2_(
    QQuickFramebufferObject *self,
    const QRectF *newGeometry,
    const QRectF *oldGeometry) {
  self->geometryChange(*newGeometry, *oldGeometry);
}

//  QSGNode *QQuickFramebufferObject::updatePaintNode(QSGNode *a0,
//      UpdatePaintNodeData *a1)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN23QQuickFramebufferObject15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickFramebufferObject *self,
    QSGNode *a0,
    QQuickItem::UpdatePaintNodeData *a1) {
  return self->updatePaintNode(a0, a1);
}

//  void QQuickFramebufferObject::textureFollowsItemSizeChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFramebufferObject29textureFollowsItemSizeChangedEb(
    QQuickFramebufferObject *self,
    bool a0) {
  self->textureFollowsItemSizeChanged(a0);
}

//  void QQuickFramebufferObject::mirrorVerticallyChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFramebufferObject23mirrorVerticallyChangedEb(
    QQuickFramebufferObject *self,
    bool a0) {
  self->mirrorVerticallyChanged(a0);
}

//  bool QQuickFramebufferObject::isTextureProvider() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK23QQuickFramebufferObject17isTextureProviderEv(
    const QQuickFramebufferObject *self) {
  return self->QQuickFramebufferObject::isTextureProvider();
}

//  QSGTextureProvider *QQuickFramebufferObject::textureProvider() const
extern "C" Q_DECL_EXPORT
QSGTextureProvider *ritual_own_ZNK23QQuickFramebufferObject15textureProviderEv(
    const QQuickFramebufferObject *self) {
  return self->QQuickFramebufferObject::textureProvider();
}

//  void QQuickFramebufferObject::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickFramebufferObject16releaseResourcesEv(
    QQuickFramebufferObject *self) {
  self->QQuickFramebufferObject::releaseResources();
}

//  void QQuickFramebufferObject::geometryChange(const QRectF &newGeometry,
//      const QRectF &oldGeometry)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickFramebufferObject14geometryChangeERK6QRectFS2_(
    QQuickFramebufferObject *self,
    const QRectF *newGeometry,
    const QRectF *oldGeometry) {
  static_cast<OwnQQuickFramebufferObject *>(self)->OwnQQuickFramebufferObject::geometryChange(
      *newGeometry,
      *oldGeometry);
}

//  QSGNode *QQuickFramebufferObject::updatePaintNode(QSGNode *a0,
//      UpdatePaintNodeData *a1)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_own_ZN23QQuickFramebufferObject15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickFramebufferObject *self,
    QSGNode *a0,
    QQuickItem::UpdatePaintNodeData *a1) {
  return static_cast<OwnQQuickFramebufferObject *>(self)->OwnQQuickFramebufferObject::updatePaintNode(
      a0,
      a1);
}

//  QQuickFramebufferObject::QQuickFramebufferObject(QQuickItem *parent)
//  Written by hand on 2026-12-12: the C++ object is of the Cute++ class
//  above, which fills in 'createRenderer', the function Qt leaves open.
extern "C" Q_DECL_EXPORT
QQuickFramebufferObject *ritual_ZN23QQuickFramebufferObjectC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQQuickFramebufferObject(parent);
}

//  By hand on 2026-12-16 (the ledger's P128): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQQuickFramebufferObject final
    : public CuteQQuickFramebufferObject {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQQuickFramebufferObject(CuteEnd end)
      : CuteQQuickFramebufferObject(nullptr), cuteEnd(end) {}
  ~CutePlacedQQuickFramebufferObject() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. How many bytes into it its
//  QQmlParserStatus begins is written to 'status', as 'qmlRegisterType'
//  of C++ finds it: by it QML says when the object is complete.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QQuickFramebufferObject(int *status) {
  *status = QQmlPrivate::StaticCastSelector<
      QQuickFramebufferObject, QQmlParserStatus>::cast();
  return static_cast<int>(sizeof(CutePlacedQQuickFramebufferObject));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QQuickFramebufferObject *ritual_cute_place_QQuickFramebufferObject(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQQuickFramebufferObject(
      reinterpret_cast<CutePlacedQQuickFramebufferObject::CuteEnd>(end));
}

//  a Python function taken by a CuteQQuickFramebufferObject, for the
//      function named by the key
//  Written by hand on 2026-12-12.
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickFramebufferObject(
    QQuickFramebufferObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickFramebufferObject *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickFramebufferObject, for the extra
//      method lists of the classes of Python built on it
//  Written by hand on 2026-12-12.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickFramebufferObject() {
  return &QQuickFramebufferObject::staticMetaObject;
}

#endif  // QT_CONFIG(opengl) || QT_CONFIG(opengles2) || QT_CONFIG(opengles3)
