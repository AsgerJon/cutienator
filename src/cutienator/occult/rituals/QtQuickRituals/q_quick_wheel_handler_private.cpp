//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickwheelhandler_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(wheelevent)
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(wheelevent)
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickwheelhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickwheelhandler_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickWheelHandlerPrivate that Python can take functions over in. Every QQuickWheelHandlerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickWheelHandlerPrivateCall0)(const void *, QQuickItem *, QQuickItem *, int *);
typedef void (*CuteQQuickWheelHandlerPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickWheelHandlerPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickWheelHandlerPrivate : public QQuickWheelHandlerPrivate {
public:
  using QQuickWheelHandlerPrivate::QQuickWheelHandlerPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItemS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
  //      QQuickItem *a1)
  void onParentChanged(QQuickItem *a0, QQuickItem *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickWheelHandlerPrivateCall0 call = reinterpret_cast<CuteQQuickWheelHandlerPrivateCall0>(taken[0]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onParentChanged(a0, a1);
  }

  //  void QQuickPointerHandlerPrivate::onEnabledChanged()
  void onEnabledChanged() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickWheelHandlerPrivateCall1 call = reinterpret_cast<CuteQQuickWheelHandlerPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onEnabledChanged();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickWheelHandlerPrivateCall2 call = reinterpret_cast<CuteQQuickWheelHandlerPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickWheelHandler *QQuickWheelHandlerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickWheelHandler *ritual_ZN25QQuickWheelHandlerPrivate6q_funcEv(
    QQuickWheelHandlerPrivate *self) {
  return self->q_func();
}

//  const QQuickWheelHandler *QQuickWheelHandlerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickWheelHandler *ritual_ZNK25QQuickWheelHandlerPrivate6q_funcEv(
    const QQuickWheelHandlerPrivate *self) {
  return self->q_func();
}

//  QQuickWheelHandlerPrivate
//      *QQuickWheelHandlerPrivate::get(QQuickWheelHandler *q)
extern "C" Q_DECL_EXPORT
QQuickWheelHandlerPrivate *ritual_ZN25QQuickWheelHandlerPrivate3getEP18QQuickWheelHandler(
    QQuickWheelHandler *q) {
  return QQuickWheelHandlerPrivate::get(q);
}

//  const QQuickWheelHandlerPrivate *QQuickWheelHandlerPrivate::get(const
//      QQuickWheelHandler *q)
extern "C" Q_DECL_EXPORT
const QQuickWheelHandlerPrivate *ritual_ZN25QQuickWheelHandlerPrivate3getEPK18QQuickWheelHandler(
    const QQuickWheelHandler *q) {
  return QQuickWheelHandlerPrivate::get(q);
}

//  QQuickWheelHandlerPrivate::QQuickWheelHandlerPrivate()
extern "C" Q_DECL_EXPORT
QQuickWheelHandlerPrivate *ritual_ZN25QQuickWheelHandlerPrivateC1Ev() {
  return new CuteQQuickWheelHandlerPrivate();
}

//  QMetaProperty &QQuickWheelHandlerPrivate::targetMetaProperty() const
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZNK25QQuickWheelHandlerPrivate18targetMetaPropertyEv(
    const QQuickWheelHandlerPrivate *self) {
  return &(self->targetMetaProperty());
}

//  a Python function taken by a CuteQQuickWheelHandlerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWheelHandlerPrivate(
    QQuickWheelHandlerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWheelHandlerPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(wheelevent)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(wheelevent)
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>

//  reads the data member qreal QQuickWheelHandlerPrivate::activeTimeout
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickWheelHandlerPrivate13activeTimeout(
    QQuickWheelHandlerPrivate *self) {
  return self->activeTimeout;
}

//  writes the data member qreal QQuickWheelHandlerPrivate::activeTimeout
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate13activeTimeout(
    QQuickWheelHandlerPrivate *self,
    qreal value) {
  self->activeTimeout = value;
}

//  reads the data member qreal QQuickWheelHandlerPrivate::rotationScale
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickWheelHandlerPrivate13rotationScale(
    QQuickWheelHandlerPrivate *self) {
  return self->rotationScale;
}

//  writes the data member qreal QQuickWheelHandlerPrivate::rotationScale
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate13rotationScale(
    QQuickWheelHandlerPrivate *self,
    qreal value) {
  self->rotationScale = value;
}

//  reads the data member qreal QQuickWheelHandlerPrivate::rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickWheelHandlerPrivate8rotation(
    QQuickWheelHandlerPrivate *self) {
  return self->rotation;
}

//  writes the data member qreal QQuickWheelHandlerPrivate::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate8rotation(
    QQuickWheelHandlerPrivate *self,
    qreal value) {
  self->rotation = value;
}

//  reads the data member qreal
//      QQuickWheelHandlerPrivate::targetScaleMultiplier
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickWheelHandlerPrivate21targetScaleMultiplier(
    QQuickWheelHandlerPrivate *self) {
  return self->targetScaleMultiplier;
}

//  writes the data member qreal
//      QQuickWheelHandlerPrivate::targetScaleMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate21targetScaleMultiplier(
    QQuickWheelHandlerPrivate *self,
    qreal value) {
  self->targetScaleMultiplier = value;
}

//  reads the data member QString QQuickWheelHandlerPrivate::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQuickWheelHandlerPrivate12propertyName(
    QQuickWheelHandlerPrivate *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString QQuickWheelHandlerPrivate::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate12propertyName(
    QQuickWheelHandlerPrivate *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member QMetaProperty
//      QQuickWheelHandlerPrivate::metaProperty
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_get_25QQuickWheelHandlerPrivate12metaProperty(
    QQuickWheelHandlerPrivate *self) {
  return &self->metaProperty;
}

//  writes the data member QMetaProperty
//      QQuickWheelHandlerPrivate::metaProperty
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate12metaProperty(
    QQuickWheelHandlerPrivate *self,
    const QMetaProperty *value) {
  self->metaProperty = *value;
}

//  reads the data member Qt::Orientation
//      QQuickWheelHandlerPrivate::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_25QQuickWheelHandlerPrivate11orientation(
    QQuickWheelHandlerPrivate *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation
//      QQuickWheelHandlerPrivate::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate11orientation(
    QQuickWheelHandlerPrivate *self,
    Qt::Orientation value) {
  self->orientation = value;
}

//  reads the data member bool QQuickWheelHandlerPrivate::metaPropertyDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickWheelHandlerPrivate17metaPropertyDirty(
    QQuickWheelHandlerPrivate *self) {
  return self->metaPropertyDirty;
}

//  writes the data member bool QQuickWheelHandlerPrivate::metaPropertyDirty
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate17metaPropertyDirty(
    QQuickWheelHandlerPrivate *self,
    bool value) {
  self->metaPropertyDirty = value;
}

//  reads the data member bool QQuickWheelHandlerPrivate::invertible
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickWheelHandlerPrivate10invertible(
    QQuickWheelHandlerPrivate *self) {
  return self->invertible;
}

//  writes the data member bool QQuickWheelHandlerPrivate::invertible
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate10invertible(
    QQuickWheelHandlerPrivate *self,
    bool value) {
  self->invertible = value;
}

//  reads the data member bool
//      QQuickWheelHandlerPrivate::targetTransformAroundCursor
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickWheelHandlerPrivate27targetTransformAroundCursor(
    QQuickWheelHandlerPrivate *self) {
  return self->targetTransformAroundCursor;
}

//  writes the data member bool
//      QQuickWheelHandlerPrivate::targetTransformAroundCursor
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate27targetTransformAroundCursor(
    QQuickWheelHandlerPrivate *self,
    bool value) {
  self->targetTransformAroundCursor = value;
}

//  reads the data member bool QQuickWheelHandlerPrivate::blocking
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickWheelHandlerPrivate8blocking(
    QQuickWheelHandlerPrivate *self) {
  return self->blocking;
}

//  writes the data member bool QQuickWheelHandlerPrivate::blocking
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickWheelHandlerPrivate8blocking(
    QQuickWheelHandlerPrivate *self,
    bool value) {
  self->blocking = value;
}

#endif  // QT_CONFIG(wheelevent)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wheelevent)

//  the QMetaType of QQuickWheelHandlerPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWheelHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickWheelHandlerPrivate>());
}

#endif  // QT_CONFIG(wheelevent)
