//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qactioninput_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qactioninput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/qactioninput.h>
#include <Qt3DInput/private/qactioninput_p.h>
#include <Qt3DInput/qabstractphysicaldevice.h>
#include <Qt3DInput/qabstractactioninput.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/frontend/qactioninput.cpp, line 13, as _ZN9Qt3DInput19QActionInputPrivateC1Ev
namespace Qt3DInput {
inline QActionInputPrivate::QActionInputPrivate()
    : QAbstractActionInputPrivate(),
      m_sourceDevice(nullptr)
{
}
}  // namespace Qt3DInput
//  -----------------------------------------------------------------------

//  A Qt3DInput::QActionInputPrivate that Python can take functions over in. Every Qt3DInput::QActionInputPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QActionInputPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QActionInputPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QActionInputPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QActionInputPrivate : public Qt3DInput::QActionInputPrivate {
public:
  using Qt3DInput::QActionInputPrivate::QActionInputPrivate;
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
      CuteQt3DInput_QActionInputPrivateCall0 call = reinterpret_cast<CuteQt3DInput_QActionInputPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QActionInputPrivateCall1 call = reinterpret_cast<CuteQt3DInput_QActionInputPrivateCall1>(taken[1]);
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
      CuteQt3DInput_QActionInputPrivateCall2 call = reinterpret_cast<CuteQt3DInput_QActionInputPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QActionInputPrivate::QActionInputPrivate()
extern "C" Q_DECL_EXPORT
Qt3DInput::QActionInputPrivate *ritual_ZN9Qt3DInput19QActionInputPrivateC1Ev() {
  return new CuteQt3DInput_QActionInputPrivate();
}

//  a Python function taken by a CuteQt3DInput_QActionInputPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QActionInputPrivate(
    Qt3DInput::QActionInputPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QActionInputPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<int>
//      Qt3DInput::QActionInputPrivate::m_buttons
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9Qt3DInput19QActionInputPrivate9m_buttons(
    Qt3DInput::QActionInputPrivate *self) {
  return &self->m_buttons;
}

//  writes the data member QList<int>
//      Qt3DInput::QActionInputPrivate::m_buttons
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput19QActionInputPrivate9m_buttons(
    Qt3DInput::QActionInputPrivate *self,
    const QList<int> *value) {
  self->m_buttons = *value;
}

//  reads the data member QAbstractPhysicalDevice *
//      Qt3DInput::QActionInputPrivate::m_sourceDevice
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractPhysicalDevice *ritual_get_9Qt3DInput19QActionInputPrivate14m_sourceDevice(
    Qt3DInput::QActionInputPrivate *self) {
  return self->m_sourceDevice;
}

//  writes the data member QAbstractPhysicalDevice *
//      Qt3DInput::QActionInputPrivate::m_sourceDevice
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput19QActionInputPrivate14m_sourceDevice(
    Qt3DInput::QActionInputPrivate *self,
    Qt3DInput::QAbstractPhysicalDevice *value) {
  self->m_sourceDevice = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QActionInputPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QActionInputPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QActionInputPrivate>());
}
