//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/scene2d_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickScene2D/private/qt3dquickscene2d_global_p.h>
#include <Qt3DQuickScene2D/Qt3DQuickScene2D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene2D/private/scene2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>
#include <Qt3DRender/Qt3DRender>

//  A Qt3DRender::Render::Quick::Scene2D that Python can take functions over in. Every Qt3DRender::Render::Quick::Scene2D
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_Quick_Scene2DCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_Quick_Scene2D : public Qt3DRender::Render::Quick::Scene2D {
public:
  using Qt3DRender::Render::Quick::Scene2D::Scene2D;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::Quick::Scene2D::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_Quick_Scene2DCall0 call = reinterpret_cast<CuteQt3DRender_Render_Quick_Scene2DCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::Quick::Scene2D::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::Quick::Scene2D::Scene2D()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Quick::Scene2D *ritual_ZN10Qt3DRender6Render5Quick7Scene2DC1Ev() {
  return new CuteQt3DRender_Render_Quick_Scene2D();
}

//  Qt3DRender::Render::Quick::Scene2D::~Scene2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2DD1Ev(
    Qt3DRender::Render::Quick::Scene2D *self) {
  delete self;
}

//  void Qt3DRender::Render::Quick::Scene2D::render()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D6renderEv(
    Qt3DRender::Render::Quick::Scene2D *self) {
  self->render();
}

//  void Qt3DRender::Render::Quick::Scene2D::initializeRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D16initializeRenderEv(
    Qt3DRender::Render::Quick::Scene2D *self) {
  self->initializeRender();
}

//  void Qt3DRender::Render::Quick::Scene2D::setSharedObject(Qt3DRender::Quic
//      k::Scene2DSharedObjectPtr sharedObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D15setSharedObjectE14QSharedPointerINS_5Quick19Scene2DSharedObjectEE(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DRender::Quick::Scene2DSharedObjectPtr *sharedObject) {
  self->setSharedObject(*sharedObject);
}

//  void Qt3DRender::Render::Quick::Scene2D::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D10invalidateEv(
    Qt3DRender::Render::Quick::Scene2D *self) {
  self->invalidate();
}

//  void Qt3DRender::Render::Quick::Scene2D::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D7cleanupEv(
    Qt3DRender::Render::Quick::Scene2D *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::Quick::Scene2D::setOutput(Qt3DCore::QNodeId
//      outputId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D9setOutputEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DCore::QNodeId *outputId) {
  self->setOutput(*outputId);
}

//  void Qt3DRender::Render::Quick::Scene2D::initializeSharedObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D22initializeSharedObjectEv(
    Qt3DRender::Render::Quick::Scene2D *self) {
  self->initializeSharedObject();
}

//  void Qt3DRender::Render::Quick::Scene2D::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DRender::Render::Quick::Scene2D::syncRenderControl()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D17syncRenderControlEv(
    Qt3DRender::Render::Quick::Scene2D *self) {
  self->syncRenderControl();
}

//  bool Qt3DRender::Render::Quick::Scene2D::registerObjectPickerEvents(Qt3DC
//      ore::QEntity *qentity)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render5Quick7Scene2D26registerObjectPickerEventsEPN8Qt3DCore7QEntityE(
    Qt3DRender::Render::Quick::Scene2D *self,
    Qt3DCore::QEntity *qentity) {
  return self->registerObjectPickerEvents(qentity);
}

//  void Qt3DRender::Render::Quick::Scene2D::unregisterObjectPickerEvents(Qt3
//      DCore::QNodeId entityId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D28unregisterObjectPickerEventsEN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DCore::QNodeId *entityId) {
  self->unregisterObjectPickerEvents(*entityId);
}

//  void Qt3DRender::Render::Quick::Scene2D::handlePickEvent(int type, const
//      QPickEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render5Quick7Scene2D15handlePickEventEiPKNS_10QPickEventE(
    Qt3DRender::Render::Quick::Scene2D *self,
    int type,
    const Qt3DRender::QPickEvent *ev) {
  self->handlePickEvent(type, ev);
}

//  a Python function taken by a CuteQt3DRender_Render_Quick_Scene2D, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_Quick_Scene2D(
    Qt3DRender::Render::Quick::Scene2D *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_Quick_Scene2D *>(self)->take(key, call);
}

//  void Qt3DRender::Render::Quick::Scene2D::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render5Quick7Scene2D16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::Quick::Scene2D::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/attachmentpack_p.h>
#include <QtCore/qsize.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qlist.h>

//  reads the data member QOffscreenSurface *
//      Qt3DRender::Render::Quick::Scene2D::m_surface
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_get_10Qt3DRender6Render5Quick7Scene2D9m_surface(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_surface;
}

//  writes the data member QOffscreenSurface *
//      Qt3DRender::Render::Quick::Scene2D::m_surface
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D9m_surface(
    Qt3DRender::Render::Quick::Scene2D *self,
    QOffscreenSurface *value) {
  self->m_surface = value;
}

//  reads the data member QOpenGLContext *
//      Qt3DRender::Render::Quick::Scene2D::m_context
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_10Qt3DRender6Render5Quick7Scene2D9m_context(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_context;
}

//  writes the data member QOpenGLContext *
//      Qt3DRender::Render::Quick::Scene2D::m_context
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D9m_context(
    Qt3DRender::Render::Quick::Scene2D *self,
    QOpenGLContext *value) {
  self->m_context = value;
}

//  reads the data member QOpenGLContext *
//      Qt3DRender::Render::Quick::Scene2D::m_shareContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_shareContext(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_shareContext;
}

//  writes the data member QOpenGLContext *
//      Qt3DRender::Render::Quick::Scene2D::m_shareContext
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_shareContext(
    Qt3DRender::Render::Quick::Scene2D *self,
    QOpenGLContext *value) {
  self->m_shareContext = value;
}

//  reads the data member QRhi * Qt3DRender::Render::Quick::Scene2D::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_10Qt3DRender6Render5Quick7Scene2D5m_rhi(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_rhi;
}

//  writes the data member QRhi * Qt3DRender::Render::Quick::Scene2D::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D5m_rhi(
    Qt3DRender::Render::Quick::Scene2D *self,
    QRhi *value) {
  self->m_rhi = value;
}

//  reads the data member QThread *
//      Qt3DRender::Render::Quick::Scene2D::m_renderThread
extern "C" Q_DECL_EXPORT
QThread *ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_renderThread(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_renderThread;
}

//  writes the data member QThread *
//      Qt3DRender::Render::Quick::Scene2D::m_renderThread
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_renderThread(
    Qt3DRender::Render::Quick::Scene2D *self,
    QThread *value) {
  self->m_renderThread = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Quick::Scene2D::m_outputId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render5Quick7Scene2D10m_outputId(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return &self->m_outputId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Quick::Scene2D::m_outputId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D10m_outputId(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DCore::QNodeId *value) {
  self->m_outputId = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Quick::Scene2D::m_peerId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render5Quick7Scene2D8m_peerId(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return &self->m_peerId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Quick::Scene2D::m_peerId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D8m_peerId(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DCore::QNodeId *value) {
  self->m_peerId = *value;
}

//  reads the data member Qt3DRender::Render::Attachment
//      Qt3DRender::Render::Quick::Scene2D::m_attachmentData
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Attachment *ritual_get_10Qt3DRender6Render5Quick7Scene2D16m_attachmentData(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return &self->m_attachmentData;
}

//  writes the data member Qt3DRender::Render::Attachment
//      Qt3DRender::Render::Quick::Scene2D::m_attachmentData
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D16m_attachmentData(
    Qt3DRender::Render::Quick::Scene2D *self,
    const Qt3DRender::Render::Attachment *value) {
  self->m_attachmentData = *value;
}

//  reads the data member QSize
//      Qt3DRender::Render::Quick::Scene2D::m_textureSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender6Render5Quick7Scene2D13m_textureSize(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return &self->m_textureSize;
}

//  writes the data member QSize
//      Qt3DRender::Render::Quick::Scene2D::m_textureSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D13m_textureSize(
    Qt3DRender::Render::Quick::Scene2D *self,
    const QSize *value) {
  self->m_textureSize = *value;
}

//  reads the data member bool
//      Qt3DRender::Render::Quick::Scene2D::m_initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render5Quick7Scene2D13m_initialized(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_initialized;
}

//  writes the data member bool
//      Qt3DRender::Render::Quick::Scene2D::m_initialized
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D13m_initialized(
    Qt3DRender::Render::Quick::Scene2D *self,
    bool value) {
  self->m_initialized = value;
}

//  reads the data member bool
//      Qt3DRender::Render::Quick::Scene2D::m_renderInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render5Quick7Scene2D19m_renderInitialized(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_renderInitialized;
}

//  writes the data member bool
//      Qt3DRender::Render::Quick::Scene2D::m_renderInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D19m_renderInitialized(
    Qt3DRender::Render::Quick::Scene2D *self,
    bool value) {
  self->m_renderInitialized = value;
}

//  reads the data member bool
//      Qt3DRender::Render::Quick::Scene2D::m_mouseEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_mouseEnabled(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_mouseEnabled;
}

//  writes the data member bool
//      Qt3DRender::Render::Quick::Scene2D::m_mouseEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_mouseEnabled(
    Qt3DRender::Render::Quick::Scene2D *self,
    bool value) {
  self->m_mouseEnabled = value;
}

//  reads the data member Qt3DRender::Quick::QScene2D::RenderPolicy
//      Qt3DRender::Render::Quick::Scene2D::m_renderPolicy
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::QScene2D::RenderPolicy ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_renderPolicy(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return self->m_renderPolicy;
}

//  writes the data member Qt3DRender::Quick::QScene2D::RenderPolicy
//      Qt3DRender::Render::Quick::Scene2D::m_renderPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_renderPolicy(
    Qt3DRender::Render::Quick::Scene2D *self,
    Qt3DRender::Quick::QScene2D::RenderPolicy value) {
  self->m_renderPolicy = value;
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::Quick::Scene2D::m_entities
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender6Render5Quick7Scene2D10m_entities(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return &self->m_entities;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Render::Quick::Scene2D::m_entities
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D10m_entities(
    Qt3DRender::Render::Quick::Scene2D *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->m_entities = *value;
}

//  reads the data member QList<QMetaObject::Connection>
//      Qt3DRender::Render::Quick::Scene2D::m_connections
extern "C" Q_DECL_EXPORT
QList<QMetaObject::Connection> *ritual_get_10Qt3DRender6Render5Quick7Scene2D13m_connections(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return &self->m_connections;
}

//  writes the data member QList<QMetaObject::Connection>
//      Qt3DRender::Render::Quick::Scene2D::m_connections
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D13m_connections(
    Qt3DRender::Render::Quick::Scene2D *self,
    const QList<QMetaObject::Connection> *value) {
  self->m_connections = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DQuickScene2D/private/scene2dsharedobject_p.h>
#include <Qt3DRender/qpickevent.h>

//  reads the data member
//      QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>
//      Qt3DRender::Render::Quick::Scene2D::m_sharedObject
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_sharedObject(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return new QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>(self->m_sharedObject);
}

//  writes the data member
//      QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>
//      Qt3DRender::Render::Quick::Scene2D::m_sharedObject
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_sharedObject(
    Qt3DRender::Render::Quick::Scene2D *self,
    const QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *value) {
  self->m_sharedObject = value ? *value : QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>();
}

//  reads the data member Qt3DRender::QPickEventPtr
//      Qt3DRender::Render::Quick::Scene2D::m_cachedPickEvent
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QPickEvent> *ritual_get_10Qt3DRender6Render5Quick7Scene2D17m_cachedPickEvent(
    Qt3DRender::Render::Quick::Scene2D *self) {
  return new QSharedPointer<Qt3DRender::QPickEvent>(self->m_cachedPickEvent);
}

//  writes the data member Qt3DRender::QPickEventPtr
//      Qt3DRender::Render::Quick::Scene2D::m_cachedPickEvent
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render5Quick7Scene2D17m_cachedPickEvent(
    Qt3DRender::Render::Quick::Scene2D *self,
    const QSharedPointer<Qt3DRender::QPickEvent> *value) {
  self->m_cachedPickEvent = value ? *value : QSharedPointer<Qt3DRender::QPickEvent>();
}

//  a QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::Scene2DSharedObject *ritual_get_Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_Quick_Scene2DSharedObject(
    QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *ritual_share_Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_Quick_Scene2DSharedObject(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return new QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>(self);
}

//  a QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_Quick_Scene2DSharedObject(
    QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *self) {
  delete self;
}

//  a QSharedPointer<Qt3DRender::QPickEvent> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickEvent *ritual_get_Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_QPickEvent(
    QSharedPointer<Qt3DRender::QPickEvent> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QPickEvent> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QPickEvent> *ritual_share_Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_QPickEvent(
    Qt3DRender::QPickEvent *self) {
  return new QSharedPointer<Qt3DRender::QPickEvent>(self);
}

//  a QSharedPointer<Qt3DRender::QPickEvent> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_QPickEvent(
    QSharedPointer<Qt3DRender::QPickEvent> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Quick::Scene2D, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Quick_Scene2D() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Quick::Scene2D>());
}
