//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qbackendnode_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qbackendnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DCore::QBackendNodePrivate that Python can take functions over in. Every Qt3DCore::QBackendNodePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QBackendNodePrivateCall0)(const void *, Qt3DCore::QNode *, int *);
typedef void (*CuteQt3DCore_QBackendNodePrivateCall1)(const void *, Qt3DCore::QNode *, int *);
typedef void (*CuteQt3DCore_QBackendNodePrivateCall2)(const void *, Qt3DCore::QNode *, int *);
typedef void (*CuteQt3DCore_QBackendNodePrivateCall3)(const void *, Qt3DCore::QNode *, int *);
class CuteQt3DCore_QBackendNodePrivate : public Qt3DCore::QBackendNodePrivate {
public:
  using Qt3DCore::QBackendNodePrivate::QBackendNodePrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore19QBackendNodePrivate13addedToEntityEPNS_5QNodeE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore19QBackendNodePrivate17removedFromEntityEPNS_5QNodeE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore19QBackendNodePrivate14componentAddedEPNS_5QNodeE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore19QBackendNodePrivate16componentRemovedEPNS_5QNodeE")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DCore::QBackendNodePrivate::addedToEntity(QNode *frontend)
  void addedToEntity(Qt3DCore::QNode *frontend) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QBackendNodePrivateCall0 call = reinterpret_cast<CuteQt3DCore_QBackendNodePrivateCall0>(taken[0]);
      call(this, frontend, &handled);
      if (handled) return;
    }
    Qt3DCore::QBackendNodePrivate::addedToEntity(frontend);
  }

  //  void Qt3DCore::QBackendNodePrivate::removedFromEntity(QNode
  //      *frontend)
  void removedFromEntity(Qt3DCore::QNode *frontend) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QBackendNodePrivateCall1 call = reinterpret_cast<CuteQt3DCore_QBackendNodePrivateCall1>(taken[1]);
      call(this, frontend, &handled);
      if (handled) return;
    }
    Qt3DCore::QBackendNodePrivate::removedFromEntity(frontend);
  }

  //  void Qt3DCore::QBackendNodePrivate::componentAdded(QNode *frontend)
  void componentAdded(Qt3DCore::QNode *frontend) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QBackendNodePrivateCall2 call = reinterpret_cast<CuteQt3DCore_QBackendNodePrivateCall2>(taken[2]);
      call(this, frontend, &handled);
      if (handled) return;
    }
    Qt3DCore::QBackendNodePrivate::componentAdded(frontend);
  }

  //  void Qt3DCore::QBackendNodePrivate::componentRemoved(QNode *frontend)
  void componentRemoved(Qt3DCore::QNode *frontend) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DCore_QBackendNodePrivateCall3 call = reinterpret_cast<CuteQt3DCore_QBackendNodePrivateCall3>(taken[3]);
      call(this, frontend, &handled);
      if (handled) return;
    }
    Qt3DCore::QBackendNodePrivate::componentRemoved(frontend);
  }
};

//  Qt3DCore::QBackendNodePrivate::QBackendNodePrivate(QBackendNode::Mode
//      mode)
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNodePrivate *ritual_ZN8Qt3DCore19QBackendNodePrivateC1ENS_12QBackendNode4ModeE(
    Qt3DCore::QBackendNode::Mode mode) {
  return new CuteQt3DCore_QBackendNodePrivate(mode);
}

//  Qt3DCore::QBackendNodePrivate::~QBackendNodePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19QBackendNodePrivateD1Ev(
    Qt3DCore::QBackendNodePrivate *self) {
  delete self;
}

//  void Qt3DCore::QBackendNodePrivate::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19QBackendNodePrivate10setEnabledEb(
    Qt3DCore::QBackendNodePrivate *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  QBackendNodePrivate *Qt3DCore::QBackendNodePrivate::get(QBackendNode *n)
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNodePrivate *ritual_ZN8Qt3DCore19QBackendNodePrivate3getEPNS_12QBackendNodeE(
    Qt3DCore::QBackendNode *n) {
  return Qt3DCore::QBackendNodePrivate::get(n);
}

//  QBackendNode *Qt3DCore::QBackendNodePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_ZN8Qt3DCore19QBackendNodePrivate6q_funcEv(
    Qt3DCore::QBackendNodePrivate *self) {
  return self->q_func();
}

//  const QBackendNode *Qt3DCore::QBackendNodePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QBackendNode *ritual_ZNK8Qt3DCore19QBackendNodePrivate6q_funcEv(
    const Qt3DCore::QBackendNodePrivate *self) {
  return self->q_func();
}

//  void Qt3DCore::QBackendNodePrivate::addedToEntity(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19QBackendNodePrivate13addedToEntityEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->addedToEntity(frontend);
}

//  void Qt3DCore::QBackendNodePrivate::removedFromEntity(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19QBackendNodePrivate17removedFromEntityEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->removedFromEntity(frontend);
}

//  void Qt3DCore::QBackendNodePrivate::componentAdded(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19QBackendNodePrivate14componentAddedEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->componentAdded(frontend);
}

//  void Qt3DCore::QBackendNodePrivate::componentRemoved(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore19QBackendNodePrivate16componentRemovedEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->componentRemoved(frontend);
}

//  a Python function taken by a CuteQt3DCore_QBackendNodePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QBackendNodePrivate(
    Qt3DCore::QBackendNodePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QBackendNodePrivate *>(self)->take(key, call);
}

//  void Qt3DCore::QBackendNodePrivate::addedToEntity(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore19QBackendNodePrivate13addedToEntityEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->Qt3DCore::QBackendNodePrivate::addedToEntity(frontend);
}

//  void Qt3DCore::QBackendNodePrivate::removedFromEntity(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore19QBackendNodePrivate17removedFromEntityEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->Qt3DCore::QBackendNodePrivate::removedFromEntity(frontend);
}

//  void Qt3DCore::QBackendNodePrivate::componentAdded(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore19QBackendNodePrivate14componentAddedEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->Qt3DCore::QBackendNodePrivate::componentAdded(frontend);
}

//  void Qt3DCore::QBackendNodePrivate::componentRemoved(QNode *frontend)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore19QBackendNodePrivate16componentRemovedEPNS_5QNodeE(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QNode *frontend) {
  self->Qt3DCore::QBackendNodePrivate::componentRemoved(frontend);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member QBackendNode * Qt3DCore::QBackendNodePrivate::q_ptr
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode *ritual_get_8Qt3DCore19QBackendNodePrivate5q_ptr(
    Qt3DCore::QBackendNodePrivate *self) {
  return self->q_ptr;
}

//  writes the data member QBackendNode *
//      Qt3DCore::QBackendNodePrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19QBackendNodePrivate5q_ptr(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QBackendNode *value) {
  self->q_ptr = value;
}

//  reads the data member QBackendNode::Mode
//      Qt3DCore::QBackendNodePrivate::m_mode
extern "C" Q_DECL_EXPORT
Qt3DCore::QBackendNode::Mode ritual_get_8Qt3DCore19QBackendNodePrivate6m_mode(
    Qt3DCore::QBackendNodePrivate *self) {
  return self->m_mode;
}

//  writes the data member QBackendNode::Mode
//      Qt3DCore::QBackendNodePrivate::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19QBackendNodePrivate6m_mode(
    Qt3DCore::QBackendNodePrivate *self,
    Qt3DCore::QBackendNode::Mode value) {
  self->m_mode = value;
}

//  reads the data member QNodeId Qt3DCore::QBackendNodePrivate::m_peerId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_8Qt3DCore19QBackendNodePrivate8m_peerId(
    Qt3DCore::QBackendNodePrivate *self) {
  return &self->m_peerId;
}

//  writes the data member QNodeId Qt3DCore::QBackendNodePrivate::m_peerId
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19QBackendNodePrivate8m_peerId(
    Qt3DCore::QBackendNodePrivate *self,
    const Qt3DCore::QNodeId *value) {
  self->m_peerId = *value;
}

//  reads the data member bool Qt3DCore::QBackendNodePrivate::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore19QBackendNodePrivate9m_enabled(
    Qt3DCore::QBackendNodePrivate *self) {
  return self->m_enabled;
}

//  writes the data member bool Qt3DCore::QBackendNodePrivate::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore19QBackendNodePrivate9m_enabled(
    Qt3DCore::QBackendNodePrivate *self,
    bool value) {
  self->m_enabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QBackendNodePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QBackendNodePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QBackendNodePrivate>());
}
