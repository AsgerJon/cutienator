//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qbuffer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <QtCore/qbuffer.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qbuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>

//  A Qt3DCore::QBufferPrivate that Python can take functions over in. Every Qt3DCore::QBufferPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QBufferPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DCore_QBufferPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QBufferPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QBufferPrivate : public Qt3DCore::QBufferPrivate {
public:
  using Qt3DCore::QBufferPrivate::QBufferPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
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

  //  void Qt3DCore::QBufferPrivate::update()
  void update() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QBufferPrivateCall0 call = reinterpret_cast<CuteQt3DCore_QBufferPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QBufferPrivate::update();
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QBufferPrivateCall1 call = reinterpret_cast<CuteQt3DCore_QBufferPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QBufferPrivateCall2 call = reinterpret_cast<CuteQt3DCore_QBufferPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QBuffer *Qt3DCore::QBufferPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_ZN8Qt3DCore14QBufferPrivate6q_funcEv(
    Qt3DCore::QBufferPrivate *self) {
  return self->q_func();
}

//  const QBuffer *Qt3DCore::QBufferPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QBuffer *ritual_ZNK8Qt3DCore14QBufferPrivate6q_funcEv(
    const Qt3DCore::QBufferPrivate *self) {
  return self->q_func();
}

//  Qt3DCore::QBufferPrivate::QBufferPrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QBufferPrivate *ritual_ZN8Qt3DCore14QBufferPrivateC1Ev() {
  return new CuteQt3DCore_QBufferPrivate();
}

//  QBufferPrivate *Qt3DCore::QBufferPrivate::get(QBuffer *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::QBufferPrivate *ritual_ZN8Qt3DCore14QBufferPrivate3getEPNS_7QBufferE(
    Qt3DCore::QBuffer *q) {
  return Qt3DCore::QBufferPrivate::get(q);
}

//  void Qt3DCore::QBufferPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QBufferPrivate6updateEv(
    Qt3DCore::QBufferPrivate *self) {
  self->update();
}

//  void Qt3DCore::QBufferPrivate::setData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore14QBufferPrivate7setDataERK10QByteArray(
    Qt3DCore::QBufferPrivate *self,
    const QByteArray *data) {
  self->setData(*data);
}

//  a Python function taken by a CuteQt3DCore_QBufferPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QBufferPrivate(
    Qt3DCore::QBufferPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QBufferPrivate *>(self)->take(key, call);
}

//  void Qt3DCore::QBufferPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore14QBufferPrivate6updateEv(
    Qt3DCore::QBufferPrivate *self) {
  self->Qt3DCore::QBufferPrivate::update();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray Qt3DCore::QBufferPrivate::m_data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8Qt3DCore14QBufferPrivate6m_data(
    Qt3DCore::QBufferPrivate *self) {
  return &self->m_data;
}

//  writes the data member QByteArray Qt3DCore::QBufferPrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QBufferPrivate6m_data(
    Qt3DCore::QBufferPrivate *self,
    const QByteArray *value) {
  self->m_data = *value;
}

//  reads the data member QBuffer::UsageType
//      Qt3DCore::QBufferPrivate::m_usage
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer::UsageType ritual_get_8Qt3DCore14QBufferPrivate7m_usage(
    Qt3DCore::QBufferPrivate *self) {
  return self->m_usage;
}

//  writes the data member QBuffer::UsageType
//      Qt3DCore::QBufferPrivate::m_usage
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QBufferPrivate7m_usage(
    Qt3DCore::QBufferPrivate *self,
    Qt3DCore::QBuffer::UsageType value) {
  self->m_usage = value;
}

//  reads the data member QBuffer::AccessType
//      Qt3DCore::QBufferPrivate::m_access
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer::AccessType ritual_get_8Qt3DCore14QBufferPrivate8m_access(
    Qt3DCore::QBufferPrivate *self) {
  return self->m_access;
}

//  writes the data member QBuffer::AccessType
//      Qt3DCore::QBufferPrivate::m_access
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QBufferPrivate8m_access(
    Qt3DCore::QBufferPrivate *self,
    Qt3DCore::QBuffer::AccessType value) {
  self->m_access = value;
}

//  reads the data member bool Qt3DCore::QBufferPrivate::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore14QBufferPrivate7m_dirty(
    Qt3DCore::QBufferPrivate *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DCore::QBufferPrivate::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore14QBufferPrivate7m_dirty(
    Qt3DCore::QBufferPrivate *self,
    bool value) {
  self->m_dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QBufferPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QBufferPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QBufferPrivate>());
}
