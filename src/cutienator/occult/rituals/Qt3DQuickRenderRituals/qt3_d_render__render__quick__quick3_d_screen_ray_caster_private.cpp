//  Written by hand on 2026-11-25 from
//  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/quick3dscreenraycaster_p_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  The header of Quick3DScreenRayCaster is included as well: 'q_func'
//  casts to it, and the private header only declares it.
#include <Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/private/quick3dscreenraycaster_p.h>
#include <Qt3DQuickRender/private/quick3dscreenraycaster_p_p.h>
#include <cstring>

//  A Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate that Python can take functions over in. Every Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall0)(const void *, const QList<Qt3DRender::QRayCasterHit> *, int *);
typedef void (*CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivate : public Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate {
public:
  using Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::Quick3DScreenRayCasterPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender25QAbstractRayCasterPrivate12dispatchHitsERK5QListINS_13QRayCasterHitEE")) {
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

  //  void Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(const
  //      QAbstractRayCaster::Hits &hits)
  void dispatchHits(
      const Qt3DRender::QAbstractRayCaster::Hits &hits) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall0>(taken[0]);
      cuteCall(this, &hits, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DRender::QAbstractRayCasterPrivate::dispatchHits(hits);
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall1 cuteCall = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall1>(taken[1]);
      cuteCall(this, scene, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall2 cuteCall = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall3 cuteCall = reinterpret_cast<CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivateCall3>(taken[3]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::Quick3DScreenRayCasterPriva
//      te()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate *ritual_ZN10Qt3DRender6Render5Quick29Quick3DScreenRayCasterPrivateC1Ev() {
  return new CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivate();
}

//  Quick3DScreenRayCaster
//      *Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Quick::Quick3DScreenRayCaster *ritual_ZN10Qt3DRender6Render5Quick29Quick3DScreenRayCasterPrivate6q_funcEv(
    Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate *self) {
  return self->q_func();
}

//  const Quick3DScreenRayCaster
//      *Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::Render::Quick::Quick3DScreenRayCaster *ritual_ZNK10Qt3DRender6Render5Quick29Quick3DScreenRayCasterPrivate6q_funcEv(
    const Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a
//      CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_Quick_Quick3DScreenRayCasterPrivate(
    Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_Quick_Quick3DScreenRayCasterPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Quick_Quick3DScreenRayCasterPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate>());
}
