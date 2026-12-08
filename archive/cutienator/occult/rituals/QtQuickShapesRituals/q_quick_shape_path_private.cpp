//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshape_p.h>
#include <QtQuickShapes/private/qquickshape_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickShapePathPrivate that Python can take functions over in. Every QQuickShapePathPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickShapePathPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickShapePathPrivate : public QQuickShapePathPrivate {
public:
  using QQuickShapePathPrivate::QQuickShapePathPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QQuickShapePathPrivate::writeToDebugStream(QDebug &debug) const
  void writeToDebugStream(QDebug &debug) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickShapePathPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickShapePathPrivateCall0>(taken[0]);
      cuteCall(this, &debug, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickShapePathPrivate::writeToDebugStream(debug);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickShapePath *QQuickShapePathPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_ZN22QQuickShapePathPrivate6q_funcEv(
    QQuickShapePathPrivate *self) {
  return self->q_func();
}

//  const QQuickShapePath *QQuickShapePathPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickShapePath *ritual_ZNK22QQuickShapePathPrivate6q_funcEv(
    const QQuickShapePathPrivate *self) {
  return self->q_func();
}

//  QQuickShapePathPrivate::QQuickShapePathPrivate()
extern "C" Q_DECL_EXPORT
QQuickShapePathPrivate *ritual_ZN22QQuickShapePathPrivateC1Ev() {
  return new CuteQQuickShapePathPrivate();
}

//  void QQuickShapePathPrivate::_q_fillGradientChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickShapePathPrivate22_q_fillGradientChangedEv(
    QQuickShapePathPrivate *self) {
  self->_q_fillGradientChanged();
}

//  void QQuickShapePathPrivate::_q_strokeGradientChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickShapePathPrivate24_q_strokeGradientChangedEv(
    QQuickShapePathPrivate *self) {
  self->_q_strokeGradientChanged();
}

//  void QQuickShapePathPrivate::_q_fillItemDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickShapePathPrivate20_q_fillItemDestroyedEv(
    QQuickShapePathPrivate *self) {
  self->_q_fillItemDestroyed();
}

//  void QQuickShapePathPrivate::writeToDebugStream(QDebug &debug) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QQuickShapePathPrivate18writeToDebugStreamER6QDebug(
    const QQuickShapePathPrivate *self,
    QDebug *debug) {
  self->writeToDebugStream(*debug);
}

//  QQuickShapePathPrivate *QQuickShapePathPrivate::get(QQuickShapePath *p)
extern "C" Q_DECL_EXPORT
QQuickShapePathPrivate *ritual_ZN22QQuickShapePathPrivate3getEP15QQuickShapePath(
    QQuickShapePath *p) {
  return QQuickShapePathPrivate::get(p);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickShapePathPrivate::dirty
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickShapePathPrivate5dirty(QQuickShapePathPrivate *self) {
  return self->dirty;
}

//  writes the data member int QQuickShapePathPrivate::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickShapePathPrivate5dirty(
    QQuickShapePathPrivate *self,
    int value) {
  self->dirty = value;
}

//  reads the data member QQuickShapeStrokeFillParams
//      QQuickShapePathPrivate::sfp
extern "C" Q_DECL_EXPORT
QQuickShapeStrokeFillParams *ritual_get_22QQuickShapePathPrivate3sfp(
    QQuickShapePathPrivate *self) {
  return &self->sfp;
}

//  writes the data member QQuickShapeStrokeFillParams
//      QQuickShapePathPrivate::sfp
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickShapePathPrivate3sfp(
    QQuickShapePathPrivate *self,
    const QQuickShapeStrokeFillParams *value) {
  self->sfp = *value;
}

//  reads the data member QQuickShapePath::PathHints
//      QQuickShapePathPrivate::pathHints
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickShapePathPrivate9pathHints(
    QQuickShapePathPrivate *self) {
  return static_cast<int>(self->pathHints.toInt());
}

//  writes the data member QQuickShapePath::PathHints
//      QQuickShapePathPrivate::pathHints
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickShapePathPrivate9pathHints(
    QQuickShapePathPrivate *self,
    int value) {
  self->pathHints = QFlags<QQuickShapePath::PathHint>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  void QQuickShapePathPrivate::writeToDebugStream(QDebug &debug) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK22QQuickShapePathPrivate18writeToDebugStreamER6QDebug(
    const QQuickShapePathPrivate *self,
    QDebug *debug) {
  self->QQuickShapePathPrivate::writeToDebugStream(*debug);
}

//  a Python function taken by a CuteQQuickShapePathPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickShapePathPrivate(
    QQuickShapePathPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickShapePathPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickShapePathPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapePathPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickShapePathPrivate>());
}
