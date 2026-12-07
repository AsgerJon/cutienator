//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qkeyboardhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qkeyboardhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/qkeyboardhandler.h>
#include <Qt3DInput/private/qkeyboardhandler_p.h>
#include <Qt3DInput/qkeyboarddevice.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/frontend/qkeyboardhandler.cpp, line 20, as local:qkeyboardhandler.cpp:SigMap
namespace Qt3DInput {
using namespace Qt3DCore;
namespace {
struct SigMap {
    int key;
    const char *sig;
};
}  // namespace
}  // namespace Qt3DInput

//  from ../qt3d/src/input/frontend/qkeyboardhandler.cpp, line 25, as local:qkeyboardhandler.cpp:sigMap
namespace Qt3DInput {
using namespace Qt3DCore;
namespace {
const SigMap sigMap[] = {
    { Qt::Key_Left, "leftPressed" },
    { Qt::Key_Right, "rightPressed" },
    { Qt::Key_Up, "upPressed" },
    { Qt::Key_Down, "downPressed" },
    { Qt::Key_Tab, "tabPressed" },
    { Qt::Key_Backtab, "backtabPressed" },
    { Qt::Key_Asterisk, "asteriskPressed" },
    { Qt::Key_NumberSign, "numberSignPressed" },
    { Qt::Key_Escape, "escapePressed" },
    { Qt::Key_Return, "returnPressed" },
    { Qt::Key_Enter, "enterPressed" },
    { Qt::Key_Delete, "deletePressed" },
    { Qt::Key_Space, "spacePressed" },
    { Qt::Key_Back, "backPressed" },
    { Qt::Key_Cancel, "cancelPressed" },
    { Qt::Key_Select, "selectPressed" },
    { Qt::Key_Yes, "yesPressed" },
    { Qt::Key_No, "noPressed" },
    { Qt::Key_Context1, "context1Pressed" },
    { Qt::Key_Context2, "context2Pressed" },
    { Qt::Key_Context3, "context3Pressed" },
    { Qt::Key_Context4, "context4Pressed" },
    { Qt::Key_Call, "callPressed" },
    { Qt::Key_Hangup, "hangupPressed" },
    { Qt::Key_Flip, "flipPressed" },
    { Qt::Key_Menu, "menuPressed" },
    { Qt::Key_VolumeUp, "volumeUpPressed" },
    { Qt::Key_VolumeDown, "volumeDownPressed" },
    { 0, 0 }
};
}  // namespace
}  // namespace Qt3DInput

//  from ../qt3d/src/input/frontend/qkeyboardhandler.cpp, line 74, as _ZN9Qt3DInput23QKeyboardHandlerPrivateC1Ev
namespace Qt3DInput {
using namespace Qt3DCore;
inline QKeyboardHandlerPrivate::QKeyboardHandlerPrivate()
    : QComponentPrivate()
    , m_keyboardDevice(nullptr)
    , m_focus(false)
{
    m_shareable = false;
}
}  // namespace Qt3DInput

//  from ../qt3d/src/input/frontend/qkeyboardhandler.cpp, line 82, as _ZN9Qt3DInput23QKeyboardHandlerPrivateD1Ev
namespace Qt3DInput {
using namespace Qt3DCore;
inline QKeyboardHandlerPrivate::~QKeyboardHandlerPrivate()
{
}
}  // namespace Qt3DInput

//  from ../qt3d/src/input/frontend/qkeyboardhandler.cpp, line 57, as local:qkeyboardhandler.cpp:keyToSignal
namespace Qt3DInput {
using namespace Qt3DCore;
namespace {
inline const QByteArray keyToSignal(int key)
{
    QByteArray keySignal;
    if (key >= Qt::Key_0 && key <= Qt::Key_9) {
        keySignal = "digit0Pressed";
        keySignal[5] = '0' + (key - Qt::Key_0);
    } else {
        int i = 0;
        while (sigMap[i].key && sigMap[i].key != key)
            ++i;
        keySignal = sigMap[i].sig;
    }
    return keySignal;
}
}  // namespace
}  // namespace Qt3DInput

//  from ../qt3d/src/input/frontend/qkeyboardhandler.cpp, line 86, as _ZN9Qt3DInput23QKeyboardHandlerPrivate8keyEventEPNS_9QKeyEventE
namespace Qt3DInput {
using namespace Qt3DCore;
inline void QKeyboardHandlerPrivate::keyEvent(QKeyEvent *event)
{
    Q_Q(QKeyboardHandler);
    if (event->type() == QEvent::KeyPress) {
        emit q->pressed(event);

        QByteArray keySignal = keyToSignal(event->key());
        if (!keySignal.isEmpty()) {
            keySignal += "(Qt3DInput::QKeyEvent*)";
            // TO DO: Finding if the signal is connected to anything before doing the invocation
            // could be an improvement
            // That's what QQ2 does but since it accesses QML private classes to do so, that may not be
            // applicable in our case
            int idx = QKeyboardHandler::staticMetaObject.indexOfSignal(keySignal);
            q->metaObject()->method(idx).invoke(q, Qt::DirectConnection, Q_ARG(QKeyEvent*, event));
        }
    } else if (event->type() == QEvent::KeyRelease) {
        emit q->released(event);
    }
}
}  // namespace Qt3DInput
//  -----------------------------------------------------------------------

//  A Qt3DInput::QKeyboardHandlerPrivate that Python can take functions over in. Every Qt3DInput::QKeyboardHandlerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DInput_QKeyboardHandlerPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DInput_QKeyboardHandlerPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DInput_QKeyboardHandlerPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DInput_QKeyboardHandlerPrivate : public Qt3DInput::QKeyboardHandlerPrivate {
public:
  using Qt3DInput::QKeyboardHandlerPrivate::QKeyboardHandlerPrivate;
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
      CuteQt3DInput_QKeyboardHandlerPrivateCall0 call = reinterpret_cast<CuteQt3DInput_QKeyboardHandlerPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DInput_QKeyboardHandlerPrivateCall1 call = reinterpret_cast<CuteQt3DInput_QKeyboardHandlerPrivateCall1>(taken[1]);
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
      CuteQt3DInput_QKeyboardHandlerPrivateCall2 call = reinterpret_cast<CuteQt3DInput_QKeyboardHandlerPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DInput::QKeyboardHandlerPrivate::QKeyboardHandlerPrivate()
extern "C" Q_DECL_EXPORT
Qt3DInput::QKeyboardHandlerPrivate *ritual_ZN9Qt3DInput23QKeyboardHandlerPrivateC1Ev() {
  return new CuteQt3DInput_QKeyboardHandlerPrivate();
}

//  Qt3DInput::QKeyboardHandlerPrivate::~QKeyboardHandlerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput23QKeyboardHandlerPrivateD1Ev(
    Qt3DInput::QKeyboardHandlerPrivate *self) {
  delete self;
}

//  QKeyboardHandler *Qt3DInput::QKeyboardHandlerPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DInput::QKeyboardHandler *ritual_ZN9Qt3DInput23QKeyboardHandlerPrivate6q_funcEv(
    Qt3DInput::QKeyboardHandlerPrivate *self) {
  return self->q_func();
}

//  const QKeyboardHandler *Qt3DInput::QKeyboardHandlerPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DInput::QKeyboardHandler *ritual_ZNK9Qt3DInput23QKeyboardHandlerPrivate6q_funcEv(
    const Qt3DInput::QKeyboardHandlerPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DInput_QKeyboardHandlerPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DInput_QKeyboardHandlerPrivate(
    Qt3DInput::QKeyboardHandlerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DInput_QKeyboardHandlerPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QKeyboardDevice *
//      Qt3DInput::QKeyboardHandlerPrivate::m_keyboardDevice
extern "C" Q_DECL_EXPORT
Qt3DInput::QKeyboardDevice *ritual_get_9Qt3DInput23QKeyboardHandlerPrivate16m_keyboardDevice(
    Qt3DInput::QKeyboardHandlerPrivate *self) {
  return self->m_keyboardDevice;
}

//  writes the data member QKeyboardDevice *
//      Qt3DInput::QKeyboardHandlerPrivate::m_keyboardDevice
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput23QKeyboardHandlerPrivate16m_keyboardDevice(
    Qt3DInput::QKeyboardHandlerPrivate *self,
    Qt3DInput::QKeyboardDevice *value) {
  self->m_keyboardDevice = value;
}

//  reads the data member bool Qt3DInput::QKeyboardHandlerPrivate::m_focus
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput23QKeyboardHandlerPrivate7m_focus(
    Qt3DInput::QKeyboardHandlerPrivate *self) {
  return self->m_focus;
}

//  writes the data member bool Qt3DInput::QKeyboardHandlerPrivate::m_focus
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput23QKeyboardHandlerPrivate7m_focus(
    Qt3DInput::QKeyboardHandlerPrivate *self,
    bool value) {
  self->m_focus = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DInput::QKeyboardHandlerPrivate::keyEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput23QKeyboardHandlerPrivate8keyEventEPNS_9QKeyEventE(
    Qt3DInput::QKeyboardHandlerPrivate *self,
    Qt3DInput::QKeyEvent *event) {
  self->keyEvent(event);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QKeyboardHandlerPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QKeyboardHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QKeyboardHandlerPrivate>());
}
