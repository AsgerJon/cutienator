//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimatedsprite_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_sprite)
#if QT_CONFIG(quick_sprite)
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_sprite)
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimatedsprite_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimatedsprite_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickAnimatedSpritePrivate that Python can take functions over in. Every QQuickAnimatedSpritePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickAnimatedSpritePrivateCall0)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickAnimatedSpritePrivateCall1)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickAnimatedSpritePrivateCall2)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickAnimatedSpritePrivateCall3)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickAnimatedSpritePrivateCall4)(const void *, int, int *);
typedef qreal (*CuteQQuickAnimatedSpritePrivateCall5)(const void *, int *);
typedef qreal (*CuteQQuickAnimatedSpritePrivateCall6)(const void *, int *);
typedef void (*CuteQQuickAnimatedSpritePrivateCall7)(const void *, int *);
typedef void (*CuteQQuickAnimatedSpritePrivateCall8)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickAnimatedSpritePrivateCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickAnimatedSpritePrivateCall10)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickAnimatedSpritePrivateCall11)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickAnimatedSpritePrivateCall12)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickAnimatedSpritePrivateCall13)(const void *, bool, int *);
typedef void * (*CuteQQuickAnimatedSpritePrivateCall14)(const void *, int *);
typedef void (*CuteQQuickAnimatedSpritePrivateCall15)(const void *, int *);
typedef void (*CuteQQuickAnimatedSpritePrivateCall16)(const void *, int *);
typedef void (*CuteQQuickAnimatedSpritePrivateCall17)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickAnimatedSpritePrivateCall18)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickAnimatedSpritePrivate : public QQuickAnimatedSpritePrivate {
public:
  using QQuickAnimatedSpritePrivate::QQuickAnimatedSpritePrivate;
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
      CuteQQuickAnimatedSpritePrivateCall0 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall0>(taken[0]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall1 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall1>(taken[1]);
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
      CuteQQuickAnimatedSpritePrivateCall2 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall2>(taken[2]);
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
      CuteQQuickAnimatedSpritePrivateCall3 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall3>(taken[3]);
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
      CuteQQuickAnimatedSpritePrivateCall4 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall4>(taken[4]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall5 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall5>(taken[5]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall6 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall6>(taken[6]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall7 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall8 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall8>(taken[8]);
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
      CuteQQuickAnimatedSpritePrivateCall9 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall9>(taken[9]);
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
      CuteQQuickAnimatedSpritePrivateCall10 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall10>(taken[10]);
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
      CuteQQuickAnimatedSpritePrivateCall11 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall11>(taken[11]);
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
      CuteQQuickAnimatedSpritePrivateCall12 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall12>(taken[12]);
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
      CuteQQuickAnimatedSpritePrivateCall13 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall13>(taken[13]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall14 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall14>(taken[14]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall15 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::mirrorChange();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall16 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickAnimatedSpritePrivateCall17 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall17>(taken[17]);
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
      CuteQQuickAnimatedSpritePrivateCall18 call = reinterpret_cast<CuteQQuickAnimatedSpritePrivateCall18>(taken[18]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickAnimatedSprite *QQuickAnimatedSpritePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickAnimatedSprite *ritual_ZN27QQuickAnimatedSpritePrivate6q_funcEv(
    QQuickAnimatedSpritePrivate *self) {
  return self->q_func();
}

//  const QQuickAnimatedSprite *QQuickAnimatedSpritePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickAnimatedSprite *ritual_ZNK27QQuickAnimatedSpritePrivate6q_funcEv(
    const QQuickAnimatedSpritePrivate *self) {
  return self->q_func();
}

//  QQuickAnimatedSpritePrivate::QQuickAnimatedSpritePrivate()
extern "C" Q_DECL_EXPORT
QQuickAnimatedSpritePrivate *ritual_ZN27QQuickAnimatedSpritePrivateC1Ev() {
  return new CuteQQuickAnimatedSpritePrivate();
}

//  a Python function taken by a CuteQQuickAnimatedSpritePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAnimatedSpritePrivate(
    QQuickAnimatedSpritePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAnimatedSpritePrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(quick_sprite)
#endif  // QT_CONFIG(quick_sprite)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_sprite)
#if QT_CONFIG(quick_sprite)
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qsize.h>

//  reads the data member QQuickSprite *
//      QQuickAnimatedSpritePrivate::m_sprite
extern "C" Q_DECL_EXPORT
QQuickSprite *ritual_get_27QQuickAnimatedSpritePrivate8m_sprite(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_sprite;
}

//  writes the data member QQuickSprite *
//      QQuickAnimatedSpritePrivate::m_sprite
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate8m_sprite(
    QQuickAnimatedSpritePrivate *self,
    QQuickSprite *value) {
  self->m_sprite = value;
}

//  reads the data member QQuickSpriteEngine *
//      QQuickAnimatedSpritePrivate::m_spriteEngine
extern "C" Q_DECL_EXPORT
QQuickSpriteEngine *ritual_get_27QQuickAnimatedSpritePrivate14m_spriteEngine(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_spriteEngine;
}

//  writes the data member QQuickSpriteEngine *
//      QQuickAnimatedSpritePrivate::m_spriteEngine
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate14m_spriteEngine(
    QQuickAnimatedSpritePrivate *self,
    QQuickSpriteEngine *value) {
  self->m_spriteEngine = value;
}

//  reads the data member QElapsedTimer
//      QQuickAnimatedSpritePrivate::m_timestamp
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_27QQuickAnimatedSpritePrivate11m_timestamp(
    QQuickAnimatedSpritePrivate *self) {
  return &self->m_timestamp;
}

//  writes the data member QElapsedTimer
//      QQuickAnimatedSpritePrivate::m_timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate11m_timestamp(
    QQuickAnimatedSpritePrivate *self,
    const QElapsedTimer *value) {
  self->m_timestamp = *value;
}

//  reads the data member int QQuickAnimatedSpritePrivate::m_curFrame
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickAnimatedSpritePrivate10m_curFrame(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_curFrame;
}

//  writes the data member int QQuickAnimatedSpritePrivate::m_curFrame
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate10m_curFrame(
    QQuickAnimatedSpritePrivate *self,
    int value) {
  self->m_curFrame = value;
}

//  reads the data member bool QQuickAnimatedSpritePrivate::m_pleaseReset
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickAnimatedSpritePrivate13m_pleaseReset(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_pleaseReset;
}

//  writes the data member bool QQuickAnimatedSpritePrivate::m_pleaseReset
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate13m_pleaseReset(
    QQuickAnimatedSpritePrivate *self,
    bool value) {
  self->m_pleaseReset = value;
}

//  reads the data member bool QQuickAnimatedSpritePrivate::m_running
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickAnimatedSpritePrivate9m_running(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_running;
}

//  writes the data member bool QQuickAnimatedSpritePrivate::m_running
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate9m_running(
    QQuickAnimatedSpritePrivate *self,
    bool value) {
  self->m_running = value;
}

//  reads the data member bool QQuickAnimatedSpritePrivate::m_paused
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickAnimatedSpritePrivate8m_paused(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_paused;
}

//  writes the data member bool QQuickAnimatedSpritePrivate::m_paused
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate8m_paused(
    QQuickAnimatedSpritePrivate *self,
    bool value) {
  self->m_paused = value;
}

//  reads the data member bool QQuickAnimatedSpritePrivate::m_interpolate
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickAnimatedSpritePrivate13m_interpolate(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_interpolate;
}

//  writes the data member bool QQuickAnimatedSpritePrivate::m_interpolate
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate13m_interpolate(
    QQuickAnimatedSpritePrivate *self,
    bool value) {
  self->m_interpolate = value;
}

//  reads the data member QSize QQuickAnimatedSpritePrivate::m_sheetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_27QQuickAnimatedSpritePrivate11m_sheetSize(
    QQuickAnimatedSpritePrivate *self) {
  return &self->m_sheetSize;
}

//  writes the data member QSize QQuickAnimatedSpritePrivate::m_sheetSize
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate11m_sheetSize(
    QQuickAnimatedSpritePrivate *self,
    const QSize *value) {
  self->m_sheetSize = *value;
}

//  reads the data member int QQuickAnimatedSpritePrivate::m_loops
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickAnimatedSpritePrivate7m_loops(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_loops;
}

//  writes the data member int QQuickAnimatedSpritePrivate::m_loops
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate7m_loops(
    QQuickAnimatedSpritePrivate *self,
    int value) {
  self->m_loops = value;
}

//  reads the data member int QQuickAnimatedSpritePrivate::m_curLoop
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickAnimatedSpritePrivate9m_curLoop(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_curLoop;
}

//  writes the data member int QQuickAnimatedSpritePrivate::m_curLoop
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate9m_curLoop(
    QQuickAnimatedSpritePrivate *self,
    int value) {
  self->m_curLoop = value;
}

//  reads the data member int QQuickAnimatedSpritePrivate::m_pauseOffset
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickAnimatedSpritePrivate13m_pauseOffset(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_pauseOffset;
}

//  writes the data member int QQuickAnimatedSpritePrivate::m_pauseOffset
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate13m_pauseOffset(
    QQuickAnimatedSpritePrivate *self,
    int value) {
  self->m_pauseOffset = value;
}

//  reads the data member QQuickAnimatedSprite::FinishBehavior
//      QQuickAnimatedSpritePrivate::m_finishBehavior
extern "C" Q_DECL_EXPORT
QQuickAnimatedSprite::FinishBehavior ritual_get_27QQuickAnimatedSpritePrivate16m_finishBehavior(
    QQuickAnimatedSpritePrivate *self) {
  return self->m_finishBehavior;
}

//  writes the data member QQuickAnimatedSprite::FinishBehavior
//      QQuickAnimatedSpritePrivate::m_finishBehavior
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickAnimatedSpritePrivate16m_finishBehavior(
    QQuickAnimatedSpritePrivate *self,
    QQuickAnimatedSprite::FinishBehavior value) {
  self->m_finishBehavior = value;
}

#endif  // QT_CONFIG(quick_sprite)
#endif  // QT_CONFIG(quick_sprite)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_sprite)
#if QT_CONFIG(quick_sprite)

//  the QMetaType of QQuickAnimatedSpritePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickAnimatedSpritePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickAnimatedSpritePrivate>());
}

#endif  // QT_CONFIG(quick_sprite)
#endif  // QT_CONFIG(quick_sprite)
