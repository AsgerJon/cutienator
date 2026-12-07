//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/objectpicker_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/objectpicker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::ObjectPicker that Python can take functions over in. Every Qt3DRender::Render::ObjectPicker
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_ObjectPickerCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_ObjectPicker : public Qt3DRender::Render::ObjectPicker {
public:
  using Qt3DRender::Render::ObjectPicker::ObjectPicker;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::ObjectPicker::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_ObjectPickerCall0 call = reinterpret_cast<CuteQt3DRender_Render_ObjectPickerCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::ObjectPicker::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::ObjectPicker::ObjectPicker()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ObjectPicker *ritual_ZN10Qt3DRender6Render12ObjectPickerC1Ev() {
  return new CuteQt3DRender_Render_ObjectPicker();
}

//  Qt3DRender::Render::ObjectPicker::~ObjectPicker()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12ObjectPickerD1Ev(
    Qt3DRender::Render::ObjectPicker *self) {
  delete self;
}

//  void Qt3DRender::Render::ObjectPicker::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12ObjectPicker7cleanupEv(
    Qt3DRender::Render::ObjectPicker *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::ObjectPicker::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12ObjectPicker16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ObjectPicker *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  bool Qt3DRender::Render::ObjectPicker::isPressed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12ObjectPicker9isPressedEv(
    const Qt3DRender::Render::ObjectPicker *self) {
  return self->isPressed();
}

//  bool Qt3DRender::Render::ObjectPicker::isHoverEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12ObjectPicker14isHoverEnabledEv(
    const Qt3DRender::Render::ObjectPicker *self) {
  return self->isHoverEnabled();
}

//  bool Qt3DRender::Render::ObjectPicker::isDragEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12ObjectPicker13isDragEnabledEv(
    const Qt3DRender::Render::ObjectPicker *self) {
  return self->isDragEnabled();
}

//  void Qt3DRender::Render::ObjectPicker::setPressed(bool pressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12ObjectPicker10setPressedEb(
    Qt3DRender::Render::ObjectPicker *self,
    bool pressed) {
  self->setPressed(pressed);
}

//  void Qt3DRender::Render::ObjectPicker::setPriority(int priority)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12ObjectPicker11setPriorityEi(
    Qt3DRender::Render::ObjectPicker *self,
    int priority) {
  self->setPriority(priority);
}

//  int Qt3DRender::Render::ObjectPicker::priority() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12ObjectPicker8priorityEv(
    const Qt3DRender::Render::ObjectPicker *self) {
  return self->priority();
}

//  void Qt3DRender::Render::ObjectPicker::notifyJob()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12ObjectPicker9notifyJobEv(
    Qt3DRender::Render::ObjectPicker *self) {
  self->notifyJob();
}

//  a Python function taken by a CuteQt3DRender_Render_ObjectPicker, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_ObjectPicker(
    Qt3DRender::Render::ObjectPicker *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_ObjectPicker *>(self)->take(key, call);
}

//  void Qt3DRender::Render::ObjectPicker::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render12ObjectPicker16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::ObjectPicker *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::ObjectPicker::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int Qt3DRender::Render::ObjectPicker::m_priority
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12ObjectPicker10m_priority(
    Qt3DRender::Render::ObjectPicker *self) {
  return self->m_priority;
}

//  writes the data member int Qt3DRender::Render::ObjectPicker::m_priority
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ObjectPicker10m_priority(
    Qt3DRender::Render::ObjectPicker *self,
    int value) {
  self->m_priority = value;
}

//  reads the data member bool Qt3DRender::Render::ObjectPicker::m_isPressed
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12ObjectPicker11m_isPressed(
    Qt3DRender::Render::ObjectPicker *self) {
  return self->m_isPressed;
}

//  writes the data member bool Qt3DRender::Render::ObjectPicker::m_isPressed
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ObjectPicker11m_isPressed(
    Qt3DRender::Render::ObjectPicker *self,
    bool value) {
  self->m_isPressed = value;
}

//  reads the data member bool
//      Qt3DRender::Render::ObjectPicker::m_hoverEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12ObjectPicker14m_hoverEnabled(
    Qt3DRender::Render::ObjectPicker *self) {
  return self->m_hoverEnabled;
}

//  writes the data member bool
//      Qt3DRender::Render::ObjectPicker::m_hoverEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ObjectPicker14m_hoverEnabled(
    Qt3DRender::Render::ObjectPicker *self,
    bool value) {
  self->m_hoverEnabled = value;
}

//  reads the data member bool
//      Qt3DRender::Render::ObjectPicker::m_dragEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12ObjectPicker13m_dragEnabled(
    Qt3DRender::Render::ObjectPicker *self) {
  return self->m_dragEnabled;
}

//  writes the data member bool
//      Qt3DRender::Render::ObjectPicker::m_dragEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12ObjectPicker13m_dragEnabled(
    Qt3DRender::Render::ObjectPicker *self,
    bool value) {
  self->m_dragEnabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ObjectPicker, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ObjectPicker() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ObjectPicker>());
}
