//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendersurfaceselector_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendersurfaceselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <cstring>

//  A Qt3DRender::QRenderSurfaceSelectorPrivate that Python can take functions over in. Every Qt3DRender::QRenderSurfaceSelectorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QRenderSurfaceSelectorPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QRenderSurfaceSelectorPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QRenderSurfaceSelectorPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QRenderSurfaceSelectorPrivate : public Qt3DRender::QRenderSurfaceSelectorPrivate {
public:
  using Qt3DRender::QRenderSurfaceSelectorPrivate::QRenderSurfaceSelectorPrivate;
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
      CuteQt3DRender_QRenderSurfaceSelectorPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QRenderSurfaceSelectorPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QRenderSurfaceSelectorPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QRenderSurfaceSelectorPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QRenderSurfaceSelectorPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QRenderSurfaceSelectorPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QRenderSurfaceSelectorPrivate::QRenderSurfaceSelectorPrivate(
//      )
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSurfaceSelectorPrivate *ritual_ZN10Qt3DRender29QRenderSurfaceSelectorPrivateC1Ev() {
  return new CuteQt3DRender_QRenderSurfaceSelectorPrivate();
}

//  Qt3DRender::QRenderSurfaceSelectorPrivate::~QRenderSurfaceSelectorPrivate
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender29QRenderSurfaceSelectorPrivateD1Ev(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  delete self;
}

//  QRenderSurfaceSelector
//      *Qt3DRender::QRenderSurfaceSelectorPrivate::find(QObject *rootObject)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSurfaceSelector *ritual_ZN10Qt3DRender29QRenderSurfaceSelectorPrivate4findEP7QObject(
    QObject *rootObject) {
  return Qt3DRender::QRenderSurfaceSelectorPrivate::find(rootObject);
}

//  void Qt3DRender::QRenderSurfaceSelectorPrivate::setExternalRenderTargetSi
//      ze(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender29QRenderSurfaceSelectorPrivate27setExternalRenderTargetSizeERK5QSize(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    const QSize *size) {
  self->setExternalRenderTargetSize(*size);
}

//  QSize
//      Qt3DRender::QRenderSurfaceSelectorPrivate::externalRenderTargetSize()
//      const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK10Qt3DRender29QRenderSurfaceSelectorPrivate24externalRenderTargetSizeEv(
    const Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  return new QSize(self->externalRenderTargetSize());
}

//  a Python function taken by a
//      CuteQt3DRender_QRenderSurfaceSelectorPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderSurfaceSelectorPrivate(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderSurfaceSelectorPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobjectdefs.h>

//  reads the data member QSurface *
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_surface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_10Qt3DRender29QRenderSurfaceSelectorPrivate9m_surface(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  return self->m_surface;
}

//  writes the data member QSurface *
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_surface
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender29QRenderSurfaceSelectorPrivate9m_surface(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    QSurface *value) {
  self->m_surface = value;
}

//  reads the data member QSize
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_externalRenderTargetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender29QRenderSurfaceSelectorPrivate26m_externalRenderTargetSize(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  return &self->m_externalRenderTargetSize;
}

//  writes the data member QSize
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_externalRenderTargetSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender29QRenderSurfaceSelectorPrivate26m_externalRenderTargetSize(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    const QSize *value) {
  self->m_externalRenderTargetSize = *value;
}

//  reads the data member float
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_surfacePixelRatio
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender29QRenderSurfaceSelectorPrivate19m_surfacePixelRatio(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  return self->m_surfacePixelRatio;
}

//  writes the data member float
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_surfacePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender29QRenderSurfaceSelectorPrivate19m_surfacePixelRatio(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    float value) {
  self->m_surfacePixelRatio = value;
}

//  reads the data member QMetaObject::Connection
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_heightConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_10Qt3DRender29QRenderSurfaceSelectorPrivate12m_heightConn(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  return &self->m_heightConn;
}

//  writes the data member QMetaObject::Connection
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_heightConn
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender29QRenderSurfaceSelectorPrivate12m_heightConn(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_heightConn = *value;
}

//  reads the data member QMetaObject::Connection
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_widthConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_10Qt3DRender29QRenderSurfaceSelectorPrivate11m_widthConn(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  return &self->m_widthConn;
}

//  writes the data member QMetaObject::Connection
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_widthConn
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender29QRenderSurfaceSelectorPrivate11m_widthConn(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_widthConn = *value;
}

//  reads the data member QMetaObject::Connection
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_screenConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_10Qt3DRender29QRenderSurfaceSelectorPrivate12m_screenConn(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self) {
  return &self->m_screenConn;
}

//  writes the data member QMetaObject::Connection
//      Qt3DRender::QRenderSurfaceSelectorPrivate::m_screenConn
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender29QRenderSurfaceSelectorPrivate12m_screenConn(
    Qt3DRender::QRenderSurfaceSelectorPrivate *self,
    const QMetaObject::Connection *value) {
  self->m_screenConn = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderSurfaceSelectorPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderSurfaceSelectorPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderSurfaceSelectorPrivate>());
}
