//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgabstractrenderer_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgabstractrenderer_p.h>
#include <QtQuick/private/qsgabstractrenderer_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QSGAbstractRendererPrivate that Python can take functions over in. Every QSGAbstractRendererPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSGAbstractRendererPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSGAbstractRendererPrivate : public QSGAbstractRendererPrivate {
public:
  using QSGAbstractRendererPrivate::QSGAbstractRendererPrivate;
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
      CuteQSGAbstractRendererPrivateCall0 cuteCall = reinterpret_cast<CuteQSGAbstractRendererPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSGAbstractRenderer *QSGAbstractRendererPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSGAbstractRenderer *ritual_ZN26QSGAbstractRendererPrivate6q_funcEv(
    QSGAbstractRendererPrivate *self) {
  return self->q_func();
}

//  const QSGAbstractRenderer *QSGAbstractRendererPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSGAbstractRenderer *ritual_ZNK26QSGAbstractRendererPrivate6q_funcEv(
    const QSGAbstractRendererPrivate *self) {
  return self->q_func();
}

//  const QSGAbstractRendererPrivate *QSGAbstractRendererPrivate::get(const
//      QSGAbstractRenderer *q)
extern "C" Q_DECL_EXPORT
const QSGAbstractRendererPrivate *ritual_ZN26QSGAbstractRendererPrivate3getEPK19QSGAbstractRenderer(
    const QSGAbstractRenderer *q) {
  return QSGAbstractRendererPrivate::get(q);
}

//  QSGAbstractRendererPrivate::QSGAbstractRendererPrivate()
extern "C" Q_DECL_EXPORT
QSGAbstractRendererPrivate *ritual_ZN26QSGAbstractRendererPrivateC1Ev() {
  return new CuteQSGAbstractRendererPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtCore/qrect.h>

//  reads the data member QSGRootNode *
//      QSGAbstractRendererPrivate::m_root_node
extern "C" Q_DECL_EXPORT
QSGRootNode *ritual_get_26QSGAbstractRendererPrivate11m_root_node(
    QSGAbstractRendererPrivate *self) {
  return self->m_root_node;
}

//  writes the data member QSGRootNode *
//      QSGAbstractRendererPrivate::m_root_node
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate11m_root_node(
    QSGAbstractRendererPrivate *self,
    QSGRootNode *value) {
  self->m_root_node = value;
}

//  reads the data member QColor QSGAbstractRendererPrivate::m_clear_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_26QSGAbstractRendererPrivate13m_clear_color(
    QSGAbstractRendererPrivate *self) {
  return &self->m_clear_color;
}

//  writes the data member QColor QSGAbstractRendererPrivate::m_clear_color
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate13m_clear_color(
    QSGAbstractRendererPrivate *self,
    const QColor *value) {
  self->m_clear_color = *value;
}

//  reads the data member QRect QSGAbstractRendererPrivate::m_device_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_26QSGAbstractRendererPrivate13m_device_rect(
    QSGAbstractRendererPrivate *self) {
  return &self->m_device_rect;
}

//  writes the data member QRect QSGAbstractRendererPrivate::m_device_rect
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate13m_device_rect(
    QSGAbstractRendererPrivate *self,
    const QRect *value) {
  self->m_device_rect = *value;
}

//  reads the data member QRect QSGAbstractRendererPrivate::m_viewport_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_26QSGAbstractRendererPrivate15m_viewport_rect(
    QSGAbstractRendererPrivate *self) {
  return &self->m_viewport_rect;
}

//  writes the data member QRect QSGAbstractRendererPrivate::m_viewport_rect
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate15m_viewport_rect(
    QSGAbstractRendererPrivate *self,
    const QRect *value) {
  self->m_viewport_rect = *value;
}

//  reads the data member uint QSGAbstractRendererPrivate::m_invertFrontFace
extern "C" Q_DECL_EXPORT
uint ritual_get_26QSGAbstractRendererPrivate17m_invertFrontFace(
    QSGAbstractRendererPrivate *self) {
  return self->m_invertFrontFace;
}

//  writes the data member uint QSGAbstractRendererPrivate::m_invertFrontFace
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate17m_invertFrontFace(
    QSGAbstractRendererPrivate *self,
    uint value) {
  self->m_invertFrontFace = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQSGAbstractRendererPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGAbstractRendererPrivate(
    QSGAbstractRendererPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGAbstractRendererPrivate *>(self)->take(key, call);
}

//  the QMetaType of QSGAbstractRendererPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGAbstractRendererPrivate() {
  return new QMetaType(QMetaType::fromType<QSGAbstractRendererPrivate>());
}
