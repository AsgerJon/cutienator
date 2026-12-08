//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qblendequationarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qblendequationarguments_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QBlendEquationArgumentsPrivate that Python can take functions over in. Every Qt3DRender::QBlendEquationArgumentsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QBlendEquationArgumentsPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QBlendEquationArgumentsPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QBlendEquationArgumentsPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QBlendEquationArgumentsPrivate : public Qt3DRender::QBlendEquationArgumentsPrivate {
public:
  using Qt3DRender::QBlendEquationArgumentsPrivate::QBlendEquationArgumentsPrivate;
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
      CuteQt3DRender_QBlendEquationArgumentsPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QBlendEquationArgumentsPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QBlendEquationArgumentsPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QBlendEquationArgumentsPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QBlendEquationArgumentsPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QBlendEquationArgumentsPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QBlendEquationArgumentsPrivate::QBlendEquationArgumentsPrivat
//      e(Render::StateMask type)
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArgumentsPrivate *ritual_ZN10Qt3DRender30QBlendEquationArgumentsPrivateC1ENS_6Render9StateMaskE(
    Qt3DRender::Render::StateMask type) {
  return new CuteQt3DRender_QBlendEquationArgumentsPrivate(type);
}

//  QBlendEquationArguments
//      *Qt3DRender::QBlendEquationArgumentsPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments *ritual_ZN10Qt3DRender30QBlendEquationArgumentsPrivate6q_funcEv(
    Qt3DRender::QBlendEquationArgumentsPrivate *self) {
  return self->q_func();
}

//  const QBlendEquationArguments
//      *Qt3DRender::QBlendEquationArgumentsPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QBlendEquationArguments *ritual_ZNK10Qt3DRender30QBlendEquationArgumentsPrivate6q_funcEv(
    const Qt3DRender::QBlendEquationArgumentsPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a
//      CuteQt3DRender_QBlendEquationArgumentsPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QBlendEquationArgumentsPrivate(
    Qt3DRender::QBlendEquationArgumentsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QBlendEquationArgumentsPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceRgb
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments::Blending ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate11m_sourceRgb(
    Qt3DRender::QBlendEquationArgumentsPrivate *self) {
  return self->m_sourceRgb;
}

//  writes the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceRgb
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate11m_sourceRgb(
    Qt3DRender::QBlendEquationArgumentsPrivate *self,
    Qt3DRender::QBlendEquationArguments::Blending value) {
  self->m_sourceRgb = value;
}

//  reads the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceAlpha
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments::Blending ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate13m_sourceAlpha(
    Qt3DRender::QBlendEquationArgumentsPrivate *self) {
  return self->m_sourceAlpha;
}

//  writes the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate13m_sourceAlpha(
    Qt3DRender::QBlendEquationArgumentsPrivate *self,
    Qt3DRender::QBlendEquationArguments::Blending value) {
  self->m_sourceAlpha = value;
}

//  reads the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationRgb
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments::Blending ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate16m_destinationRgb(
    Qt3DRender::QBlendEquationArgumentsPrivate *self) {
  return self->m_destinationRgb;
}

//  writes the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationRgb
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate16m_destinationRgb(
    Qt3DRender::QBlendEquationArgumentsPrivate *self,
    Qt3DRender::QBlendEquationArguments::Blending value) {
  self->m_destinationRgb = value;
}

//  reads the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationAlpha
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments::Blending ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate18m_destinationAlpha(
    Qt3DRender::QBlendEquationArgumentsPrivate *self) {
  return self->m_destinationAlpha;
}

//  writes the data member QBlendEquationArguments::Blending
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate18m_destinationAlpha(
    Qt3DRender::QBlendEquationArgumentsPrivate *self,
    Qt3DRender::QBlendEquationArguments::Blending value) {
  self->m_destinationAlpha = value;
}

//  reads the data member int
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_bufferIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate13m_bufferIndex(
    Qt3DRender::QBlendEquationArgumentsPrivate *self) {
  return self->m_bufferIndex;
}

//  writes the data member int
//      Qt3DRender::QBlendEquationArgumentsPrivate::m_bufferIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate13m_bufferIndex(
    Qt3DRender::QBlendEquationArgumentsPrivate *self,
    int value) {
  self->m_bufferIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QBlendEquationArgumentsPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QBlendEquationArgumentsPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QBlendEquationArgumentsPrivate>());
}
