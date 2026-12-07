//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickwindow_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickwindow.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpalette.h>
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>
#include <utility>
#include <QtQuick/QQuickItem>
#include <QtCore/QPointF>

//  A QQuickWindowPrivate that Python can take functions over in. Every QQuickWindowPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickWindowPrivateCall0)(const void *, QQuickPalette *, int *);
typedef void (*CuteQQuickWindowPrivateCall1)(const void *, const QPalette *, int *);
typedef void (*CuteQQuickWindowPrivateCall2)(const void *, int *);
typedef void (*CuteQQuickWindowPrivateCall3)(const void *, int, int, int *);
typedef void (*CuteQQuickWindowPrivateCall4)(const void *, QMouseEvent *, int *);
typedef void * (*CuteQQuickWindowPrivateCall5)(const void *, int *);
typedef const QPalette * (*CuteQQuickWindowPrivateCall6)(const void *, int *);
typedef void (*CuteQQuickWindowPrivateCall7)(const void *, bool, int *);
typedef const QRectF * (*CuteQQuickWindowPrivateCall8)(const void *, const QRectF *, int *);
typedef bool (*CuteQQuickWindowPrivateCall9)(const void *, int *);
typedef bool (*CuteQQuickWindowPrivateCall10)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickWindowPrivateCall11)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickWindowPrivate : public QQuickWindowPrivate {
public:
  using QQuickWindowPrivate::QQuickWindowPrivate;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QPalette")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16clearFocusObjectEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11FocusReasonE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate13eventReceiverEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate13windowPaletteEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate10setVisibleEb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate30participatesInLastWindowClosedEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate14treatAsVisibleEv")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickWindowPrivate::setPalette(QQuickPalette *p)
  void setPalette(QQuickPalette *p) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall0 call = reinterpret_cast<CuteQQuickWindowPrivateCall0>(taken[0]);
      call(this, p, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::setPalette(p);
  }

  //  void QQuickWindowPrivate::updateChildrenPalettes(const QPalette
  //      &parentPalette)
  void updateChildrenPalettes(const QPalette &parentPalette) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall1 call = reinterpret_cast<CuteQQuickWindowPrivateCall1>(taken[1]);
      call(this, &parentPalette, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::updateChildrenPalettes(parentPalette);
  }

  //  void QQuickWindowPrivate::clearFocusObject()
  void clearFocusObject() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall2 call = reinterpret_cast<CuteQQuickWindowPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::clearFocusObject();
  }

  //  void QQuickWindowPrivate::setFocusToTarget(FocusTarget a0,
  //      Qt::FocusReason a1)
  void setFocusToTarget(
      QWindowPrivate::FocusTarget a0,
      Qt::FocusReason a1) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall3 call = reinterpret_cast<CuteQQuickWindowPrivateCall3>(taken[3]);
      call(this, static_cast<int>(a0), static_cast<int>(a1), &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::setFocusToTarget(a0, a1);
  }

  //  void QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
  //      *event)
  void maybeSynthesizeContextMenuEvent(QMouseEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall4 call = reinterpret_cast<CuteQQuickWindowPrivateCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(event);
  }

  //  QWindow *QWindowPrivate::eventReceiver()
  QWindow *eventReceiver() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall5 call = reinterpret_cast<CuteQQuickWindowPrivateCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindow *>(given);
    }
    return QWindowPrivate::eventReceiver();
  }

  //  QPalette QWindowPrivate::windowPalette() const
  QPalette windowPalette() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall6 call = reinterpret_cast<CuteQQuickWindowPrivateCall6>(taken[6]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::windowPalette();
  }

  //  void QWindowPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall7 call = reinterpret_cast<CuteQQuickWindowPrivateCall7>(taken[7]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWindowPrivate::setVisible(visible);
  }

  //  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
  //      const
  QRectF closestAcceptableGeometry(const QRectF &rect) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall8 call = reinterpret_cast<CuteQQuickWindowPrivateCall8>(taken[8]);
      const QRectF * given = call(this, &rect, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::closestAcceptableGeometry(rect);
  }

  //  bool QWindowPrivate::participatesInLastWindowClosed() const
  bool participatesInLastWindowClosed() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall9 call = reinterpret_cast<CuteQQuickWindowPrivateCall9>(taken[9]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::participatesInLastWindowClosed();
  }

  //  bool QWindowPrivate::treatAsVisible() const
  bool treatAsVisible() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall10 call = reinterpret_cast<CuteQQuickWindowPrivateCall10>(taken[10]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::treatAsVisible();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickWindowPrivateCall11 call = reinterpret_cast<CuteQQuickWindowPrivateCall11>(taken[11]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickWindow *QQuickWindowPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_ZN19QQuickWindowPrivate6q_funcEv(
    QQuickWindowPrivate *self) {
  return self->q_func();
}

//  const QQuickWindow *QQuickWindowPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickWindow *ritual_ZNK19QQuickWindowPrivate6q_funcEv(
    const QQuickWindowPrivate *self) {
  return self->q_func();
}

//  QQuickWindowPrivate *QQuickWindowPrivate::get(QQuickWindow *c)
extern "C" Q_DECL_EXPORT
QQuickWindowPrivate *ritual_ZN19QQuickWindowPrivate3getEP12QQuickWindow(
    QQuickWindow *c) {
  return QQuickWindowPrivate::get(c);
}

//  const QQuickWindowPrivate *QQuickWindowPrivate::get(const QQuickWindow
//      *c)
extern "C" Q_DECL_EXPORT
const QQuickWindowPrivate *ritual_ZN19QQuickWindowPrivate3getEPK12QQuickWindow(
    const QQuickWindow *c) {
  return QQuickWindowPrivate::get(c);
}

//  QQuickWindowPrivate::QQuickWindowPrivate()
extern "C" Q_DECL_EXPORT
QQuickWindowPrivate *ritual_ZN19QQuickWindowPrivateC1Ev() {
  return new CuteQQuickWindowPrivate();
}

//  QQuickWindowPrivate::~QQuickWindowPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivateD1Ev(QQuickWindowPrivate *self) {
  delete self;
}

//  void QQuickWindowPrivate::setPalette(QQuickPalette *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette(
    QQuickWindowPrivate *self,
    QQuickPalette *p) {
  self->setPalette(p);
}

//  void QQuickWindowPrivate::updateWindowPalette()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate19updateWindowPaletteEv(
    QQuickWindowPrivate *self) {
  self->updateWindowPalette();
}

//  void QQuickWindowPrivate::updateChildrenPalettes(const QPalette
//      &parentPalette)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QPalette(
    QQuickWindowPrivate *self,
    const QPalette *parentPalette) {
  self->updateChildrenPalettes(*parentPalette);
}

//  void QQuickWindowPrivate::init(QQuickWindow *a0, QQuickRenderControl
//      *control)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate4initEP12QQuickWindowP19QQuickRenderControl(
    QQuickWindowPrivate *self,
    QQuickWindow *a0,
    QQuickRenderControl *control) {
  self->init(a0, control);
}

//  QQmlListProperty<QObject> QQuickWindowPrivate::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN19QQuickWindowPrivate4dataEv(
    QQuickWindowPrivate *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  QQuickDeliveryAgentPrivate *QQuickWindowPrivate::deliveryAgentPrivate()
//      const
extern "C" Q_DECL_EXPORT
QQuickDeliveryAgentPrivate *ritual_ZNK19QQuickWindowPrivate20deliveryAgentPrivateEv(
    const QQuickWindowPrivate *self) {
  return self->deliveryAgentPrivate();
}

#if QT_CONFIG(cursor)
//  void QQuickWindowPrivate::updateCursor(const QPointF &scenePos,
//      QQuickItem *rootItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate12updateCursorERK7QPointFP10QQuickItem(
    QQuickWindowPrivate *self,
    const QPointF *scenePos,
    QQuickItem *rootItem) {
  self->updateCursor(*scenePos, rootItem);
}
#endif  // QT_CONFIG(cursor)

#if QT_CONFIG(cursor)
//  std::pair<QQuickItem *, QQuickPointerHandler *>
//      QQuickWindowPrivate::findCursorItemAndHandler(QQuickItem *item, const
//      QPointF &localPos, const QPointF &scenePos) const
extern "C" Q_DECL_EXPORT
std::pair<QQuickItem *, QQuickPointerHandler *> *ritual_ZNK19QQuickWindowPrivate24findCursorItemAndHandlerEP10QQuickItemRK7QPointFS4_(
    const QQuickWindowPrivate *self,
    QQuickItem *item,
    const QPointF *localPos,
    const QPointF *scenePos) {
  return new std::pair<QQuickItem *, QQuickPointerHandler *>(
      self->findCursorItemAndHandler(
          item,
          *localPos,
          *scenePos));
}
#endif  // QT_CONFIG(cursor)

//  void QQuickWindowPrivate::clearFocusObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate16clearFocusObjectEv(
    QQuickWindowPrivate *self) {
  self->clearFocusObject();
}

//  void QQuickWindowPrivate::setFocusToTarget(FocusTarget a0,
//      Qt::FocusReason a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate16setFocusToTargetEN14QWindowPrivate11FocusTargetEN2Qt11FocusReasonE(
    QQuickWindowPrivate *self,
    QWindowPrivate::FocusTarget a0,
    Qt::FocusReason a1) {
  self->setFocusToTarget(a0, a1);
}

//  void QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent(
    QQuickWindowPrivate *self,
    QMouseEvent *event) {
  self->maybeSynthesizeContextMenuEvent(event);
}

//  void QQuickWindowPrivate::dirtyItem(QQuickItem *item, bool maySkipUpdate)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate9dirtyItemEP10QQuickItemb(
    QQuickWindowPrivate *self,
    QQuickItem *item,
    bool maySkipUpdate) {
  self->dirtyItem(item, maySkipUpdate);
}

//  void QQuickWindowPrivate::cleanup(QSGNode *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate7cleanupEP7QSGNode(
    QQuickWindowPrivate *self,
    QSGNode *a0) {
  self->cleanup(a0);
}

//  void QQuickWindowPrivate::ensureCustomRenderTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate24ensureCustomRenderTargetEv(
    QQuickWindowPrivate *self) {
  self->ensureCustomRenderTarget();
}

//  void QQuickWindowPrivate::setCustomCommandBuffer(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate22setCustomCommandBufferEP17QRhiCommandBuffer(
    QQuickWindowPrivate *self,
    QRhiCommandBuffer *cb) {
  self->setCustomCommandBuffer(cb);
}

//  void QQuickWindowPrivate::polishItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate11polishItemsEv(
    QQuickWindowPrivate *self) {
  self->polishItems();
}

//  void QQuickWindowPrivate::forcePolish()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate11forcePolishEv(
    QQuickWindowPrivate *self) {
  self->forcePolish();
}

//  void QQuickWindowPrivate::invalidateFontData(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate18invalidateFontDataEP10QQuickItem(
    QQuickWindowPrivate *self,
    QQuickItem *item) {
  self->invalidateFontData(item);
}

//  void QQuickWindowPrivate::syncSceneGraph()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate14syncSceneGraphEv(
    QQuickWindowPrivate *self) {
  self->syncSceneGraph();
}

//  void QQuickWindowPrivate::renderSceneGraph()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate16renderSceneGraphEv(
    QQuickWindowPrivate *self) {
  self->renderSceneGraph();
}

//  bool QQuickWindowPrivate::isRenderable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuickWindowPrivate12isRenderableEv(
    const QQuickWindowPrivate *self) {
  return self->isRenderable();
}

//  bool QQuickWindowPrivate::emitError(QQuickWindow::SceneGraphError error,
//      const QString &msg)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickWindowPrivate9emitErrorEN12QQuickWindow15SceneGraphErrorERK7QString(
    QQuickWindowPrivate *self,
    QQuickWindow::SceneGraphError error,
    const QString *msg) {
  return self->emitError(error, *msg);
}

//  QSGTexture *QQuickWindowPrivate::createTextureFromNativeTexture(quint64
//      nativeObjectHandle, int nativeLayoutOrState, uint nativeFormat, const
//      QSize &size, QQuickWindow::CreateTextureOptions options,
//      TextureFromNativeTextureFlags flags) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK19QQuickWindowPrivate30createTextureFromNativeTextureEyijRK5QSize6QFlagsIN12QQuickWindow19CreateTextureOptionEES3_INS_28TextureFromNativeTextureFlagEE(
    const QQuickWindowPrivate *self,
    quint64 nativeObjectHandle,
    int nativeLayoutOrState,
    uint nativeFormat,
    const QSize *size,
    int options,
    int flags) {
  return self->createTextureFromNativeTexture(
      nativeObjectHandle,
      nativeLayoutOrState,
      nativeFormat,
      *size,
      QFlags<QQuickWindow::CreateTextureOption>::fromInt(options),
      QFlags<QQuickWindowPrivate::TextureFromNativeTextureFlag>::fromInt(flags));
}

//  QSGTexture *QQuickWindowPrivate::createTextureFromNativeTexture(quint64
//      nativeObjectHandle, int nativeLayoutOrState, const QSize &size,
//      QQuickWindow::CreateTextureOptions options,
//      TextureFromNativeTextureFlags flags) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK19QQuickWindowPrivate30createTextureFromNativeTextureEyiRK5QSize6QFlagsIN12QQuickWindow19CreateTextureOptionEES3_INS_28TextureFromNativeTextureFlagEE(
    const QQuickWindowPrivate *self,
    quint64 nativeObjectHandle,
    int nativeLayoutOrState,
    const QSize *size,
    int options,
    int flags) {
  return self->createTextureFromNativeTexture(
      nativeObjectHandle,
      nativeLayoutOrState,
      *size,
      QFlags<QQuickWindow::CreateTextureOption>::fromInt(options),
      QFlags<QQuickWindowPrivate::TextureFromNativeTextureFlag>::fromInt(flags));
}

//  void QQuickWindowPrivate::updateDirtyNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate16updateDirtyNodesEv(
    QQuickWindowPrivate *self) {
  self->updateDirtyNodes();
}

//  void QQuickWindowPrivate::cleanupNodes()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate12cleanupNodesEv(
    QQuickWindowPrivate *self) {
  self->cleanupNodes();
}

//  void QQuickWindowPrivate::cleanupNodesOnShutdown()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate22cleanupNodesOnShutdownEv(
    QQuickWindowPrivate *self) {
  self->cleanupNodesOnShutdown();
}

//  void QQuickWindowPrivate::updateDirtyNode(QQuickItem *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate15updateDirtyNodeEP10QQuickItem(
    QQuickWindowPrivate *self,
    QQuickItem *a0) {
  self->updateDirtyNode(a0);
}

//  void QQuickWindowPrivate::fireFrameSwapped()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate16fireFrameSwappedEv(
    QQuickWindowPrivate *self) {
  self->fireFrameSwapped();
}

//  void QQuickWindowPrivate::fireAboutToStop()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate15fireAboutToStopEv(
    QQuickWindowPrivate *self) {
  self->fireAboutToStop();
}

//  void QQuickWindowPrivate::updateChildWindowStackingOrder(QQuickItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate30updateChildWindowStackingOrderEP10QQuickItem(
    QQuickWindowPrivate *self,
    QQuickItem *item) {
  self->updateChildWindowStackingOrder(item);
}

//  int QQuickWindowPrivate::multiViewCount()
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQuickWindowPrivate14multiViewCountEv(
    QQuickWindowPrivate *self) {
  return self->multiViewCount();
}

//  QRhiRenderTarget *QQuickWindowPrivate::activeCustomRhiRenderTarget()
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_ZN19QQuickWindowPrivate27activeCustomRhiRenderTargetEv(
    QQuickWindowPrivate *self) {
  return self->activeCustomRhiRenderTarget();
}

//  void QQuickWindowPrivate::data_append(QQmlListProperty<QObject> *a0,
//      QObject *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate11data_appendEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *a0,
    QObject *a1) {
  QQuickWindowPrivate::data_append(a0, a1);
}

//  qsizetype QQuickWindowPrivate::data_count(QQmlListProperty<QObject> *a0)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QQuickWindowPrivate10data_countEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  return QQuickWindowPrivate::data_count(a0);
}

//  QObject *QQuickWindowPrivate::data_at(QQmlListProperty<QObject> *a0,
//      qsizetype a1)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN19QQuickWindowPrivate7data_atEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *a0,
    qsizetype a1) {
  return QQuickWindowPrivate::data_at(a0, a1);
}

//  void QQuickWindowPrivate::data_clear(QQmlListProperty<QObject> *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate10data_clearEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  QQuickWindowPrivate::data_clear(a0);
}

//  void QQuickWindowPrivate::data_removeLast(QQmlListProperty<QObject> *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate15data_removeLastEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  QQuickWindowPrivate::data_removeLast(a0);
}

//  void QQuickWindowPrivate::rhiCreationFailureMessage(const QString
//      &backendName, QString *translatedMessage, QString
//      *untranslatedMessage)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate25rhiCreationFailureMessageERK7QStringPS0_S3_(
    const QString *backendName,
    QString *translatedMessage,
    QString *untranslatedMessage) {
  QQuickWindowPrivate::rhiCreationFailureMessage(
      *backendName,
      translatedMessage,
      untranslatedMessage);
}

//  void QQuickWindowPrivate::emitBeforeRenderPassRecording(void *ud)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate29emitBeforeRenderPassRecordingEPv(
    void *ud) {
  QQuickWindowPrivate::emitBeforeRenderPassRecording(ud);
}

//  void QQuickWindowPrivate::emitAfterRenderPassRecording(void *ud)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate28emitAfterRenderPassRecordingEPv(
    void *ud) {
  QQuickWindowPrivate::emitAfterRenderPassRecording(ud);
}

//  void QQuickWindowPrivate::runAndClearJobs(QList<QRunnable *> *jobs)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate15runAndClearJobsEP5QListIP9QRunnableE(
    QQuickWindowPrivate *self,
    QList<QRunnable *> *jobs) {
  self->runAndClearJobs(jobs);
}

//  QOpenGLContext *QQuickWindowPrivate::openglContext()
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_ZN19QQuickWindowPrivate13openglContextEv(
    QQuickWindowPrivate *self) {
  return self->openglContext();
}

//  void QQuickWindowPrivate::cleanupNodesOnShutdown(QQuickItem *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate22cleanupNodesOnShutdownEP10QQuickItem(
    QQuickItem *a0) {
  QQuickWindowPrivate::cleanupNodesOnShutdown(a0);
}

//  a Python function taken by a CuteQQuickWindowPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWindowPrivate(
    QQuickWindowPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWindowPrivate *>(self)->take(key, call);
}

//  void QQuickWindowPrivate::setPalette(QQuickPalette *p)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette(
    QQuickWindowPrivate *self,
    QQuickPalette *p) {
  self->QQuickWindowPrivate::setPalette(p);
}

//  void QQuickWindowPrivate::updateChildrenPalettes(const QPalette
//      &parentPalette)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QPalette(
    QQuickWindowPrivate *self,
    const QPalette *parentPalette) {
  self->QQuickWindowPrivate::updateChildrenPalettes(*parentPalette);
}

//  void QQuickWindowPrivate::clearFocusObject()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickWindowPrivate16clearFocusObjectEv(
    QQuickWindowPrivate *self) {
  self->QQuickWindowPrivate::clearFocusObject();
}

//  void QQuickWindowPrivate::setFocusToTarget(FocusTarget a0,
//      Qt::FocusReason a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickWindowPrivate16setFocusToTargetEN14QWindowPrivate11FocusTargetEN2Qt11FocusReasonE(
    QQuickWindowPrivate *self,
    QWindowPrivate::FocusTarget a0,
    Qt::FocusReason a1) {
  self->QQuickWindowPrivate::setFocusToTarget(a0, a1);
}

//  void QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent(
    QQuickWindowPrivate *self,
    QMouseEvent *event) {
  self->QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(event);
}

//  a QQmlListProperty<QObject> a ritual of QQuickWindowPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickWindowPrivate__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

//  a std::pair<QQuickItem *, QQuickPointerHandler *> a ritual of
//      QQuickWindowPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickWindowPrivate__std_pair_QQuickItem_QQuickPointerHandler(
    std::pair<QQuickItem *, QQuickPointerHandler *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/qquickitem.h>
#include <QtQuick/qsgnode.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qcolor.h>
#include <QtQuick/qquickrendertarget.h>
#include <QtQuick/qquickgraphicsdevice.h>
#include <QtQuick/qquickgraphicsconfiguration.h>
#include <QtCore/qrunnable.h>
#include <QtCore/qlist.h>

//  reads the data member QQuickRootItem * QQuickWindowPrivate::contentItem
extern "C" Q_DECL_EXPORT
QQuickRootItem *ritual_get_19QQuickWindowPrivate11contentItem(
    QQuickWindowPrivate *self) {
  return self->contentItem;
}

//  writes the data member QQuickRootItem * QQuickWindowPrivate::contentItem
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate11contentItem(
    QQuickWindowPrivate *self,
    QQuickRootItem *value) {
  self->contentItem = value;
}

//  reads the data member QQuickDeliveryAgent *
//      QQuickWindowPrivate::deliveryAgent
extern "C" Q_DECL_EXPORT
QQuickDeliveryAgent *ritual_get_19QQuickWindowPrivate13deliveryAgent(
    QQuickWindowPrivate *self) {
  return self->deliveryAgent;
}

//  writes the data member QQuickDeliveryAgent *
//      QQuickWindowPrivate::deliveryAgent
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate13deliveryAgent(
    QQuickWindowPrivate *self,
    QQuickDeliveryAgent *value) {
  self->deliveryAgent = value;
}

#if QT_CONFIG(cursor)
//  reads the data member QQuickItem * QQuickWindowPrivate::cursorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_19QQuickWindowPrivate10cursorItem(
    QQuickWindowPrivate *self) {
  return self->cursorItem;
}
#endif  // QT_CONFIG(cursor)

#if QT_CONFIG(cursor)
//  writes the data member QQuickItem * QQuickWindowPrivate::cursorItem
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate10cursorItem(
    QQuickWindowPrivate *self,
    QQuickItem *value) {
  self->cursorItem = value;
}
#endif  // QT_CONFIG(cursor)

#if QT_CONFIG(cursor)
//  reads the data member QQuickPointerHandler *
//      QQuickWindowPrivate::cursorHandler
extern "C" Q_DECL_EXPORT
QQuickPointerHandler *ritual_get_19QQuickWindowPrivate13cursorHandler(
    QQuickWindowPrivate *self) {
  return self->cursorHandler;
}
#endif  // QT_CONFIG(cursor)

#if QT_CONFIG(cursor)
//  writes the data member QQuickPointerHandler *
//      QQuickWindowPrivate::cursorHandler
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate13cursorHandler(
    QQuickWindowPrivate *self,
    QQuickPointerHandler *value) {
  self->cursorHandler = value;
}
#endif  // QT_CONFIG(cursor)

//  reads the data member QQuickItem::UpdatePaintNodeData
//      QQuickWindowPrivate::updatePaintNodeData
extern "C" Q_DECL_EXPORT
QQuickItem::UpdatePaintNodeData *ritual_get_19QQuickWindowPrivate19updatePaintNodeData(
    QQuickWindowPrivate *self) {
  return &self->updatePaintNodeData;
}

//  writes the data member QQuickItem::UpdatePaintNodeData
//      QQuickWindowPrivate::updatePaintNodeData
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate19updatePaintNodeData(
    QQuickWindowPrivate *self,
    const QQuickItem::UpdatePaintNodeData *value) {
  self->updatePaintNodeData = *value;
}

//  reads the data member QQuickItem * QQuickWindowPrivate::dirtyItemList
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_19QQuickWindowPrivate13dirtyItemList(
    QQuickWindowPrivate *self) {
  return self->dirtyItemList;
}

//  writes the data member QQuickItem * QQuickWindowPrivate::dirtyItemList
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate13dirtyItemList(
    QQuickWindowPrivate *self,
    QQuickItem *value) {
  self->dirtyItemList = value;
}

//  reads the data member QList<QSGNode *>
//      QQuickWindowPrivate::cleanupNodeList
extern "C" Q_DECL_EXPORT
QList<QSGNode *> *ritual_get_19QQuickWindowPrivate15cleanupNodeList(
    QQuickWindowPrivate *self) {
  return &self->cleanupNodeList;
}

//  writes the data member QList<QSGNode *>
//      QQuickWindowPrivate::cleanupNodeList
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate15cleanupNodeList(
    QQuickWindowPrivate *self,
    const QList<QSGNode *> *value) {
  self->cleanupNodeList = *value;
}

//  reads the data member QList<QQuickItem *>
//      QQuickWindowPrivate::itemsToPolish
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_19QQuickWindowPrivate13itemsToPolish(
    QQuickWindowPrivate *self) {
  return &self->itemsToPolish;
}

//  writes the data member QList<QQuickItem *>
//      QQuickWindowPrivate::itemsToPolish
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate13itemsToPolish(
    QQuickWindowPrivate *self,
    const QList<QQuickItem *> *value) {
  self->itemsToPolish = *value;
}

//  reads the data member qreal
//      QQuickWindowPrivate::lastReportedItemDevicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QQuickWindowPrivate32lastReportedItemDevicePixelRatio(
    QQuickWindowPrivate *self) {
  return self->lastReportedItemDevicePixelRatio;
}

//  writes the data member qreal
//      QQuickWindowPrivate::lastReportedItemDevicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate32lastReportedItemDevicePixelRatio(
    QQuickWindowPrivate *self,
    qreal value) {
  self->lastReportedItemDevicePixelRatio = value;
}

//  reads the data member QMetaObject::Connection
//      QQuickWindowPrivate::physicalDpiChangedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_19QQuickWindowPrivate28physicalDpiChangedConnection(
    QQuickWindowPrivate *self) {
  return &self->physicalDpiChangedConnection;
}

//  writes the data member QMetaObject::Connection
//      QQuickWindowPrivate::physicalDpiChangedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate28physicalDpiChangedConnection(
    QQuickWindowPrivate *self,
    const QMetaObject::Connection *value) {
  self->physicalDpiChangedConnection = *value;
}

//  reads the data member bool
//      QQuickWindowPrivate::needsChildWindowStackingOrderUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickWindowPrivate35needsChildWindowStackingOrderUpdate(
    QQuickWindowPrivate *self) {
  return self->needsChildWindowStackingOrderUpdate;
}

//  writes the data member bool
//      QQuickWindowPrivate::needsChildWindowStackingOrderUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate35needsChildWindowStackingOrderUpdate(
    QQuickWindowPrivate *self,
    bool value) {
  self->needsChildWindowStackingOrderUpdate = value;
}

//  reads the data member QSGRenderContext * QQuickWindowPrivate::context
extern "C" Q_DECL_EXPORT
QSGRenderContext *ritual_get_19QQuickWindowPrivate7context(
    QQuickWindowPrivate *self) {
  return self->context;
}

//  writes the data member QSGRenderContext * QQuickWindowPrivate::context
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate7context(
    QQuickWindowPrivate *self,
    QSGRenderContext *value) {
  self->context = value;
}

//  reads the data member QSGRenderer * QQuickWindowPrivate::renderer
extern "C" Q_DECL_EXPORT
QSGRenderer *ritual_get_19QQuickWindowPrivate8renderer(
    QQuickWindowPrivate *self) {
  return self->renderer;
}

//  writes the data member QSGRenderer * QQuickWindowPrivate::renderer
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate8renderer(
    QQuickWindowPrivate *self,
    QSGRenderer *value) {
  self->renderer = value;
}

//  reads the data member QByteArray QQuickWindowPrivate::visualizationMode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QQuickWindowPrivate17visualizationMode(
    QQuickWindowPrivate *self) {
  return &self->visualizationMode;
}

//  writes the data member QByteArray QQuickWindowPrivate::visualizationMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate17visualizationMode(
    QQuickWindowPrivate *self,
    const QByteArray *value) {
  self->visualizationMode = *value;
}

//  reads the data member QSGRenderLoop * QQuickWindowPrivate::windowManager
extern "C" Q_DECL_EXPORT
QSGRenderLoop *ritual_get_19QQuickWindowPrivate13windowManager(
    QQuickWindowPrivate *self) {
  return self->windowManager;
}

//  writes the data member QSGRenderLoop * QQuickWindowPrivate::windowManager
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate13windowManager(
    QQuickWindowPrivate *self,
    QSGRenderLoop *value) {
  self->windowManager = value;
}

//  reads the data member QQuickRenderControl *
//      QQuickWindowPrivate::renderControl
extern "C" Q_DECL_EXPORT
QQuickRenderControl *ritual_get_19QQuickWindowPrivate13renderControl(
    QQuickWindowPrivate *self) {
  return self->renderControl;
}

//  writes the data member QQuickRenderControl *
//      QQuickWindowPrivate::renderControl
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate13renderControl(
    QQuickWindowPrivate *self,
    QQuickRenderControl *value) {
  self->renderControl = value;
}

//  reads the data member QColor QQuickWindowPrivate::clearColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QQuickWindowPrivate10clearColor(
    QQuickWindowPrivate *self) {
  return &self->clearColor;
}

//  writes the data member QColor QQuickWindowPrivate::clearColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate10clearColor(
    QQuickWindowPrivate *self,
    const QColor *value) {
  self->clearColor = *value;
}

//  reads the data member uint QQuickWindowPrivate::persistentGraphics
extern "C" Q_DECL_EXPORT
uint ritual_get_19QQuickWindowPrivate18persistentGraphics(
    QQuickWindowPrivate *self) {
  return self->persistentGraphics;
}

//  writes the data member uint QQuickWindowPrivate::persistentGraphics
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate18persistentGraphics(
    QQuickWindowPrivate *self,
    uint value) {
  self->persistentGraphics = value;
}

//  reads the data member uint QQuickWindowPrivate::persistentSceneGraph
extern "C" Q_DECL_EXPORT
uint ritual_get_19QQuickWindowPrivate20persistentSceneGraph(
    QQuickWindowPrivate *self) {
  return self->persistentSceneGraph;
}

//  writes the data member uint QQuickWindowPrivate::persistentSceneGraph
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate20persistentSceneGraph(
    QQuickWindowPrivate *self,
    uint value) {
  self->persistentSceneGraph = value;
}

//  reads the data member uint QQuickWindowPrivate::inDestructor
extern "C" Q_DECL_EXPORT
uint ritual_get_19QQuickWindowPrivate12inDestructor(
    QQuickWindowPrivate *self) {
  return self->inDestructor;
}

//  writes the data member uint QQuickWindowPrivate::inDestructor
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate12inDestructor(
    QQuickWindowPrivate *self,
    uint value) {
  self->inDestructor = value;
}

//  reads the data member QQuickRenderTarget
//      QQuickWindowPrivate::customRenderTarget
extern "C" Q_DECL_EXPORT
QQuickRenderTarget *ritual_get_19QQuickWindowPrivate18customRenderTarget(
    QQuickWindowPrivate *self) {
  return &self->customRenderTarget;
}

//  writes the data member QQuickRenderTarget
//      QQuickWindowPrivate::customRenderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate18customRenderTarget(
    QQuickWindowPrivate *self,
    const QQuickRenderTarget *value) {
  self->customRenderTarget = *value;
}

//  reads the data member QQuickGraphicsDevice
//      QQuickWindowPrivate::customDeviceObjects
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevice *ritual_get_19QQuickWindowPrivate19customDeviceObjects(
    QQuickWindowPrivate *self) {
  return &self->customDeviceObjects;
}

//  writes the data member QQuickGraphicsDevice
//      QQuickWindowPrivate::customDeviceObjects
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate19customDeviceObjects(
    QQuickWindowPrivate *self,
    const QQuickGraphicsDevice *value) {
  self->customDeviceObjects = *value;
}

//  reads the data member QQuickGraphicsConfiguration
//      QQuickWindowPrivate::graphicsConfig
extern "C" Q_DECL_EXPORT
QQuickGraphicsConfiguration *ritual_get_19QQuickWindowPrivate14graphicsConfig(
    QQuickWindowPrivate *self) {
  return &self->graphicsConfig;
}

//  writes the data member QQuickGraphicsConfiguration
//      QQuickWindowPrivate::graphicsConfig
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate14graphicsConfig(
    QQuickWindowPrivate *self,
    const QQuickGraphicsConfiguration *value) {
  self->graphicsConfig = *value;
}

//  reads the data member QQuickWindowIncubationController *
//      QQuickWindowPrivate::incubationController
extern "C" Q_DECL_EXPORT
QQuickWindowIncubationController *ritual_get_19QQuickWindowPrivate20incubationController(
    QQuickWindowPrivate *self) {
  return self->incubationController;
}

//  writes the data member QQuickWindowIncubationController *
//      QQuickWindowPrivate::incubationController
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate20incubationController(
    QQuickWindowPrivate *self,
    QQuickWindowIncubationController *value) {
  self->incubationController = value;
}

//  reads the data member QList<QRunnable *>
//      QQuickWindowPrivate::beforeSynchronizingJobs
extern "C" Q_DECL_EXPORT
QList<QRunnable *> *ritual_get_19QQuickWindowPrivate23beforeSynchronizingJobs(
    QQuickWindowPrivate *self) {
  return &self->beforeSynchronizingJobs;
}

//  writes the data member QList<QRunnable *>
//      QQuickWindowPrivate::beforeSynchronizingJobs
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate23beforeSynchronizingJobs(
    QQuickWindowPrivate *self,
    const QList<QRunnable *> *value) {
  self->beforeSynchronizingJobs = *value;
}

//  reads the data member QList<QRunnable *>
//      QQuickWindowPrivate::afterSynchronizingJobs
extern "C" Q_DECL_EXPORT
QList<QRunnable *> *ritual_get_19QQuickWindowPrivate22afterSynchronizingJobs(
    QQuickWindowPrivate *self) {
  return &self->afterSynchronizingJobs;
}

//  writes the data member QList<QRunnable *>
//      QQuickWindowPrivate::afterSynchronizingJobs
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate22afterSynchronizingJobs(
    QQuickWindowPrivate *self,
    const QList<QRunnable *> *value) {
  self->afterSynchronizingJobs = *value;
}

//  reads the data member QList<QRunnable *>
//      QQuickWindowPrivate::beforeRenderingJobs
extern "C" Q_DECL_EXPORT
QList<QRunnable *> *ritual_get_19QQuickWindowPrivate19beforeRenderingJobs(
    QQuickWindowPrivate *self) {
  return &self->beforeRenderingJobs;
}

//  writes the data member QList<QRunnable *>
//      QQuickWindowPrivate::beforeRenderingJobs
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate19beforeRenderingJobs(
    QQuickWindowPrivate *self,
    const QList<QRunnable *> *value) {
  self->beforeRenderingJobs = *value;
}

//  reads the data member QList<QRunnable *>
//      QQuickWindowPrivate::afterRenderingJobs
extern "C" Q_DECL_EXPORT
QList<QRunnable *> *ritual_get_19QQuickWindowPrivate18afterRenderingJobs(
    QQuickWindowPrivate *self) {
  return &self->afterRenderingJobs;
}

//  writes the data member QList<QRunnable *>
//      QQuickWindowPrivate::afterRenderingJobs
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate18afterRenderingJobs(
    QQuickWindowPrivate *self,
    const QList<QRunnable *> *value) {
  self->afterRenderingJobs = *value;
}

//  reads the data member QList<QRunnable *>
//      QQuickWindowPrivate::afterSwapJobs
extern "C" Q_DECL_EXPORT
QList<QRunnable *> *ritual_get_19QQuickWindowPrivate13afterSwapJobs(
    QQuickWindowPrivate *self) {
  return &self->afterSwapJobs;
}

//  writes the data member QList<QRunnable *>
//      QQuickWindowPrivate::afterSwapJobs
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate13afterSwapJobs(
    QQuickWindowPrivate *self,
    const QList<QRunnable *> *value) {
  self->afterSwapJobs = *value;
}

//  reads the data member QQuickWindow::GraphicsStateInfo
//      QQuickWindowPrivate::rhiStateInfo
extern "C" Q_DECL_EXPORT
QQuickWindow::GraphicsStateInfo *ritual_get_19QQuickWindowPrivate12rhiStateInfo(
    QQuickWindowPrivate *self) {
  return &self->rhiStateInfo;
}

//  writes the data member QQuickWindow::GraphicsStateInfo
//      QQuickWindowPrivate::rhiStateInfo
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate12rhiStateInfo(
    QQuickWindowPrivate *self,
    const QQuickWindow::GraphicsStateInfo *value) {
  self->rhiStateInfo = *value;
}

//  reads the data member QRhi * QQuickWindowPrivate::rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_19QQuickWindowPrivate3rhi(QQuickWindowPrivate *self) {
  return self->rhi;
}

//  writes the data member QRhi * QQuickWindowPrivate::rhi
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate3rhi(
    QQuickWindowPrivate *self,
    QRhi *value) {
  self->rhi = value;
}

//  reads the data member QRhiSwapChain * QQuickWindowPrivate::swapchain
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_get_19QQuickWindowPrivate9swapchain(
    QQuickWindowPrivate *self) {
  return self->swapchain;
}

//  writes the data member QRhiSwapChain * QQuickWindowPrivate::swapchain
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate9swapchain(
    QQuickWindowPrivate *self,
    QRhiSwapChain *value) {
  self->swapchain = value;
}

//  reads the data member QRhiRenderBuffer *
//      QQuickWindowPrivate::depthStencilForSwapchain
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_19QQuickWindowPrivate24depthStencilForSwapchain(
    QQuickWindowPrivate *self) {
  return self->depthStencilForSwapchain;
}

//  writes the data member QRhiRenderBuffer *
//      QQuickWindowPrivate::depthStencilForSwapchain
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate24depthStencilForSwapchain(
    QQuickWindowPrivate *self,
    QRhiRenderBuffer *value) {
  self->depthStencilForSwapchain = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QQuickWindowPrivate::rpDescForSwapchain
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_19QQuickWindowPrivate18rpDescForSwapchain(
    QQuickWindowPrivate *self) {
  return self->rpDescForSwapchain;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QQuickWindowPrivate::rpDescForSwapchain
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate18rpDescForSwapchain(
    QQuickWindowPrivate *self,
    QRhiRenderPassDescriptor *value) {
  self->rpDescForSwapchain = value;
}

//  reads the data member uint QQuickWindowPrivate::hasActiveSwapchain
extern "C" Q_DECL_EXPORT
uint ritual_get_19QQuickWindowPrivate18hasActiveSwapchain(
    QQuickWindowPrivate *self) {
  return self->hasActiveSwapchain;
}

//  writes the data member uint QQuickWindowPrivate::hasActiveSwapchain
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate18hasActiveSwapchain(
    QQuickWindowPrivate *self,
    uint value) {
  self->hasActiveSwapchain = value;
}

//  reads the data member uint QQuickWindowPrivate::hasRenderableSwapchain
extern "C" Q_DECL_EXPORT
uint ritual_get_19QQuickWindowPrivate22hasRenderableSwapchain(
    QQuickWindowPrivate *self) {
  return self->hasRenderableSwapchain;
}

//  writes the data member uint QQuickWindowPrivate::hasRenderableSwapchain
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate22hasRenderableSwapchain(
    QQuickWindowPrivate *self,
    uint value) {
  self->hasRenderableSwapchain = value;
}

//  reads the data member uint
//      QQuickWindowPrivate::swapchainJustBecameRenderable
extern "C" Q_DECL_EXPORT
uint ritual_get_19QQuickWindowPrivate29swapchainJustBecameRenderable(
    QQuickWindowPrivate *self) {
  return self->swapchainJustBecameRenderable;
}

//  writes the data member uint
//      QQuickWindowPrivate::swapchainJustBecameRenderable
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate29swapchainJustBecameRenderable(
    QQuickWindowPrivate *self,
    uint value) {
  self->swapchainJustBecameRenderable = value;
}

//  reads the data member uint QQuickWindowPrivate::updatesEnabled
extern "C" Q_DECL_EXPORT
uint ritual_get_19QQuickWindowPrivate14updatesEnabled(
    QQuickWindowPrivate *self) {
  return self->updatesEnabled;
}

//  writes the data member uint QQuickWindowPrivate::updatesEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate14updatesEnabled(
    QQuickWindowPrivate *self,
    uint value) {
  self->updatesEnabled = value;
}

//  reads the data member bool QQuickWindowPrivate::pendingFontUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickWindowPrivate17pendingFontUpdate(
    QQuickWindowPrivate *self) {
  return self->pendingFontUpdate;
}

//  writes the data member bool QQuickWindowPrivate::pendingFontUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate17pendingFontUpdate(
    QQuickWindowPrivate *self,
    bool value) {
  self->pendingFontUpdate = value;
}

//  reads the data member bool QQuickWindowPrivate::windowEventDispatch
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickWindowPrivate19windowEventDispatch(
    QQuickWindowPrivate *self) {
  return self->windowEventDispatch;
}

//  writes the data member bool QQuickWindowPrivate::windowEventDispatch
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate19windowEventDispatch(
    QQuickWindowPrivate *self,
    bool value) {
  self->windowEventDispatch = value;
}

//  reads the data member bool
//      QQuickWindowPrivate::rmbContextMenuEventEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickWindowPrivate26rmbContextMenuEventEnabled(
    QQuickWindowPrivate *self) {
  return self->rmbContextMenuEventEnabled;
}

//  writes the data member bool
//      QQuickWindowPrivate::rmbContextMenuEventEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate26rmbContextMenuEventEnabled(
    QQuickWindowPrivate *self,
    bool value) {
  self->rmbContextMenuEventEnabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<QQuickItem *>
//      QQuickWindowPrivate::parentlessItems
extern "C" Q_DECL_EXPORT
QSet<QQuickItem *> *ritual_get_19QQuickWindowPrivate15parentlessItems(
    QQuickWindowPrivate *self) {
  return &self->parentlessItems;
}

//  writes the data member QSet<QQuickItem *>
//      QQuickWindowPrivate::parentlessItems
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate15parentlessItems(
    QQuickWindowPrivate *self,
    const QSet<QQuickItem *> *value) {
  self->parentlessItems = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/private/qquickpalette_p.h>

//  reads the data member QPointer<QQuickPalette>
//      QQuickWindowPrivate::windowPaletteRef
extern "C" Q_DECL_EXPORT
QQuickPalette *ritual_get_19QQuickWindowPrivate16windowPaletteRef(
    QQuickWindowPrivate *self) {
  return (self->windowPaletteRef).data();
}

//  writes the data member QPointer<QQuickPalette>
//      QQuickWindowPrivate::windowPaletteRef
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate16windowPaletteRef(
    QQuickWindowPrivate *self,
    QQuickPalette *value) {
  self->windowPaletteRef = QPointer<QQuickPalette>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickWindowPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWindowPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickWindowPrivate>());
}
