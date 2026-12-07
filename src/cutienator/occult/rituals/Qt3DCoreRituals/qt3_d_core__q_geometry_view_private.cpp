//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qgeometryview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qgeometryview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DCore::QGeometryViewPrivate that Python can take functions over in. Every Qt3DCore::QGeometryViewPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QGeometryViewPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DCore_QGeometryViewPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_QGeometryViewPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_QGeometryViewPrivate : public Qt3DCore::QGeometryViewPrivate {
public:
  using Qt3DCore::QGeometryViewPrivate::QGeometryViewPrivate;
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

  //  void Qt3DCore::QGeometryViewPrivate::update()
  void update() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QGeometryViewPrivateCall0 call = reinterpret_cast<CuteQt3DCore_QGeometryViewPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QGeometryViewPrivate::update();
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QGeometryViewPrivateCall1 call = reinterpret_cast<CuteQt3DCore_QGeometryViewPrivateCall1>(taken[1]);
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
      CuteQt3DCore_QGeometryViewPrivateCall2 call = reinterpret_cast<CuteQt3DCore_QGeometryViewPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::QGeometryViewPrivate::QGeometryViewPrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryViewPrivate *ritual_ZN8Qt3DCore20QGeometryViewPrivateC1Ev() {
  return new CuteQt3DCore_QGeometryViewPrivate();
}

//  Qt3DCore::QGeometryViewPrivate::~QGeometryViewPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QGeometryViewPrivateD1Ev(
    Qt3DCore::QGeometryViewPrivate *self) {
  delete self;
}

//  QGeometryViewPrivate *Qt3DCore::QGeometryViewPrivate::get(QGeometryView
//      *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryViewPrivate *ritual_ZN8Qt3DCore20QGeometryViewPrivate3getEPNS_13QGeometryViewE(
    Qt3DCore::QGeometryView *q) {
  return Qt3DCore::QGeometryViewPrivate::get(q);
}

//  void Qt3DCore::QGeometryViewPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QGeometryViewPrivate6updateEv(
    Qt3DCore::QGeometryViewPrivate *self) {
  self->update();
}

//  QGeometryView *Qt3DCore::QGeometryViewPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryView *ritual_ZN8Qt3DCore20QGeometryViewPrivate6q_funcEv(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->q_func();
}

//  const QGeometryView *Qt3DCore::QGeometryViewPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::QGeometryView *ritual_ZNK8Qt3DCore20QGeometryViewPrivate6q_funcEv(
    const Qt3DCore::QGeometryViewPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DCore_QGeometryViewPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QGeometryViewPrivate(
    Qt3DCore::QGeometryViewPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QGeometryViewPrivate *>(self)->take(key, call);
}

//  void Qt3DCore::QGeometryViewPrivate::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore20QGeometryViewPrivate6updateEv(
    Qt3DCore::QGeometryViewPrivate *self) {
  self->Qt3DCore::QGeometryViewPrivate::update();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int Qt3DCore::QGeometryViewPrivate::m_instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate15m_instanceCount(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_instanceCount;
}

//  writes the data member int
//      Qt3DCore::QGeometryViewPrivate::m_instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate15m_instanceCount(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_instanceCount = value;
}

//  reads the data member int Qt3DCore::QGeometryViewPrivate::m_vertexCount
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate13m_vertexCount(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_vertexCount;
}

//  writes the data member int Qt3DCore::QGeometryViewPrivate::m_vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate13m_vertexCount(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_vertexCount = value;
}

//  reads the data member int Qt3DCore::QGeometryViewPrivate::m_indexOffset
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate13m_indexOffset(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_indexOffset;
}

//  writes the data member int Qt3DCore::QGeometryViewPrivate::m_indexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate13m_indexOffset(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_indexOffset = value;
}

//  reads the data member int Qt3DCore::QGeometryViewPrivate::m_firstInstance
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate15m_firstInstance(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_firstInstance;
}

//  writes the data member int
//      Qt3DCore::QGeometryViewPrivate::m_firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate15m_firstInstance(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_firstInstance = value;
}

//  reads the data member int Qt3DCore::QGeometryViewPrivate::m_firstVertex
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate13m_firstVertex(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_firstVertex;
}

//  writes the data member int Qt3DCore::QGeometryViewPrivate::m_firstVertex
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate13m_firstVertex(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_firstVertex = value;
}

//  reads the data member int
//      Qt3DCore::QGeometryViewPrivate::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate23m_indexBufferByteOffset(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_indexBufferByteOffset;
}

//  writes the data member int
//      Qt3DCore::QGeometryViewPrivate::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate23m_indexBufferByteOffset(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_indexBufferByteOffset = value;
}

//  reads the data member int
//      Qt3DCore::QGeometryViewPrivate::m_restartIndexValue
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate19m_restartIndexValue(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_restartIndexValue;
}

//  writes the data member int
//      Qt3DCore::QGeometryViewPrivate::m_restartIndexValue
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate19m_restartIndexValue(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_restartIndexValue = value;
}

//  reads the data member int
//      Qt3DCore::QGeometryViewPrivate::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
int ritual_get_8Qt3DCore20QGeometryViewPrivate18m_verticesPerPatch(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_verticesPerPatch;
}

//  writes the data member int
//      Qt3DCore::QGeometryViewPrivate::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate18m_verticesPerPatch(
    Qt3DCore::QGeometryViewPrivate *self,
    int value) {
  self->m_verticesPerPatch = value;
}

//  reads the data member bool
//      Qt3DCore::QGeometryViewPrivate::m_primitiveRestart
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore20QGeometryViewPrivate18m_primitiveRestart(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_primitiveRestart;
}

//  writes the data member bool
//      Qt3DCore::QGeometryViewPrivate::m_primitiveRestart
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate18m_primitiveRestart(
    Qt3DCore::QGeometryViewPrivate *self,
    bool value) {
  self->m_primitiveRestart = value;
}

//  reads the data member QGeometry *
//      Qt3DCore::QGeometryViewPrivate::m_geometry
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_get_8Qt3DCore20QGeometryViewPrivate10m_geometry(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_geometry;
}

//  writes the data member QGeometry *
//      Qt3DCore::QGeometryViewPrivate::m_geometry
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate10m_geometry(
    Qt3DCore::QGeometryViewPrivate *self,
    Qt3DCore::QGeometry *value) {
  self->m_geometry = value;
}

//  reads the data member QGeometryView::PrimitiveType
//      Qt3DCore::QGeometryViewPrivate::m_primitiveType
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryView::PrimitiveType ritual_get_8Qt3DCore20QGeometryViewPrivate15m_primitiveType(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_primitiveType;
}

//  writes the data member QGeometryView::PrimitiveType
//      Qt3DCore::QGeometryViewPrivate::m_primitiveType
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate15m_primitiveType(
    Qt3DCore::QGeometryViewPrivate *self,
    Qt3DCore::QGeometryView::PrimitiveType value) {
  self->m_primitiveType = value;
}

//  reads the data member bool Qt3DCore::QGeometryViewPrivate::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore20QGeometryViewPrivate7m_dirty(
    Qt3DCore::QGeometryViewPrivate *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DCore::QGeometryViewPrivate::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore20QGeometryViewPrivate7m_dirty(
    Qt3DCore::QGeometryViewPrivate *self,
    bool value) {
  self->m_dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QGeometryViewPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QGeometryViewPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QGeometryViewPrivate>());
}
