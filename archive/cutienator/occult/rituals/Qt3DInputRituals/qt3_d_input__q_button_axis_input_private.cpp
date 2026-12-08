//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qbuttonaxisinput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qbuttonaxisinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DInput::QButtonAxisInputPrivate that Python can take functions over in. Every Qt3DInput::QButtonAxisInputPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QButtonAxisInputPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QButtonAxisInputPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QButtonAxisInputPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QButtonAxisInputPrivate : public Qt3DInput::QButtonAxisInputPrivate {
public:
  using Qt3DInput::QButtonAxisInputPrivate::QButtonAxisInputPrivate;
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
      CuteQt3DInput_QButtonAxisInputPrivateCall0 call = reinterpret_cast<CuteQt3DInput_QButtonAxisInputPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QButtonAxisInputPrivateCall1 call = reinterpret_cast<CuteQt3DInput_QButtonAxisInputPrivateCall1>(taken[1]);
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
      CuteQt3DInput_QButtonAxisInputPrivateCall2 call = reinterpret_cast<CuteQt3DInput_QButtonAxisInputPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QButtonAxisInputPrivate::QButtonAxisInputPrivate()
extern "C" Q_DECL_EXPORT
Qt3DInput::QButtonAxisInputPrivate *ritual_ZN9Qt3DInput23QButtonAxisInputPrivateC1Ev() {
  return new CuteQt3DInput_QButtonAxisInputPrivate();
}

//  a Python function taken by a CuteQt3DInput_QButtonAxisInputPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QButtonAxisInputPrivate(
    Qt3DInput::QButtonAxisInputPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QButtonAxisInputPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<int>
//      Qt3DInput::QButtonAxisInputPrivate::m_buttons
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9Qt3DInput23QButtonAxisInputPrivate9m_buttons(
    Qt3DInput::QButtonAxisInputPrivate *self) {
  return &self->m_buttons;
}

//  writes the data member QList<int>
//      Qt3DInput::QButtonAxisInputPrivate::m_buttons
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput23QButtonAxisInputPrivate9m_buttons(
    Qt3DInput::QButtonAxisInputPrivate *self,
    const QList<int> *value) {
  self->m_buttons = *value;
}

//  reads the data member float Qt3DInput::QButtonAxisInputPrivate::m_scale
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput23QButtonAxisInputPrivate7m_scale(
    Qt3DInput::QButtonAxisInputPrivate *self) {
  return self->m_scale;
}

//  writes the data member float Qt3DInput::QButtonAxisInputPrivate::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput23QButtonAxisInputPrivate7m_scale(
    Qt3DInput::QButtonAxisInputPrivate *self,
    float value) {
  self->m_scale = value;
}

//  reads the data member float
//      Qt3DInput::QButtonAxisInputPrivate::m_acceleration
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput23QButtonAxisInputPrivate14m_acceleration(
    Qt3DInput::QButtonAxisInputPrivate *self) {
  return self->m_acceleration;
}

//  writes the data member float
//      Qt3DInput::QButtonAxisInputPrivate::m_acceleration
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput23QButtonAxisInputPrivate14m_acceleration(
    Qt3DInput::QButtonAxisInputPrivate *self,
    float value) {
  self->m_acceleration = value;
}

//  reads the data member float
//      Qt3DInput::QButtonAxisInputPrivate::m_deceleration
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput23QButtonAxisInputPrivate14m_deceleration(
    Qt3DInput::QButtonAxisInputPrivate *self) {
  return self->m_deceleration;
}

//  writes the data member float
//      Qt3DInput::QButtonAxisInputPrivate::m_deceleration
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput23QButtonAxisInputPrivate14m_deceleration(
    Qt3DInput::QButtonAxisInputPrivate *self,
    float value) {
  self->m_deceleration = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QButtonAxisInputPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QButtonAxisInputPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QButtonAxisInputPrivate>());
}
