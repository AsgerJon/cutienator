//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrenderstate_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrenderstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QRenderStatePrivate that Python can take functions over in. Every Qt3DRender::QRenderStatePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QRenderStatePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QRenderStatePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QRenderStatePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QRenderStatePrivate : public Qt3DRender::QRenderStatePrivate {
public:
  using Qt3DRender::QRenderStatePrivate::QRenderStatePrivate;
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
      CuteQt3DRender_QRenderStatePrivateCall0 call = reinterpret_cast<CuteQt3DRender_QRenderStatePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QRenderStatePrivateCall1 call = reinterpret_cast<CuteQt3DRender_QRenderStatePrivateCall1>(taken[1]);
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
      CuteQt3DRender_QRenderStatePrivateCall2 call = reinterpret_cast<CuteQt3DRender_QRenderStatePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QRenderStatePrivate::QRenderStatePrivate(Render::StateMask
//      type)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderStatePrivate *ritual_ZN10Qt3DRender19QRenderStatePrivateC1ENS_6Render9StateMaskE(
    Qt3DRender::Render::StateMask type) {
  return new CuteQt3DRender_QRenderStatePrivate(type);
}

//  Qt3DRender::QRenderStatePrivate::~QRenderStatePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender19QRenderStatePrivateD1Ev(
    Qt3DRender::QRenderStatePrivate *self) {
  delete self;
}

//  QRenderState *Qt3DRender::QRenderStatePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderState *ritual_ZN10Qt3DRender19QRenderStatePrivate6q_funcEv(
    Qt3DRender::QRenderStatePrivate *self) {
  return self->q_func();
}

//  const QRenderState *Qt3DRender::QRenderStatePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderState *ritual_ZNK10Qt3DRender19QRenderStatePrivate6q_funcEv(
    const Qt3DRender::QRenderStatePrivate *self) {
  return self->q_func();
}

//  QRenderStatePrivate *Qt3DRender::QRenderStatePrivate::get(QRenderState
//      *state)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderStatePrivate *ritual_ZN10Qt3DRender19QRenderStatePrivate3getEPNS_12QRenderStateE(
    Qt3DRender::QRenderState *state) {
  return Qt3DRender::QRenderStatePrivate::get(state);
}

//  const QRenderStatePrivate *Qt3DRender::QRenderStatePrivate::get(const
//      QRenderState *state)
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderStatePrivate *ritual_ZN10Qt3DRender19QRenderStatePrivate3getEPKNS_12QRenderStateE(
    const Qt3DRender::QRenderState *state) {
  return Qt3DRender::QRenderStatePrivate::get(state);
}

//  a Python function taken by a CuteQt3DRender_QRenderStatePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderStatePrivate(
    Qt3DRender::QRenderStatePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderStatePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const Render::StateMask
//      Qt3DRender::QRenderStatePrivate::m_type
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StateMask ritual_get_10Qt3DRender19QRenderStatePrivate6m_type(
    Qt3DRender::QRenderStatePrivate *self) {
  return self->m_type;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderStatePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderStatePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderStatePrivate>());
}
