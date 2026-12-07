//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qinputchord_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qinputchord_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/qinputchord.h>
#include <Qt3DInput/private/qinputchord_p.h>
#include <Qt3DInput/qabstractphysicaldevice.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/frontend/qinputchord.cpp, line 151, as _ZN9Qt3DInput18QInputChordPrivateC1Ev
namespace Qt3DInput {
inline QInputChordPrivate::QInputChordPrivate()
    : QAbstractActionInputPrivate(),
      m_timeout(0)
{
}
}  // namespace Qt3DInput
//  -----------------------------------------------------------------------

//  A Qt3DInput::QInputChordPrivate that Python can take functions over in. Every Qt3DInput::QInputChordPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QInputChordPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QInputChordPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QInputChordPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QInputChordPrivate : public Qt3DInput::QInputChordPrivate {
public:
  using Qt3DInput::QInputChordPrivate::QInputChordPrivate;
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
      CuteQt3DInput_QInputChordPrivateCall0 call = reinterpret_cast<CuteQt3DInput_QInputChordPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QInputChordPrivateCall1 call = reinterpret_cast<CuteQt3DInput_QInputChordPrivateCall1>(taken[1]);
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
      CuteQt3DInput_QInputChordPrivateCall2 call = reinterpret_cast<CuteQt3DInput_QInputChordPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QInputChordPrivate::QInputChordPrivate()
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputChordPrivate *ritual_ZN9Qt3DInput18QInputChordPrivateC1Ev() {
  return new CuteQt3DInput_QInputChordPrivate();
}

//  a Python function taken by a CuteQt3DInput_QInputChordPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QInputChordPrivate(
    Qt3DInput::QInputChordPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QInputChordPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DInput/qabstractactioninput.h>
#include <QtCore/qlist.h>

//  reads the data member int Qt3DInput::QInputChordPrivate::m_timeout
extern "C" Q_DECL_EXPORT
int ritual_get_9Qt3DInput18QInputChordPrivate9m_timeout(
    Qt3DInput::QInputChordPrivate *self) {
  return self->m_timeout;
}

//  writes the data member int Qt3DInput::QInputChordPrivate::m_timeout
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QInputChordPrivate9m_timeout(
    Qt3DInput::QInputChordPrivate *self,
    int value) {
  self->m_timeout = value;
}

//  reads the data member QList<QAbstractActionInput *>
//      Qt3DInput::QInputChordPrivate::m_chords
extern "C" Q_DECL_EXPORT
QList<Qt3DInput::QAbstractActionInput *> *ritual_get_9Qt3DInput18QInputChordPrivate8m_chords(
    Qt3DInput::QInputChordPrivate *self) {
  return &self->m_chords;
}

//  writes the data member QList<QAbstractActionInput *>
//      Qt3DInput::QInputChordPrivate::m_chords
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QInputChordPrivate8m_chords(
    Qt3DInput::QInputChordPrivate *self,
    const QList<Qt3DInput::QAbstractActionInput *> *value) {
  self->m_chords = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QInputChordPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QInputChordPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QInputChordPrivate>());
}
