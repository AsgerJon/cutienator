//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qobjectpicker_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qobjectpicker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QObjectPickerPrivate that Python can take functions over in. Every Qt3DRender::QObjectPickerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QObjectPickerPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QObjectPickerPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QObjectPickerPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QObjectPickerPrivate : public Qt3DRender::QObjectPickerPrivate {
public:
  using Qt3DRender::QObjectPickerPrivate::QObjectPickerPrivate;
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
      CuteQt3DRender_QObjectPickerPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QObjectPickerPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QObjectPickerPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QObjectPickerPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QObjectPickerPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QObjectPickerPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QObjectPickerPrivate::QObjectPickerPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QObjectPickerPrivate *ritual_ZN10Qt3DRender20QObjectPickerPrivateC1Ev() {
  return new CuteQt3DRender_QObjectPickerPrivate();
}

//  QObjectPicker *Qt3DRender::QObjectPickerPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QObjectPicker *ritual_ZN10Qt3DRender20QObjectPickerPrivate6q_funcEv(
    Qt3DRender::QObjectPickerPrivate *self) {
  return self->q_func();
}

//  const QObjectPicker *Qt3DRender::QObjectPickerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QObjectPicker *ritual_ZNK10Qt3DRender20QObjectPickerPrivate6q_funcEv(
    const Qt3DRender::QObjectPickerPrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QObjectPickerPrivate::propagateEvent(QPickEvent *event,
//      EventType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QObjectPickerPrivate14propagateEventEPNS_10QPickEventENS0_9EventTypeE(
    Qt3DRender::QObjectPickerPrivate *self,
    Qt3DRender::QPickEvent *event,
    Qt3DRender::QObjectPickerPrivate::EventType type) {
  self->propagateEvent(event, type);
}

//  void Qt3DRender::QObjectPickerPrivate::pressedEvent(QPickEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QObjectPickerPrivate12pressedEventEPNS_10QPickEventE(
    Qt3DRender::QObjectPickerPrivate *self,
    Qt3DRender::QPickEvent *event) {
  self->pressedEvent(event);
}

//  void Qt3DRender::QObjectPickerPrivate::clickedEvent(QPickEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QObjectPickerPrivate12clickedEventEPNS_10QPickEventE(
    Qt3DRender::QObjectPickerPrivate *self,
    Qt3DRender::QPickEvent *event) {
  self->clickedEvent(event);
}

//  void Qt3DRender::QObjectPickerPrivate::movedEvent(QPickEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QObjectPickerPrivate10movedEventEPNS_10QPickEventE(
    Qt3DRender::QObjectPickerPrivate *self,
    Qt3DRender::QPickEvent *event) {
  self->movedEvent(event);
}

//  void Qt3DRender::QObjectPickerPrivate::releasedEvent(QPickEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QObjectPickerPrivate13releasedEventEPNS_10QPickEventE(
    Qt3DRender::QObjectPickerPrivate *self,
    Qt3DRender::QPickEvent *event) {
  self->releasedEvent(event);
}

//  void Qt3DRender::QObjectPickerPrivate::setPressed(bool pressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QObjectPickerPrivate10setPressedEb(
    Qt3DRender::QObjectPickerPrivate *self,
    bool pressed) {
  self->setPressed(pressed);
}

//  void Qt3DRender::QObjectPickerPrivate::setContainsMouse(bool
//      containsMouse)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QObjectPickerPrivate16setContainsMouseEb(
    Qt3DRender::QObjectPickerPrivate *self,
    bool containsMouse) {
  self->setContainsMouse(containsMouse);
}

//  a Python function taken by a CuteQt3DRender_QObjectPickerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QObjectPickerPrivate(
    Qt3DRender::QObjectPickerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QObjectPickerPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_hoverEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QObjectPickerPrivate14m_hoverEnabled(
    Qt3DRender::QObjectPickerPrivate *self) {
  return self->m_hoverEnabled;
}

//  writes the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_hoverEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QObjectPickerPrivate14m_hoverEnabled(
    Qt3DRender::QObjectPickerPrivate *self,
    bool value) {
  self->m_hoverEnabled = value;
}

//  reads the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_dragEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QObjectPickerPrivate13m_dragEnabled(
    Qt3DRender::QObjectPickerPrivate *self) {
  return self->m_dragEnabled;
}

//  writes the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_dragEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QObjectPickerPrivate13m_dragEnabled(
    Qt3DRender::QObjectPickerPrivate *self,
    bool value) {
  self->m_dragEnabled = value;
}

//  reads the data member bool Qt3DRender::QObjectPickerPrivate::m_pressed
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QObjectPickerPrivate9m_pressed(
    Qt3DRender::QObjectPickerPrivate *self) {
  return self->m_pressed;
}

//  writes the data member bool Qt3DRender::QObjectPickerPrivate::m_pressed
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QObjectPickerPrivate9m_pressed(
    Qt3DRender::QObjectPickerPrivate *self,
    bool value) {
  self->m_pressed = value;
}

//  reads the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_containsMouse
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QObjectPickerPrivate15m_containsMouse(
    Qt3DRender::QObjectPickerPrivate *self) {
  return self->m_containsMouse;
}

//  writes the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_containsMouse
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QObjectPickerPrivate15m_containsMouse(
    Qt3DRender::QObjectPickerPrivate *self,
    bool value) {
  self->m_containsMouse = value;
}

//  reads the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_acceptedLastPressedEvent
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender20QObjectPickerPrivate26m_acceptedLastPressedEvent(
    Qt3DRender::QObjectPickerPrivate *self) {
  return self->m_acceptedLastPressedEvent;
}

//  writes the data member bool
//      Qt3DRender::QObjectPickerPrivate::m_acceptedLastPressedEvent
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QObjectPickerPrivate26m_acceptedLastPressedEvent(
    Qt3DRender::QObjectPickerPrivate *self,
    bool value) {
  self->m_acceptedLastPressedEvent = value;
}

//  reads the data member int Qt3DRender::QObjectPickerPrivate::m_priority
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender20QObjectPickerPrivate10m_priority(
    Qt3DRender::QObjectPickerPrivate *self) {
  return self->m_priority;
}

//  writes the data member int Qt3DRender::QObjectPickerPrivate::m_priority
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender20QObjectPickerPrivate10m_priority(
    Qt3DRender::QObjectPickerPrivate *self,
    int value) {
  self->m_priority = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QObjectPickerPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QObjectPickerPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QObjectPickerPrivate>());
}
