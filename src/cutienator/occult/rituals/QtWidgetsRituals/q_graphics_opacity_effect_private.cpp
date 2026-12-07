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

//  A QGraphicsOpacityEffectPrivate that Python can take functions over in. Every QGraphicsOpacityEffectPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphicsOpacityEffectPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphicsOpacityEffectPrivate : public QGraphicsOpacityEffectPrivate {
public:
  using QGraphicsOpacityEffectPrivate::QGraphicsOpacityEffectPrivate;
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
      CuteQGraphicsOpacityEffectPrivateCall0 cuteCall = reinterpret_cast<CuteQGraphicsOpacityEffectPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGraphicsOpacityEffect *QGraphicsOpacityEffectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsOpacityEffect *ritual_ZN29QGraphicsOpacityEffectPrivate6q_funcEv(
    QGraphicsOpacityEffectPrivate *self) {
  return self->q_func();
}

//  const QGraphicsOpacityEffect *QGraphicsOpacityEffectPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QGraphicsOpacityEffect *ritual_ZNK29QGraphicsOpacityEffectPrivate6q_funcEv(
    const QGraphicsOpacityEffectPrivate *self) {
  return self->q_func();
}

//  QGraphicsOpacityEffectPrivate::QGraphicsOpacityEffectPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsOpacityEffectPrivate *ritual_ZN29QGraphicsOpacityEffectPrivateC1Ev() {
  return new CuteQGraphicsOpacityEffectPrivate();
}

//  QGraphicsOpacityEffectPrivate::~QGraphicsOpacityEffectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGraphicsOpacityEffectPrivateD1Ev(
    QGraphicsOpacityEffectPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#include <QtGui/qbrush.h>

//  reads the data member qreal QGraphicsOpacityEffectPrivate::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QGraphicsOpacityEffectPrivate7opacity(
    QGraphicsOpacityEffectPrivate *self) {
  return self->opacity;
}

//  writes the data member qreal QGraphicsOpacityEffectPrivate::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate7opacity(
    QGraphicsOpacityEffectPrivate *self,
    qreal value) {
  self->opacity = value;
}

//  reads the data member QBrush QGraphicsOpacityEffectPrivate::opacityMask
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_29QGraphicsOpacityEffectPrivate11opacityMask(
    QGraphicsOpacityEffectPrivate *self) {
  return &self->opacityMask;
}

//  writes the data member QBrush QGraphicsOpacityEffectPrivate::opacityMask
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate11opacityMask(
    QGraphicsOpacityEffectPrivate *self,
    const QBrush *value) {
  self->opacityMask = *value;
}

//  reads the data member uint
//      QGraphicsOpacityEffectPrivate::isFullyTransparent
extern "C" Q_DECL_EXPORT
uint ritual_get_29QGraphicsOpacityEffectPrivate18isFullyTransparent(
    QGraphicsOpacityEffectPrivate *self) {
  return self->isFullyTransparent;
}

//  writes the data member uint
//      QGraphicsOpacityEffectPrivate::isFullyTransparent
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate18isFullyTransparent(
    QGraphicsOpacityEffectPrivate *self,
    uint value) {
  self->isFullyTransparent = value;
}

//  reads the data member uint QGraphicsOpacityEffectPrivate::isFullyOpaque
extern "C" Q_DECL_EXPORT
uint ritual_get_29QGraphicsOpacityEffectPrivate13isFullyOpaque(
    QGraphicsOpacityEffectPrivate *self) {
  return self->isFullyOpaque;
}

//  writes the data member uint QGraphicsOpacityEffectPrivate::isFullyOpaque
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate13isFullyOpaque(
    QGraphicsOpacityEffectPrivate *self,
    uint value) {
  self->isFullyOpaque = value;
}

//  reads the data member uint QGraphicsOpacityEffectPrivate::hasOpacityMask
extern "C" Q_DECL_EXPORT
uint ritual_get_29QGraphicsOpacityEffectPrivate14hasOpacityMask(
    QGraphicsOpacityEffectPrivate *self) {
  return self->hasOpacityMask;
}

//  writes the data member uint QGraphicsOpacityEffectPrivate::hasOpacityMask
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate14hasOpacityMask(
    QGraphicsOpacityEffectPrivate *self,
    uint value) {
  self->hasOpacityMask = value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  a Python function taken by a CuteQGraphicsOpacityEffectPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsOpacityEffectPrivate(
    QGraphicsOpacityEffectPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsOpacityEffectPrivate *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsOpacityEffectPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsOpacityEffectPrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsOpacityEffectPrivate>());
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
