//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qcallbackmapping_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qcallbackmapping_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractchannelmapping.h>
#include <Qt3DAnimation/private/qabstractchannelmapping_p.h>
#include <Qt3DAnimation/qcallbackmapping.h>
#include <Qt3DAnimation/private/qcallbackmapping_p.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/QMetaProperty>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qabstractchannelmapping.cpp, line 11, as _ZN13Qt3DAnimation30QAbstractChannelMappingPrivateC2Ev
namespace Qt3DAnimation {
inline QAbstractChannelMappingPrivate::QAbstractChannelMappingPrivate()
    : Qt3DCore::QNodePrivate()
    , m_mappingType(ChannelMapping)
{
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qcallbackmapping.cpp, line 14, as _ZN13Qt3DAnimation23QCallbackMappingPrivateC1Ev
namespace Qt3DAnimation {
inline QCallbackMappingPrivate::QCallbackMappingPrivate()
    : QAbstractChannelMappingPrivate()
    , m_channelName()
    , m_type(static_cast<int>(QMetaType::UnknownType))
    , m_callback(nullptr)
{
    m_mappingType = QAbstractChannelMappingPrivate::CallbackMapping;
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QCallbackMappingPrivate that Python can take functions over in. Every Qt3DAnimation::QCallbackMappingPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DAnimation_QCallbackMappingPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DAnimation_QCallbackMappingPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QCallbackMappingPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QCallbackMappingPrivate : public Qt3DAnimation::QCallbackMappingPrivate {
public:
  using Qt3DAnimation::QCallbackMappingPrivate::QCallbackMappingPrivate;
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
      CuteQt3DAnimation_QCallbackMappingPrivateCall0 call = reinterpret_cast<CuteQt3DAnimation_QCallbackMappingPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DAnimation_QCallbackMappingPrivateCall1 call = reinterpret_cast<CuteQt3DAnimation_QCallbackMappingPrivateCall1>(taken[1]);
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
      CuteQt3DAnimation_QCallbackMappingPrivateCall2 call = reinterpret_cast<CuteQt3DAnimation_QCallbackMappingPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QCallbackMappingPrivate::QCallbackMappingPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QCallbackMappingPrivate *ritual_ZN13Qt3DAnimation23QCallbackMappingPrivateC1Ev() {
  return new CuteQt3DAnimation_QCallbackMappingPrivate();
}

//  QCallbackMapping *Qt3DAnimation::QCallbackMappingPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QCallbackMapping *ritual_ZN13Qt3DAnimation23QCallbackMappingPrivate6q_funcEv(
    Qt3DAnimation::QCallbackMappingPrivate *self) {
  return self->q_func();
}

//  const QCallbackMapping *Qt3DAnimation::QCallbackMappingPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QCallbackMapping *ritual_ZNK13Qt3DAnimation23QCallbackMappingPrivate6q_funcEv(
    const Qt3DAnimation::QCallbackMappingPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DAnimation_QCallbackMappingPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QCallbackMappingPrivate(
    Qt3DAnimation::QCallbackMappingPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QCallbackMappingPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString
//      Qt3DAnimation::QCallbackMappingPrivate::m_channelName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation23QCallbackMappingPrivate13m_channelName(
    Qt3DAnimation::QCallbackMappingPrivate *self) {
  return new QString(self->m_channelName);
}

//  writes the data member QString
//      Qt3DAnimation::QCallbackMappingPrivate::m_channelName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation23QCallbackMappingPrivate13m_channelName(
    Qt3DAnimation::QCallbackMappingPrivate *self,
    const QString *value) {
  self->m_channelName = *value;
}

//  reads the data member int Qt3DAnimation::QCallbackMappingPrivate::m_type
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation23QCallbackMappingPrivate6m_type(
    Qt3DAnimation::QCallbackMappingPrivate *self) {
  return self->m_type;
}

//  writes the data member int Qt3DAnimation::QCallbackMappingPrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation23QCallbackMappingPrivate6m_type(
    Qt3DAnimation::QCallbackMappingPrivate *self,
    int value) {
  self->m_type = value;
}

//  reads the data member QAnimationCallback *
//      Qt3DAnimation::QCallbackMappingPrivate::m_callback
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationCallback *ritual_get_13Qt3DAnimation23QCallbackMappingPrivate10m_callback(
    Qt3DAnimation::QCallbackMappingPrivate *self) {
  return self->m_callback;
}

//  writes the data member QAnimationCallback *
//      Qt3DAnimation::QCallbackMappingPrivate::m_callback
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation23QCallbackMappingPrivate10m_callback(
    Qt3DAnimation::QCallbackMappingPrivate *self,
    Qt3DAnimation::QAnimationCallback *value) {
  self->m_callback = value;
}

//  reads the data member QAnimationCallback::Flags
//      Qt3DAnimation::QCallbackMappingPrivate::m_callbackFlags
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation23QCallbackMappingPrivate15m_callbackFlags(
    Qt3DAnimation::QCallbackMappingPrivate *self) {
  return static_cast<int>(self->m_callbackFlags.toInt());
}

//  writes the data member QAnimationCallback::Flags
//      Qt3DAnimation::QCallbackMappingPrivate::m_callbackFlags
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation23QCallbackMappingPrivate15m_callbackFlags(
    Qt3DAnimation::QCallbackMappingPrivate *self,
    int value) {
  self->m_callbackFlags = QFlags<Qt3DAnimation::QAnimationCallback::Flag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QCallbackMappingPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QCallbackMappingPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QCallbackMappingPrivate>());
}
