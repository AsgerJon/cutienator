//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qgeometryrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qgeometryrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QGeometryRendererPrivate that Python can take functions over in. Every Qt3DRender::QGeometryRendererPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QGeometryRendererPrivateCall0)(const void *, Qt3DCore::QGeometryView *, int *);
typedef void (*CuteQt3DRender_QGeometryRendererPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QGeometryRendererPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QGeometryRendererPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QGeometryRendererPrivate : public Qt3DRender::QGeometryRendererPrivate {
public:
  using Qt3DRender::QGeometryRendererPrivate::QGeometryRendererPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore22QBoundingVolumePrivate7setViewEPNS_13QGeometryViewE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void
  //      Qt3DRender::QGeometryRendererPrivate::setView(Qt3DCore::QGeometry
  //      View *view)
  void setView(Qt3DCore::QGeometryView *view) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QGeometryRendererPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QGeometryRendererPrivateCall0>(taken[0]);
      call(this, view, &handled);
      if (handled) return;
    }
    Qt3DRender::QGeometryRendererPrivate::setView(view);
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QGeometryRendererPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QGeometryRendererPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QGeometryRendererPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QGeometryRendererPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QGeometryRendererPrivateCall3 call = reinterpret_cast<CuteQt3DRender_QGeometryRendererPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QGeometryRendererPrivate::QGeometryRendererPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRendererPrivate *ritual_ZN10Qt3DRender24QGeometryRendererPrivateC1Ev() {
  return new CuteQt3DRender_QGeometryRendererPrivate();
}

//  Qt3DRender::QGeometryRendererPrivate::~QGeometryRendererPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender24QGeometryRendererPrivateD1Ev(
    Qt3DRender::QGeometryRendererPrivate *self) {
  delete self;
}

//  QGeometryRenderer *Qt3DRender::QGeometryRendererPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer *ritual_ZN10Qt3DRender24QGeometryRendererPrivate6q_funcEv(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->q_func();
}

//  const QGeometryRenderer *Qt3DRender::QGeometryRendererPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QGeometryRenderer *ritual_ZNK10Qt3DRender24QGeometryRendererPrivate6q_funcEv(
    const Qt3DRender::QGeometryRendererPrivate *self) {
  return self->q_func();
}

//  void
//      Qt3DRender::QGeometryRendererPrivate::setView(Qt3DCore::QGeometryView
//      *view)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender24QGeometryRendererPrivate7setViewEPN8Qt3DCore13QGeometryViewE(
    Qt3DRender::QGeometryRendererPrivate *self,
    Qt3DCore::QGeometryView *view) {
  self->setView(view);
}

//  a Python function taken by a CuteQt3DRender_QGeometryRendererPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QGeometryRendererPrivate(
    Qt3DRender::QGeometryRendererPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QGeometryRendererPrivate *>(self)->take(key, call);
}

//  void
//      Qt3DRender::QGeometryRendererPrivate::setView(Qt3DCore::QGeometryView
//      *view)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender24QGeometryRendererPrivate7setViewEPN8Qt3DCore13QGeometryViewE(
    Qt3DRender::QGeometryRendererPrivate *self,
    Qt3DCore::QGeometryView *view) {
  self->Qt3DRender::QGeometryRendererPrivate::setView(view);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate15m_instanceCount(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_instanceCount;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate15m_instanceCount(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_instanceCount = value;
}

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_vertexCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate13m_vertexCount(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_vertexCount;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate13m_vertexCount(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_vertexCount = value;
}

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_indexOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate13m_indexOffset(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_indexOffset;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_indexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate13m_indexOffset(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_indexOffset = value;
}

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_firstInstance
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate15m_firstInstance(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_firstInstance;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate15m_firstInstance(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_firstInstance = value;
}

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_firstVertex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate13m_firstVertex(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_firstVertex;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_firstVertex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate13m_firstVertex(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_firstVertex = value;
}

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate23m_indexBufferByteOffset(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_indexBufferByteOffset;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate23m_indexBufferByteOffset(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_indexBufferByteOffset = value;
}

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_restartIndexValue
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate19m_restartIndexValue(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_restartIndexValue;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_restartIndexValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate19m_restartIndexValue(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_restartIndexValue = value;
}

//  reads the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender24QGeometryRendererPrivate18m_verticesPerPatch(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_verticesPerPatch;
}

//  writes the data member int
//      Qt3DRender::QGeometryRendererPrivate::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate18m_verticesPerPatch(
    Qt3DRender::QGeometryRendererPrivate *self,
    int value) {
  self->m_verticesPerPatch = value;
}

//  reads the data member bool
//      Qt3DRender::QGeometryRendererPrivate::m_primitiveRestart
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender24QGeometryRendererPrivate18m_primitiveRestart(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_primitiveRestart;
}

//  writes the data member bool
//      Qt3DRender::QGeometryRendererPrivate::m_primitiveRestart
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate18m_primitiveRestart(
    Qt3DRender::QGeometryRendererPrivate *self,
    bool value) {
  self->m_primitiveRestart = value;
}

//  reads the data member Qt3DCore::QGeometry *
//      Qt3DRender::QGeometryRendererPrivate::m_geometry
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_get_10Qt3DRender24QGeometryRendererPrivate10m_geometry(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_geometry;
}

//  writes the data member Qt3DCore::QGeometry *
//      Qt3DRender::QGeometryRendererPrivate::m_geometry
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate10m_geometry(
    Qt3DRender::QGeometryRendererPrivate *self,
    Qt3DCore::QGeometry *value) {
  self->m_geometry = value;
}

//  reads the data member QGeometryRenderer::PrimitiveType
//      Qt3DRender::QGeometryRendererPrivate::m_primitiveType
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer::PrimitiveType ritual_get_10Qt3DRender24QGeometryRendererPrivate15m_primitiveType(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_primitiveType;
}

//  writes the data member QGeometryRenderer::PrimitiveType
//      Qt3DRender::QGeometryRendererPrivate::m_primitiveType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate15m_primitiveType(
    Qt3DRender::QGeometryRendererPrivate *self,
    Qt3DRender::QGeometryRenderer::PrimitiveType value) {
  self->m_primitiveType = value;
}

//  reads the data member float
//      Qt3DRender::QGeometryRendererPrivate::m_sortIndex
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender24QGeometryRendererPrivate11m_sortIndex(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return self->m_sortIndex;
}

//  writes the data member float
//      Qt3DRender::QGeometryRendererPrivate::m_sortIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate11m_sortIndex(
    Qt3DRender::QGeometryRendererPrivate *self,
    float value) {
  self->m_sortIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DCore/Qt3DCore>
#include <Qt3DCore/private/qgeometryfactory_p.h>

//  reads the data member Qt3DCore::QGeometryFactoryPtr
//      Qt3DRender::QGeometryRendererPrivate::m_geometryFactory
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QGeometryFactory> *ritual_get_10Qt3DRender24QGeometryRendererPrivate17m_geometryFactory(
    Qt3DRender::QGeometryRendererPrivate *self) {
  return new QSharedPointer<Qt3DCore::QGeometryFactory>(self->m_geometryFactory);
}

//  writes the data member Qt3DCore::QGeometryFactoryPtr
//      Qt3DRender::QGeometryRendererPrivate::m_geometryFactory
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QGeometryRendererPrivate17m_geometryFactory(
    Qt3DRender::QGeometryRendererPrivate *self,
    const QSharedPointer<Qt3DCore::QGeometryFactory> *value) {
  self->m_geometryFactory = value ? *value : QSharedPointer<Qt3DCore::QGeometryFactory>();
}

//  a QSharedPointer<Qt3DCore::QGeometryFactory> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryFactory *ritual_get_Qt3DRender_QGeometryRendererPrivate__qsp_Qt3DCore_QGeometryFactory(
    QSharedPointer<Qt3DCore::QGeometryFactory> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DCore::QGeometryFactory> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QGeometryFactory> *ritual_share_Qt3DRender_QGeometryRendererPrivate__qsp_Qt3DCore_QGeometryFactory(
    Qt3DCore::QGeometryFactory *self) {
  return new QSharedPointer<Qt3DCore::QGeometryFactory>(self);
}

//  a QSharedPointer<Qt3DCore::QGeometryFactory> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QGeometryRendererPrivate__qsp_Qt3DCore_QGeometryFactory(
    QSharedPointer<Qt3DCore::QGeometryFactory> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QGeometryRendererPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QGeometryRendererPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QGeometryRendererPrivate>());
}
