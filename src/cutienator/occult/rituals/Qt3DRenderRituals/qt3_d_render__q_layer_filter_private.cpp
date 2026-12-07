//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qlayerfilter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qlayerfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qlayerfilter.h>
#include <Qt3DRender/private/qlayerfilter_p.h>
#include <Qt3DRender/qlayer.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/framegraph/qlayerfilter.cpp, line 12, as _ZN10Qt3DRender19QLayerFilterPrivateC1Ev
namespace Qt3DRender {
inline QLayerFilterPrivate::QLayerFilterPrivate()
    : QFrameGraphNodePrivate()
    , m_filterMode(QLayerFilter::AcceptAnyMatchingLayers)
{
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::QLayerFilterPrivate that Python can take functions over in. Every Qt3DRender::QLayerFilterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QLayerFilterPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QLayerFilterPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QLayerFilterPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QLayerFilterPrivate : public Qt3DRender::QLayerFilterPrivate {
public:
  using Qt3DRender::QLayerFilterPrivate::QLayerFilterPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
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

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QLayerFilterPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QLayerFilterPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QLayerFilterPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QLayerFilterPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QLayerFilterPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QLayerFilterPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QLayerFilterPrivate::QLayerFilterPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QLayerFilterPrivate *ritual_ZN10Qt3DRender19QLayerFilterPrivateC1Ev() {
  return new CuteQt3DRender_QLayerFilterPrivate();
}

//  QLayerFilter *Qt3DRender::QLayerFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QLayerFilter *ritual_ZN10Qt3DRender19QLayerFilterPrivate6q_funcEv(
    Qt3DRender::QLayerFilterPrivate *self) {
  return self->q_func();
}

//  const QLayerFilter *Qt3DRender::QLayerFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QLayerFilter *ritual_ZNK10Qt3DRender19QLayerFilterPrivate6q_funcEv(
    const Qt3DRender::QLayerFilterPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QLayerFilterPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QLayerFilterPrivate(
    Qt3DRender::QLayerFilterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QLayerFilterPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<QLayer *>
//      Qt3DRender::QLayerFilterPrivate::m_layers
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QLayer *> *ritual_get_10Qt3DRender19QLayerFilterPrivate8m_layers(
    Qt3DRender::QLayerFilterPrivate *self) {
  return &self->m_layers;
}

//  writes the data member QList<QLayer *>
//      Qt3DRender::QLayerFilterPrivate::m_layers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QLayerFilterPrivate8m_layers(
    Qt3DRender::QLayerFilterPrivate *self,
    const QList<Qt3DRender::QLayer *> *value) {
  self->m_layers = *value;
}

//  reads the data member QLayerFilter::FilterMode
//      Qt3DRender::QLayerFilterPrivate::m_filterMode
extern "C" Q_DECL_EXPORT
Qt3DRender::QLayerFilter::FilterMode ritual_get_10Qt3DRender19QLayerFilterPrivate12m_filterMode(
    Qt3DRender::QLayerFilterPrivate *self) {
  return self->m_filterMode;
}

//  writes the data member QLayerFilter::FilterMode
//      Qt3DRender::QLayerFilterPrivate::m_filterMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QLayerFilterPrivate12m_filterMode(
    Qt3DRender::QLayerFilterPrivate *self,
    Qt3DRender::QLayerFilter::FilterMode value) {
  self->m_filterMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QLayerFilterPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QLayerFilterPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QLayerFilterPrivate>());
}
