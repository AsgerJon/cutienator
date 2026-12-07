//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qattribute_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qattribute_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DCore::QAttributePrivate that Python can take functions over in. Every Qt3DCore::QAttributePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QAttributePrivateCall0)(const void *, int *);
typedef void (*CuteQt3DCore_QAttributePrivateCall1)(const void *, Qt3DCore::QScene *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QAttributePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QAttributePrivate : public Qt3DCore::QAttributePrivate {
public:
  using Qt3DCore::QAttributePrivate::QAttributePrivate;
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

  //  void Qt3DCore::QAttributePrivate::update()
  void update() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QAttributePrivateCall0 call = reinterpret_cast<CuteQt3DCore_QAttributePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QAttributePrivate::update();
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QAttributePrivateCall1 call = reinterpret_cast<CuteQt3DCore_QAttributePrivateCall1>(taken[1]);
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
      CuteQt3DCore_QAttributePrivateCall2 call = reinterpret_cast<CuteQt3DCore_QAttributePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAttribute *Qt3DCore::QAttributePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute *ritual_ZN8Qt3DCore17QAttributePrivate6q_funcEv(
    Qt3DCore::QAttributePrivate *self) {
  return self->q_func();
}

//  const QAttribute *Qt3DCore::QAttributePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QAttribute *ritual_ZNK8Qt3DCore17QAttributePrivate6q_funcEv(
    const Qt3DCore::QAttributePrivate *self) {
  return self->q_func();
}

//  Qt3DCore::QAttributePrivate::QAttributePrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttributePrivate *ritual_ZN8Qt3DCore17QAttributePrivateC1Ev() {
  return new CuteQt3DCore_QAttributePrivate();
}

//  void Qt3DCore::QAttributePrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore17QAttributePrivate6updateEv(
    Qt3DCore::QAttributePrivate *self) {
  self->update();
}

//  QAttributePrivate *Qt3DCore::QAttributePrivate::get(QAttribute *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttributePrivate *ritual_ZN8Qt3DCore17QAttributePrivate3getEPNS_10QAttributeE(
    Qt3DCore::QAttribute *q) {
  return Qt3DCore::QAttributePrivate::get(q);
}

//  a Python function taken by a CuteQt3DCore_QAttributePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAttributePrivate(
    Qt3DCore::QAttributePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAttributePrivate *>(self)->take(key, call);
}

//  void Qt3DCore::QAttributePrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore17QAttributePrivate6updateEv(
    Qt3DCore::QAttributePrivate *self) {
  self->Qt3DCore::QAttributePrivate::update();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QBuffer * Qt3DCore::QAttributePrivate::m_buffer
extern "C" Q_DECL_EXPORT
Qt3DCore::QBuffer *ritual_get_8Qt3DCore17QAttributePrivate8m_buffer(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_buffer;
}

//  writes the data member QBuffer * Qt3DCore::QAttributePrivate::m_buffer
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate8m_buffer(
    Qt3DCore::QAttributePrivate *self,
    Qt3DCore::QBuffer *value) {
  self->m_buffer = value;
}

//  reads the data member QString Qt3DCore::QAttributePrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_8Qt3DCore17QAttributePrivate6m_name(
    Qt3DCore::QAttributePrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString Qt3DCore::QAttributePrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate6m_name(
    Qt3DCore::QAttributePrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QAttribute::VertexBaseType
//      Qt3DCore::QAttributePrivate::m_vertexBaseType
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::VertexBaseType ritual_get_8Qt3DCore17QAttributePrivate16m_vertexBaseType(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_vertexBaseType;
}

//  writes the data member QAttribute::VertexBaseType
//      Qt3DCore::QAttributePrivate::m_vertexBaseType
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate16m_vertexBaseType(
    Qt3DCore::QAttributePrivate *self,
    Qt3DCore::QAttribute::VertexBaseType value) {
  self->m_vertexBaseType = value;
}

//  reads the data member uint Qt3DCore::QAttributePrivate::m_vertexSize
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore17QAttributePrivate12m_vertexSize(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_vertexSize;
}

//  writes the data member uint Qt3DCore::QAttributePrivate::m_vertexSize
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate12m_vertexSize(
    Qt3DCore::QAttributePrivate *self,
    uint value) {
  self->m_vertexSize = value;
}

//  reads the data member uint Qt3DCore::QAttributePrivate::m_count
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore17QAttributePrivate7m_count(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_count;
}

//  writes the data member uint Qt3DCore::QAttributePrivate::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate7m_count(
    Qt3DCore::QAttributePrivate *self,
    uint value) {
  self->m_count = value;
}

//  reads the data member uint Qt3DCore::QAttributePrivate::m_byteStride
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore17QAttributePrivate12m_byteStride(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_byteStride;
}

//  writes the data member uint Qt3DCore::QAttributePrivate::m_byteStride
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate12m_byteStride(
    Qt3DCore::QAttributePrivate *self,
    uint value) {
  self->m_byteStride = value;
}

//  reads the data member uint Qt3DCore::QAttributePrivate::m_byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore17QAttributePrivate12m_byteOffset(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_byteOffset;
}

//  writes the data member uint Qt3DCore::QAttributePrivate::m_byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate12m_byteOffset(
    Qt3DCore::QAttributePrivate *self,
    uint value) {
  self->m_byteOffset = value;
}

//  reads the data member uint Qt3DCore::QAttributePrivate::m_divisor
extern "C" Q_DECL_EXPORT
uint ritual_get_8Qt3DCore17QAttributePrivate9m_divisor(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_divisor;
}

//  writes the data member uint Qt3DCore::QAttributePrivate::m_divisor
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate9m_divisor(
    Qt3DCore::QAttributePrivate *self,
    uint value) {
  self->m_divisor = value;
}

//  reads the data member QAttribute::AttributeType
//      Qt3DCore::QAttributePrivate::m_attributeType
extern "C" Q_DECL_EXPORT
Qt3DCore::QAttribute::AttributeType ritual_get_8Qt3DCore17QAttributePrivate15m_attributeType(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_attributeType;
}

//  writes the data member QAttribute::AttributeType
//      Qt3DCore::QAttributePrivate::m_attributeType
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate15m_attributeType(
    Qt3DCore::QAttributePrivate *self,
    Qt3DCore::QAttribute::AttributeType value) {
  self->m_attributeType = value;
}

//  reads the data member bool Qt3DCore::QAttributePrivate::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore17QAttributePrivate7m_dirty(
    Qt3DCore::QAttributePrivate *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DCore::QAttributePrivate::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore17QAttributePrivate7m_dirty(
    Qt3DCore::QAttributePrivate *self,
    bool value) {
  self->m_dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QAttributePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QAttributePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QAttributePrivate>());
}
