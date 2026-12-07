//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicseffect_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/qgraphicseffect.h>
#endif
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicseffect_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QGraphicsDropShadowEffectPrivate that Python can take functions over in. Every QGraphicsDropShadowEffectPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphicsDropShadowEffectPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphicsDropShadowEffectPrivate : public QGraphicsDropShadowEffectPrivate {
public:
  using QGraphicsDropShadowEffectPrivate::QGraphicsDropShadowEffectPrivate;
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
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsDropShadowEffectPrivateCall0 cuteCall = reinterpret_cast<CuteQGraphicsDropShadowEffectPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGraphicsDropShadowEffect *QGraphicsDropShadowEffectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsDropShadowEffect *ritual_ZN32QGraphicsDropShadowEffectPrivate6q_funcEv(
    QGraphicsDropShadowEffectPrivate *self) {
  return self->q_func();
}

//  const QGraphicsDropShadowEffect
//      *QGraphicsDropShadowEffectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsDropShadowEffect *ritual_ZNK32QGraphicsDropShadowEffectPrivate6q_funcEv(
    const QGraphicsDropShadowEffectPrivate *self) {
  return self->q_func();
}

//  QGraphicsDropShadowEffectPrivate::QGraphicsDropShadowEffectPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsDropShadowEffectPrivate *ritual_ZN32QGraphicsDropShadowEffectPrivateC1Ev() {
  return new CuteQGraphicsDropShadowEffectPrivate();
}

//  QGraphicsDropShadowEffectPrivate::~QGraphicsDropShadowEffectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGraphicsDropShadowEffectPrivateD1Ev(
    QGraphicsDropShadowEffectPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  reads the data member QPixmapDropShadowFilter *
//      QGraphicsDropShadowEffectPrivate::filter
extern "C" Q_DECL_EXPORT
QPixmapDropShadowFilter *ritual_get_32QGraphicsDropShadowEffectPrivate6filter(
    QGraphicsDropShadowEffectPrivate *self) {
  return self->filter;
}

//  writes the data member QPixmapDropShadowFilter *
//      QGraphicsDropShadowEffectPrivate::filter
extern "C" Q_DECL_EXPORT
void ritual_set_32QGraphicsDropShadowEffectPrivate6filter(
    QGraphicsDropShadowEffectPrivate *self,
    QPixmapDropShadowFilter *value) {
  self->filter = value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  a Python function taken by a CuteQGraphicsDropShadowEffectPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsDropShadowEffectPrivate(
    QGraphicsDropShadowEffectPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsDropShadowEffectPrivate *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsDropShadowEffectPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsDropShadowEffectPrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsDropShadowEffectPrivate>());
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
