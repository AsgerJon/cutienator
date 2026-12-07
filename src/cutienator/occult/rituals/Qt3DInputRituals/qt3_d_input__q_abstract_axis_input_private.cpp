//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractaxisinput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qabstractaxisinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DInput::QAbstractAxisInputPrivate that Python can take functions over in. Every Qt3DInput::QAbstractAxisInputPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QAbstractAxisInputPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QAbstractAxisInputPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QAbstractAxisInputPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QAbstractAxisInputPrivate : public Qt3DInput::QAbstractAxisInputPrivate {
public:
  using Qt3DInput::QAbstractAxisInputPrivate::QAbstractAxisInputPrivate;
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
      CuteQt3DInput_QAbstractAxisInputPrivateCall0 call = reinterpret_cast<CuteQt3DInput_QAbstractAxisInputPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QAbstractAxisInputPrivateCall1 call = reinterpret_cast<CuteQt3DInput_QAbstractAxisInputPrivateCall1>(taken[1]);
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
      CuteQt3DInput_QAbstractAxisInputPrivateCall2 call = reinterpret_cast<CuteQt3DInput_QAbstractAxisInputPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QAbstractAxisInputPrivate::QAbstractAxisInputPrivate()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractAxisInputPrivate *ritual_ZN9Qt3DInput25QAbstractAxisInputPrivateC1Ev() {
  return new CuteQt3DInput_QAbstractAxisInputPrivate();
}

//  a Python function taken by a CuteQt3DInput_QAbstractAxisInputPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QAbstractAxisInputPrivate(
    Qt3DInput::QAbstractAxisInputPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QAbstractAxisInputPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAbstractPhysicalDevice *
//      Qt3DInput::QAbstractAxisInputPrivate::m_sourceDevice
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDevice *ritual_get_9Qt3DInput25QAbstractAxisInputPrivate14m_sourceDevice(
    Qt3DInput::QAbstractAxisInputPrivate *self) {
  return self->m_sourceDevice;
}

//  writes the data member QAbstractPhysicalDevice *
//      Qt3DInput::QAbstractAxisInputPrivate::m_sourceDevice
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput25QAbstractAxisInputPrivate14m_sourceDevice(
    Qt3DInput::QAbstractAxisInputPrivate *self,
    Qt3DInput::QAbstractPhysicalDevice *value) {
  self->m_sourceDevice = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAbstractAxisInputPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAbstractAxisInputPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAbstractAxisInputPrivate>());
}
