//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qtexture_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QTextureLoaderPrivate that Python can take functions over in. Every Qt3DRender::QTextureLoaderPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QTextureLoaderPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QTextureLoaderPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QTextureLoaderPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QTextureLoaderPrivate : public Qt3DRender::QTextureLoaderPrivate {
public:
  using Qt3DRender::QTextureLoaderPrivate::QTextureLoaderPrivate;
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

  //  void Qt3DRender::QTextureLoaderPrivate::setScene(Qt3DCore::QScene
  //      *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QTextureLoaderPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QTextureLoaderPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DRender::QTextureLoaderPrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QTextureLoaderPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QTextureLoaderPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QTextureLoaderPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QTextureLoaderPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QTextureLoaderPrivate::QTextureLoaderPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureLoaderPrivate *ritual_ZN10Qt3DRender21QTextureLoaderPrivateC1Ev() {
  return new CuteQt3DRender_QTextureLoaderPrivate();
}

//  QTextureLoader *Qt3DRender::QTextureLoaderPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureLoader *ritual_ZN10Qt3DRender21QTextureLoaderPrivate6q_funcEv(
    Qt3DRender::QTextureLoaderPrivate *self) {
  return self->q_func();
}

//  const QTextureLoader *Qt3DRender::QTextureLoaderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QTextureLoader *ritual_ZNK10Qt3DRender21QTextureLoaderPrivate6q_funcEv(
    const Qt3DRender::QTextureLoaderPrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QTextureLoaderPrivate::setScene(Qt3DCore::QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21QTextureLoaderPrivate8setSceneEPN8Qt3DCore6QSceneE(
    Qt3DRender::QTextureLoaderPrivate *self,
    Qt3DCore::QScene *scene) {
  self->setScene(scene);
}

//  void Qt3DRender::QTextureLoaderPrivate::updateGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21QTextureLoaderPrivate15updateGeneratorEv(
    Qt3DRender::QTextureLoaderPrivate *self) {
  self->updateGenerator();
}

//  a Python function taken by a CuteQt3DRender_QTextureLoaderPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QTextureLoaderPrivate(
    Qt3DRender::QTextureLoaderPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QTextureLoaderPrivate *>(self)->take(key, call);
}

//  void Qt3DRender::QTextureLoaderPrivate::setScene(Qt3DCore::QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender21QTextureLoaderPrivate8setSceneEPN8Qt3DCore6QSceneE(
    Qt3DRender::QTextureLoaderPrivate *self,
    Qt3DCore::QScene *scene) {
  self->Qt3DRender::QTextureLoaderPrivate::setScene(scene);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  reads the data member QUrl Qt3DRender::QTextureLoaderPrivate::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender21QTextureLoaderPrivate8m_source(
    Qt3DRender::QTextureLoaderPrivate *self) {
  return &self->m_source;
}

//  writes the data member QUrl Qt3DRender::QTextureLoaderPrivate::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QTextureLoaderPrivate8m_source(
    Qt3DRender::QTextureLoaderPrivate *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member bool Qt3DRender::QTextureLoaderPrivate::m_mirrored
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender21QTextureLoaderPrivate10m_mirrored(
    Qt3DRender::QTextureLoaderPrivate *self) {
  return self->m_mirrored;
}

//  writes the data member bool Qt3DRender::QTextureLoaderPrivate::m_mirrored
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QTextureLoaderPrivate10m_mirrored(
    Qt3DRender::QTextureLoaderPrivate *self,
    bool value) {
  self->m_mirrored = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QTextureLoaderPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QTextureLoaderPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QTextureLoaderPrivate>());
}
