//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qsetfence_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qsetfence_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>

//  A Qt3DRender::QSetFencePrivate that Python can take functions over in. Every Qt3DRender::QSetFencePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QSetFencePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QSetFencePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QSetFencePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QSetFencePrivate : public Qt3DRender::QSetFencePrivate {
public:
  using Qt3DRender::QSetFencePrivate::QSetFencePrivate;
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
      CuteQt3DRender_QSetFencePrivateCall0 call = reinterpret_cast<CuteQt3DRender_QSetFencePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QSetFencePrivateCall1 call = reinterpret_cast<CuteQt3DRender_QSetFencePrivateCall1>(taken[1]);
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
      CuteQt3DRender_QSetFencePrivateCall2 call = reinterpret_cast<CuteQt3DRender_QSetFencePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QSetFencePrivate::QSetFencePrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QSetFencePrivate *ritual_ZN10Qt3DRender16QSetFencePrivateC1Ev() {
  return new CuteQt3DRender_QSetFencePrivate();
}

//  void Qt3DRender::QSetFencePrivate::setHandleType(QSetFence::HandleType
//      type)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QSetFencePrivate13setHandleTypeENS_9QSetFence10HandleTypeE(
    Qt3DRender::QSetFencePrivate *self,
    Qt3DRender::QSetFence::HandleType type) {
  self->setHandleType(type);
}

//  void Qt3DRender::QSetFencePrivate::setHandle(QVariant handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QSetFencePrivate9setHandleE8QVariant(
    Qt3DRender::QSetFencePrivate *self,
    const QVariant *handle) {
  self->setHandle(*handle);
}

//  QSetFence *Qt3DRender::QSetFencePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QSetFence *ritual_ZN10Qt3DRender16QSetFencePrivate6q_funcEv(
    Qt3DRender::QSetFencePrivate *self) {
  return self->q_func();
}

//  const QSetFence *Qt3DRender::QSetFencePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QSetFence *ritual_ZNK10Qt3DRender16QSetFencePrivate6q_funcEv(
    const Qt3DRender::QSetFencePrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QSetFencePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QSetFencePrivate(
    Qt3DRender::QSetFencePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QSetFencePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSetFence::HandleType
//      Qt3DRender::QSetFencePrivate::m_handleType
extern "C" Q_DECL_EXPORT
Qt3DRender::QSetFence::HandleType ritual_get_10Qt3DRender16QSetFencePrivate12m_handleType(
    Qt3DRender::QSetFencePrivate *self) {
  return self->m_handleType;
}

//  writes the data member QSetFence::HandleType
//      Qt3DRender::QSetFencePrivate::m_handleType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender16QSetFencePrivate12m_handleType(
    Qt3DRender::QSetFencePrivate *self,
    Qt3DRender::QSetFence::HandleType value) {
  self->m_handleType = value;
}

//  reads the data member QVariant Qt3DRender::QSetFencePrivate::m_handle
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender16QSetFencePrivate8m_handle(
    Qt3DRender::QSetFencePrivate *self) {
  return &self->m_handle;
}

//  writes the data member QVariant Qt3DRender::QSetFencePrivate::m_handle
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender16QSetFencePrivate8m_handle(
    Qt3DRender::QSetFencePrivate *self,
    const QVariant *value) {
  self->m_handle = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QSetFencePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QSetFencePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QSetFencePrivate>());
}
