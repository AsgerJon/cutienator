//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qpaintedtextureimage_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qpaintedtextureimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QPaintedTextureImagePrivate that Python can take functions over in. Every Qt3DRender::QPaintedTextureImagePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QPaintedTextureImagePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QPaintedTextureImagePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QPaintedTextureImagePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QPaintedTextureImagePrivate : public Qt3DRender::QPaintedTextureImagePrivate {
public:
  using Qt3DRender::QPaintedTextureImagePrivate::QPaintedTextureImagePrivate;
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
      CuteQt3DRender_QPaintedTextureImagePrivateCall0 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImagePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QPaintedTextureImagePrivateCall1 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImagePrivateCall1>(taken[1]);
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
      CuteQt3DRender_QPaintedTextureImagePrivateCall2 call = reinterpret_cast<CuteQt3DRender_QPaintedTextureImagePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QPaintedTextureImagePrivate::QPaintedTextureImagePrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPaintedTextureImagePrivate *ritual_ZN10Qt3DRender27QPaintedTextureImagePrivateC1Ev() {
  return new CuteQt3DRender_QPaintedTextureImagePrivate();
}

//  Qt3DRender::QPaintedTextureImagePrivate::~QPaintedTextureImagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender27QPaintedTextureImagePrivateD1Ev(
    Qt3DRender::QPaintedTextureImagePrivate *self) {
  delete self;
}

//  QPaintedTextureImage *Qt3DRender::QPaintedTextureImagePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPaintedTextureImage *ritual_ZN10Qt3DRender27QPaintedTextureImagePrivate6q_funcEv(
    Qt3DRender::QPaintedTextureImagePrivate *self) {
  return self->q_func();
}

//  const QPaintedTextureImage
//      *Qt3DRender::QPaintedTextureImagePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPaintedTextureImage *ritual_ZNK10Qt3DRender27QPaintedTextureImagePrivate6q_funcEv(
    const Qt3DRender::QPaintedTextureImagePrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QPaintedTextureImagePrivate::repaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender27QPaintedTextureImagePrivate7repaintEv(
    Qt3DRender::QPaintedTextureImagePrivate *self) {
  self->repaint();
}

//  a Python function taken by a CuteQt3DRender_QPaintedTextureImagePrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QPaintedTextureImagePrivate(
    Qt3DRender::QPaintedTextureImagePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QPaintedTextureImagePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  reads the data member QSize
//      Qt3DRender::QPaintedTextureImagePrivate::m_imageSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender27QPaintedTextureImagePrivate11m_imageSize(
    Qt3DRender::QPaintedTextureImagePrivate *self) {
  return &self->m_imageSize;
}

//  writes the data member QSize
//      Qt3DRender::QPaintedTextureImagePrivate::m_imageSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender27QPaintedTextureImagePrivate11m_imageSize(
    Qt3DRender::QPaintedTextureImagePrivate *self,
    const QSize *value) {
  self->m_imageSize = *value;
}

//  reads the data member qreal
//      Qt3DRender::QPaintedTextureImagePrivate::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_10Qt3DRender27QPaintedTextureImagePrivate18m_devicePixelRatio(
    Qt3DRender::QPaintedTextureImagePrivate *self) {
  return self->m_devicePixelRatio;
}

//  writes the data member qreal
//      Qt3DRender::QPaintedTextureImagePrivate::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender27QPaintedTextureImagePrivate18m_devicePixelRatio(
    Qt3DRender::QPaintedTextureImagePrivate *self,
    qreal value) {
  self->m_devicePixelRatio = value;
}

//  reads the data member quint64
//      Qt3DRender::QPaintedTextureImagePrivate::m_generation
extern "C" Q_DECL_EXPORT
quint64 ritual_get_10Qt3DRender27QPaintedTextureImagePrivate12m_generation(
    Qt3DRender::QPaintedTextureImagePrivate *self) {
  return self->m_generation;
}

//  writes the data member quint64
//      Qt3DRender::QPaintedTextureImagePrivate::m_generation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender27QPaintedTextureImagePrivate12m_generation(
    Qt3DRender::QPaintedTextureImagePrivate *self,
    quint64 value) {
  self->m_generation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qtextureimagedatagenerator.h>

//  reads the data member QTextureImageDataGeneratorPtr
//      Qt3DRender::QPaintedTextureImagePrivate::m_currentGenerator
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *ritual_get_10Qt3DRender27QPaintedTextureImagePrivate18m_currentGenerator(
    Qt3DRender::QPaintedTextureImagePrivate *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageDataGenerator>(self->m_currentGenerator);
}

//  writes the data member QTextureImageDataGeneratorPtr
//      Qt3DRender::QPaintedTextureImagePrivate::m_currentGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender27QPaintedTextureImagePrivate18m_currentGenerator(
    Qt3DRender::QPaintedTextureImagePrivate *self,
    const QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *value) {
  self->m_currentGenerator = value ? *value : QSharedPointer<Qt3DRender::QTextureImageDataGenerator>();
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGenerator *ritual_get_Qt3DRender_QPaintedTextureImagePrivate__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *ritual_share_Qt3DRender_QPaintedTextureImagePrivate__qsp_Qt3DRender_QTextureImageDataGenerator(
    Qt3DRender::QTextureImageDataGenerator *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageDataGenerator>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QPaintedTextureImagePrivate__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QPaintedTextureImagePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QPaintedTextureImagePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QPaintedTextureImagePrivate>());
}
