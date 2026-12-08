//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpainteditem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpainteditem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickPaintedItemPrivate that Python can take functions over in. Every QQuickPaintedItemPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickPaintedItemPrivateCall0)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickPaintedItemPrivateCall1)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickPaintedItemPrivateCall2)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickPaintedItemPrivateCall3)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickPaintedItemPrivateCall4)(const void *, int, int *);
typedef qreal (*CuteQQuickPaintedItemPrivateCall5)(const void *, int *);
typedef qreal (*CuteQQuickPaintedItemPrivateCall6)(const void *, int *);
typedef void (*CuteQQuickPaintedItemPrivateCall7)(const void *, int *);
typedef void (*CuteQQuickPaintedItemPrivateCall8)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickPaintedItemPrivateCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickPaintedItemPrivateCall10)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickPaintedItemPrivateCall11)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickPaintedItemPrivateCall12)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickPaintedItemPrivateCall13)(const void *, bool, int *);
typedef void * (*CuteQQuickPaintedItemPrivateCall14)(const void *, int *);
typedef void (*CuteQQuickPaintedItemPrivateCall15)(const void *, int *);
typedef void (*CuteQQuickPaintedItemPrivateCall16)(const void *, int *);
typedef void (*CuteQQuickPaintedItemPrivateCall17)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPaintedItemPrivateCall18)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickPaintedItemPrivate : public QQuickPaintedItemPrivate {
public:
  using QQuickPaintedItemPrivate::QQuickPaintedItemPrivate;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[8] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[11] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall0 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall0>(taken[0]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall1 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall1>(taken[1]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::removePointerHandler(h);
  }

  //  QtPrivate::QQuickAttachedPropertyPropagator
  //      *QQuickItemPrivate::attachedPropertyPropagator_parent(const
  //      QMetaObject *attachedType)
  QtPrivate::QQuickAttachedPropertyPropagator *attachedPropertyPropagator_parent(
      const QMetaObject *attachedType) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall2 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall2>(taken[2]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall3 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall3>(taken[3]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall4 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall4>(taken[4]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall5 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall5>(taken[5]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall6 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall6>(taken[6]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall7 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall8 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickItemPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall9 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall9>(taken[9]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickItemPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall10 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall10>(taken[10]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall11 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall11>(taken[11]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall12 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall12>(taken[12]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall13 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall13>(taken[13]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall14 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall14>(taken[14]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall15 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::mirrorChange();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall16 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall17 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall17>(taken[17]);
      call(this, indent, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickPaintedItemPrivateCall18 call = reinterpret_cast<CuteQQuickPaintedItemPrivateCall18>(taken[18]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickPaintedItemPrivate::QQuickPaintedItemPrivate()
extern "C" Q_DECL_EXPORT
QQuickPaintedItemPrivate *ritual_ZN24QQuickPaintedItemPrivateC1Ev() {
  return new CuteQQuickPaintedItemPrivate();
}

//  a Python function taken by a CuteQQuickPaintedItemPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPaintedItemPrivate(
    QQuickPaintedItemPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPaintedItemPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtGui/qcolor.h>
#include <QtCore/qrect.h>

//  reads the data member QSize QQuickPaintedItemPrivate::contentsSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_24QQuickPaintedItemPrivate12contentsSize(
    QQuickPaintedItemPrivate *self) {
  return &self->contentsSize;
}

//  writes the data member QSize QQuickPaintedItemPrivate::contentsSize
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate12contentsSize(
    QQuickPaintedItemPrivate *self,
    const QSize *value) {
  self->contentsSize = *value;
}

//  reads the data member qreal QQuickPaintedItemPrivate::contentsScale
extern "C" Q_DECL_EXPORT
qreal ritual_get_24QQuickPaintedItemPrivate13contentsScale(
    QQuickPaintedItemPrivate *self) {
  return self->contentsScale;
}

//  writes the data member qreal QQuickPaintedItemPrivate::contentsScale
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate13contentsScale(
    QQuickPaintedItemPrivate *self,
    qreal value) {
  self->contentsScale = value;
}

//  reads the data member QColor QQuickPaintedItemPrivate::fillColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_24QQuickPaintedItemPrivate9fillColor(
    QQuickPaintedItemPrivate *self) {
  return &self->fillColor;
}

//  writes the data member QColor QQuickPaintedItemPrivate::fillColor
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate9fillColor(
    QQuickPaintedItemPrivate *self,
    const QColor *value) {
  self->fillColor = *value;
}

//  reads the data member QQuickPaintedItem::RenderTarget
//      QQuickPaintedItemPrivate::renderTarget
extern "C" Q_DECL_EXPORT
QQuickPaintedItem::RenderTarget ritual_get_24QQuickPaintedItemPrivate12renderTarget(
    QQuickPaintedItemPrivate *self) {
  return self->renderTarget;
}

//  writes the data member QQuickPaintedItem::RenderTarget
//      QQuickPaintedItemPrivate::renderTarget
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate12renderTarget(
    QQuickPaintedItemPrivate *self,
    QQuickPaintedItem::RenderTarget value) {
  self->renderTarget = value;
}

//  reads the data member QQuickPaintedItem::PerformanceHints
//      QQuickPaintedItemPrivate::performanceHints
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuickPaintedItemPrivate16performanceHints(
    QQuickPaintedItemPrivate *self) {
  return static_cast<int>(self->performanceHints.toInt());
}

//  writes the data member QQuickPaintedItem::PerformanceHints
//      QQuickPaintedItemPrivate::performanceHints
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate16performanceHints(
    QQuickPaintedItemPrivate *self,
    int value) {
  self->performanceHints = QFlags<QQuickPaintedItem::PerformanceHint>::fromInt(value);
}

//  reads the data member QSize QQuickPaintedItemPrivate::textureSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_24QQuickPaintedItemPrivate11textureSize(
    QQuickPaintedItemPrivate *self) {
  return &self->textureSize;
}

//  writes the data member QSize QQuickPaintedItemPrivate::textureSize
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate11textureSize(
    QQuickPaintedItemPrivate *self,
    const QSize *value) {
  self->textureSize = *value;
}

//  reads the data member QRect QQuickPaintedItemPrivate::dirtyRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_24QQuickPaintedItemPrivate9dirtyRect(
    QQuickPaintedItemPrivate *self) {
  return &self->dirtyRect;
}

//  writes the data member QRect QQuickPaintedItemPrivate::dirtyRect
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate9dirtyRect(
    QQuickPaintedItemPrivate *self,
    const QRect *value) {
  self->dirtyRect = *value;
}

//  reads the data member bool QQuickPaintedItemPrivate::opaquePainting
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickPaintedItemPrivate14opaquePainting(
    QQuickPaintedItemPrivate *self) {
  return self->opaquePainting;
}

//  writes the data member bool QQuickPaintedItemPrivate::opaquePainting
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate14opaquePainting(
    QQuickPaintedItemPrivate *self,
    bool value) {
  self->opaquePainting = value;
}

//  reads the data member bool QQuickPaintedItemPrivate::mipmap
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickPaintedItemPrivate6mipmap(
    QQuickPaintedItemPrivate *self) {
  return self->mipmap;
}

//  writes the data member bool QQuickPaintedItemPrivate::mipmap
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate6mipmap(
    QQuickPaintedItemPrivate *self,
    bool value) {
  self->mipmap = value;
}

//  reads the data member QQuickPaintedItemTextureProvider *
//      QQuickPaintedItemPrivate::textureProvider
extern "C" Q_DECL_EXPORT
QQuickPaintedItemTextureProvider *ritual_get_24QQuickPaintedItemPrivate15textureProvider(
    QQuickPaintedItemPrivate *self) {
  return self->textureProvider;
}

//  writes the data member QQuickPaintedItemTextureProvider *
//      QQuickPaintedItemPrivate::textureProvider
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate15textureProvider(
    QQuickPaintedItemPrivate *self,
    QQuickPaintedItemTextureProvider *value) {
  self->textureProvider = value;
}

//  reads the data member QSGPainterNode * QQuickPaintedItemPrivate::node
extern "C" Q_DECL_EXPORT
QSGPainterNode *ritual_get_24QQuickPaintedItemPrivate4node(
    QQuickPaintedItemPrivate *self) {
  return self->node;
}

//  writes the data member QSGPainterNode * QQuickPaintedItemPrivate::node
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPaintedItemPrivate4node(
    QQuickPaintedItemPrivate *self,
    QSGPainterNode *value) {
  self->node = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickPaintedItemPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPaintedItemPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPaintedItemPrivate>());
}
