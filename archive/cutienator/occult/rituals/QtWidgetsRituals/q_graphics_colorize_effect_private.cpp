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

//  A QGraphicsColorizeEffectPrivate that Python can take functions over in. Every QGraphicsColorizeEffectPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphicsColorizeEffectPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphicsColorizeEffectPrivate : public QGraphicsColorizeEffectPrivate {
public:
  using QGraphicsColorizeEffectPrivate::QGraphicsColorizeEffectPrivate;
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
      CuteQGraphicsColorizeEffectPrivateCall0 cuteCall = reinterpret_cast<CuteQGraphicsColorizeEffectPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGraphicsColorizeEffect *QGraphicsColorizeEffectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsColorizeEffect *ritual_ZN30QGraphicsColorizeEffectPrivate6q_funcEv(
    QGraphicsColorizeEffectPrivate *self) {
  return self->q_func();
}

//  const QGraphicsColorizeEffect *QGraphicsColorizeEffectPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QGraphicsColorizeEffect *ritual_ZNK30QGraphicsColorizeEffectPrivate6q_funcEv(
    const QGraphicsColorizeEffectPrivate *self) {
  return self->q_func();
}

//  QGraphicsColorizeEffectPrivate::QGraphicsColorizeEffectPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsColorizeEffectPrivate *ritual_ZN30QGraphicsColorizeEffectPrivateC1Ev() {
  return new CuteQGraphicsColorizeEffectPrivate();
}

//  QGraphicsColorizeEffectPrivate::~QGraphicsColorizeEffectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QGraphicsColorizeEffectPrivateD1Ev(
    QGraphicsColorizeEffectPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  reads the data member QPixmapColorizeFilter *
//      QGraphicsColorizeEffectPrivate::filter
extern "C" Q_DECL_EXPORT
QPixmapColorizeFilter *ritual_get_30QGraphicsColorizeEffectPrivate6filter(
    QGraphicsColorizeEffectPrivate *self) {
  return self->filter;
}

//  writes the data member QPixmapColorizeFilter *
//      QGraphicsColorizeEffectPrivate::filter
extern "C" Q_DECL_EXPORT
void ritual_set_30QGraphicsColorizeEffectPrivate6filter(
    QGraphicsColorizeEffectPrivate *self,
    QPixmapColorizeFilter *value) {
  self->filter = value;
}

//  reads the data member quint32 QGraphicsColorizeEffectPrivate::opaque
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QGraphicsColorizeEffectPrivate6opaque(
    QGraphicsColorizeEffectPrivate *self) {
  return self->opaque;
}

//  writes the data member quint32 QGraphicsColorizeEffectPrivate::opaque
extern "C" Q_DECL_EXPORT
void ritual_set_30QGraphicsColorizeEffectPrivate6opaque(
    QGraphicsColorizeEffectPrivate *self,
    quint32 value) {
  self->opaque = value;
}

//  reads the data member quint32 QGraphicsColorizeEffectPrivate::padding
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QGraphicsColorizeEffectPrivate7padding(
    QGraphicsColorizeEffectPrivate *self) {
  return self->padding;
}

//  writes the data member quint32 QGraphicsColorizeEffectPrivate::padding
extern "C" Q_DECL_EXPORT
void ritual_set_30QGraphicsColorizeEffectPrivate7padding(
    QGraphicsColorizeEffectPrivate *self,
    quint32 value) {
  self->padding = value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  a Python function taken by a CuteQGraphicsColorizeEffectPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsColorizeEffectPrivate(
    QGraphicsColorizeEffectPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsColorizeEffectPrivate *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsColorizeEffectPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsColorizeEffectPrivate() {
  return new QMetaType(QMetaType::fromType<QGraphicsColorizeEffectPrivate>());
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
