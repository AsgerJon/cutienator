//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldevice_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qabstractphysicaldevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DInput::QAbstractPhysicalDevicePrivate that Python can take functions over in. Every Qt3DInput::QAbstractPhysicalDevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QAbstractPhysicalDevicePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QAbstractPhysicalDevicePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QAbstractPhysicalDevicePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QAbstractPhysicalDevicePrivate : public Qt3DInput::QAbstractPhysicalDevicePrivate {
public:
  using Qt3DInput::QAbstractPhysicalDevicePrivate::QAbstractPhysicalDevicePrivate;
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
      CuteQt3DInput_QAbstractPhysicalDevicePrivateCall0 call = reinterpret_cast<CuteQt3DInput_QAbstractPhysicalDevicePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QAbstractPhysicalDevicePrivateCall1 call = reinterpret_cast<CuteQt3DInput_QAbstractPhysicalDevicePrivateCall1>(taken[1]);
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
      CuteQt3DInput_QAbstractPhysicalDevicePrivateCall2 call = reinterpret_cast<CuteQt3DInput_QAbstractPhysicalDevicePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QAbstractPhysicalDevicePrivate::QAbstractPhysicalDevicePrivate
//      ()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDevicePrivate *ritual_ZN9Qt3DInput30QAbstractPhysicalDevicePrivateC1Ev() {
  return new CuteQt3DInput_QAbstractPhysicalDevicePrivate();
}

//  Qt3DInput::QAbstractPhysicalDevicePrivate::~QAbstractPhysicalDevicePrivat
//      e()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput30QAbstractPhysicalDevicePrivateD1Ev(
    Qt3DInput::QAbstractPhysicalDevicePrivate *self) {
  delete self;
}

//  QAbstractPhysicalDevice
//      *Qt3DInput::QAbstractPhysicalDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDevice *ritual_ZN9Qt3DInput30QAbstractPhysicalDevicePrivate6q_funcEv(
    Qt3DInput::QAbstractPhysicalDevicePrivate *self) {
  return self->q_func();
}

//  const QAbstractPhysicalDevice
//      *Qt3DInput::QAbstractPhysicalDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DInput::QAbstractPhysicalDevice *ritual_ZNK9Qt3DInput30QAbstractPhysicalDevicePrivate6q_funcEv(
    const Qt3DInput::QAbstractPhysicalDevicePrivate *self) {
  return self->q_func();
}

//  void Qt3DInput::QAbstractPhysicalDevicePrivate::postAxisEvent(int axis,
//      qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput30QAbstractPhysicalDevicePrivate13postAxisEventEid(
    Qt3DInput::QAbstractPhysicalDevicePrivate *self,
    int axis,
    qreal value) {
  self->postAxisEvent(axis, value);
}

//  void Qt3DInput::QAbstractPhysicalDevicePrivate::postButtonEvent(int
//      button, qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput30QAbstractPhysicalDevicePrivate15postButtonEventEid(
    Qt3DInput::QAbstractPhysicalDevicePrivate *self,
    int button,
    qreal value) {
  self->postButtonEvent(button, value);
}

//  a Python function taken by a
//      CuteQt3DInput_QAbstractPhysicalDevicePrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QAbstractPhysicalDevicePrivate(
    Qt3DInput::QAbstractPhysicalDevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QAbstractPhysicalDevicePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DInput/qaxissetting.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QAxisSetting *>
//      Qt3DInput::QAbstractPhysicalDevicePrivate::m_axisSettings
extern "C" Q_DECL_EXPORT
QList<Qt3DInput::QAxisSetting *> *ritual_get_9Qt3DInput30QAbstractPhysicalDevicePrivate14m_axisSettings(
    Qt3DInput::QAbstractPhysicalDevicePrivate *self) {
  return &self->m_axisSettings;
}

//  writes the data member QList<QAxisSetting *>
//      Qt3DInput::QAbstractPhysicalDevicePrivate::m_axisSettings
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput30QAbstractPhysicalDevicePrivate14m_axisSettings(
    Qt3DInput::QAbstractPhysicalDevicePrivate *self,
    const QList<Qt3DInput::QAxisSetting *> *value) {
  self->m_axisSettings = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAbstractPhysicalDevicePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAbstractPhysicalDevicePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAbstractPhysicalDevicePrivate>());
}
