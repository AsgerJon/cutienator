//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qinputsettings_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qinputsettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/qinputsettings.h>
#include <Qt3DInput/private/qinputsettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/frontend/qinputsettings.cpp, line 40, as _ZN9Qt3DInput21QInputSettingsPrivateC1Ev
namespace Qt3DInput {
inline QInputSettingsPrivate::QInputSettingsPrivate()
    : Qt3DCore::QComponentPrivate()
    , m_eventSource(nullptr)
{
}
}  // namespace Qt3DInput
//  -----------------------------------------------------------------------

//  A Qt3DInput::QInputSettingsPrivate that Python can take functions over in. Every Qt3DInput::QInputSettingsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QInputSettingsPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QInputSettingsPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QInputSettingsPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QInputSettingsPrivate : public Qt3DInput::QInputSettingsPrivate {
public:
  using Qt3DInput::QInputSettingsPrivate::QInputSettingsPrivate;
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
      CuteQt3DInput_QInputSettingsPrivateCall0 call = reinterpret_cast<CuteQt3DInput_QInputSettingsPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QInputSettingsPrivateCall1 call = reinterpret_cast<CuteQt3DInput_QInputSettingsPrivateCall1>(taken[1]);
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
      CuteQt3DInput_QInputSettingsPrivateCall2 call = reinterpret_cast<CuteQt3DInput_QInputSettingsPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QInputSettingsPrivate::QInputSettingsPrivate()
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputSettingsPrivate *ritual_ZN9Qt3DInput21QInputSettingsPrivateC1Ev() {
  return new CuteQt3DInput_QInputSettingsPrivate();
}

//  a Python function taken by a CuteQt3DInput_QInputSettingsPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QInputSettingsPrivate(
    Qt3DInput::QInputSettingsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QInputSettingsPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobjectdefs.h>

//  reads the data member QObject *
//      Qt3DInput::QInputSettingsPrivate::m_eventSource
extern "C" Q_DECL_EXPORT
QObject *ritual_get_9Qt3DInput21QInputSettingsPrivate13m_eventSource(
    Qt3DInput::QInputSettingsPrivate *self) {
  return self->m_eventSource;
}

//  writes the data member QObject *
//      Qt3DInput::QInputSettingsPrivate::m_eventSource
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput21QInputSettingsPrivate13m_eventSource(
    Qt3DInput::QInputSettingsPrivate *self,
    QObject *value) {
  self->m_eventSource = value;
}

//  reads the data member QMetaObject::Connection
//      Qt3DInput::QInputSettingsPrivate::m_connection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_9Qt3DInput21QInputSettingsPrivate12m_connection(
    Qt3DInput::QInputSettingsPrivate *self) {
  return &self->m_connection;
}

//  writes the data member QMetaObject::Connection
//      Qt3DInput::QInputSettingsPrivate::m_connection
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput21QInputSettingsPrivate12m_connection(
    Qt3DInput::QInputSettingsPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_connection = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QInputSettingsPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QInputSettingsPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QInputSettingsPrivate>());
}
