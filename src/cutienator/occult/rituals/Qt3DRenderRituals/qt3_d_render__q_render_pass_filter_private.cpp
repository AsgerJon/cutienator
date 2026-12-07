//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrenderpassfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrenderpassfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QRenderPassFilterPrivate that Python can take functions over in. Every Qt3DRender::QRenderPassFilterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QRenderPassFilterPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QRenderPassFilterPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QRenderPassFilterPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QRenderPassFilterPrivate : public Qt3DRender::QRenderPassFilterPrivate {
public:
  using Qt3DRender::QRenderPassFilterPrivate::QRenderPassFilterPrivate;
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
      CuteQt3DRender_QRenderPassFilterPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QRenderPassFilterPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QRenderPassFilterPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QRenderPassFilterPrivate::QRenderPassFilterPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPassFilterPrivate *ritual_ZN10Qt3DRender24QRenderPassFilterPrivateC1Ev() {
  return new CuteQt3DRender_QRenderPassFilterPrivate();
}

//  QRenderPassFilter *Qt3DRender::QRenderPassFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPassFilter *ritual_ZN10Qt3DRender24QRenderPassFilterPrivate6q_funcEv(
    Qt3DRender::QRenderPassFilterPrivate *self) {
  return self->q_func();
}

//  const QRenderPassFilter *Qt3DRender::QRenderPassFilterPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderPassFilter *ritual_ZNK10Qt3DRender24QRenderPassFilterPrivate6q_funcEv(
    const Qt3DRender::QRenderPassFilterPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QRenderPassFilterPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderPassFilterPrivate(
    Qt3DRender::QRenderPassFilterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderPassFilterPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qparameter.h>
#include <QtCore/qlist.h>

//  reads the data member QString
//      Qt3DRender::QRenderPassFilterPrivate::m_renderPassName
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender24QRenderPassFilterPrivate16m_renderPassName(
    Qt3DRender::QRenderPassFilterPrivate *self) {
  return new QString(self->m_renderPassName);
}

//  writes the data member QString
//      Qt3DRender::QRenderPassFilterPrivate::m_renderPassName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QRenderPassFilterPrivate16m_renderPassName(
    Qt3DRender::QRenderPassFilterPrivate *self,
    const QString *value) {
  self->m_renderPassName = *value;
}

//  reads the data member QList<QFilterKey *>
//      Qt3DRender::QRenderPassFilterPrivate::m_matchList
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QFilterKey *> *ritual_get_10Qt3DRender24QRenderPassFilterPrivate11m_matchList(
    Qt3DRender::QRenderPassFilterPrivate *self) {
  return &self->m_matchList;
}

//  writes the data member QList<QFilterKey *>
//      Qt3DRender::QRenderPassFilterPrivate::m_matchList
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QRenderPassFilterPrivate11m_matchList(
    Qt3DRender::QRenderPassFilterPrivate *self,
    const QList<Qt3DRender::QFilterKey *> *value) {
  self->m_matchList = *value;
}

//  reads the data member QList<QParameter *>
//      Qt3DRender::QRenderPassFilterPrivate::m_parameters
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QParameter *> *ritual_get_10Qt3DRender24QRenderPassFilterPrivate12m_parameters(
    Qt3DRender::QRenderPassFilterPrivate *self) {
  return &self->m_parameters;
}

//  writes the data member QList<QParameter *>
//      Qt3DRender::QRenderPassFilterPrivate::m_parameters
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender24QRenderPassFilterPrivate12m_parameters(
    Qt3DRender::QRenderPassFilterPrivate *self,
    const QList<Qt3DRender::QParameter *> *value) {
  self->m_parameters = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderPassFilterPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderPassFilterPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderPassFilterPrivate>());
}
