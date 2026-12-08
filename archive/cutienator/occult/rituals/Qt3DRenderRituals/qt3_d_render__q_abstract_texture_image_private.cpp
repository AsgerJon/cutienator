//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qabstracttextureimage_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qabstracttextureimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::QAbstractTextureImagePrivate that Python can take functions over in. Every Qt3DRender::QAbstractTextureImagePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QAbstractTextureImagePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QAbstractTextureImagePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QAbstractTextureImagePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QAbstractTextureImagePrivate : public Qt3DRender::QAbstractTextureImagePrivate {
public:
  using Qt3DRender::QAbstractTextureImagePrivate::QAbstractTextureImagePrivate;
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
      CuteQt3DRender_QAbstractTextureImagePrivateCall0 call = reinterpret_cast<CuteQt3DRender_QAbstractTextureImagePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QAbstractTextureImagePrivateCall1 call = reinterpret_cast<CuteQt3DRender_QAbstractTextureImagePrivateCall1>(taken[1]);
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
      CuteQt3DRender_QAbstractTextureImagePrivateCall2 call = reinterpret_cast<CuteQt3DRender_QAbstractTextureImagePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QAbstractTextureImagePrivate::QAbstractTextureImagePrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTextureImagePrivate *ritual_ZN10Qt3DRender28QAbstractTextureImagePrivateC1Ev() {
  return new CuteQt3DRender_QAbstractTextureImagePrivate();
}

//  Qt3DRender::QAbstractTextureImagePrivate::~QAbstractTextureImagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender28QAbstractTextureImagePrivateD1Ev(
    Qt3DRender::QAbstractTextureImagePrivate *self) {
  delete self;
}

//  QAbstractTextureImage *Qt3DRender::QAbstractTextureImagePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTextureImage *ritual_ZN10Qt3DRender28QAbstractTextureImagePrivate6q_funcEv(
    Qt3DRender::QAbstractTextureImagePrivate *self) {
  return self->q_func();
}

//  const QAbstractTextureImage
//      *Qt3DRender::QAbstractTextureImagePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QAbstractTextureImage *ritual_ZNK10Qt3DRender28QAbstractTextureImagePrivate6q_funcEv(
    const Qt3DRender::QAbstractTextureImagePrivate *self) {
  return self->q_func();
}

//  QTextureImageDataGeneratorPtr
//      Qt3DRender::QAbstractTextureImagePrivate::dataGenerator() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGeneratorPtr *ritual_ZNK10Qt3DRender28QAbstractTextureImagePrivate13dataGeneratorEv(
    const Qt3DRender::QAbstractTextureImagePrivate *self) {
  return new Qt3DRender::QTextureImageDataGeneratorPtr(
      self->dataGenerator());
}

//  a Python function taken by a CuteQt3DRender_QAbstractTextureImagePrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QAbstractTextureImagePrivate(
    Qt3DRender::QAbstractTextureImagePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QAbstractTextureImagePrivate *>(self)->take(key, call);
}

//  a Qt3DRender::QTextureImageDataGeneratorPtr a ritual of
//      Qt3DRender::QAbstractTextureImagePrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QAbstractTextureImagePrivate__Qt3DRender_QTextureImageDataGeneratorPtr(
    Qt3DRender::QTextureImageDataGeneratorPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      Qt3DRender::QAbstractTextureImagePrivate::m_mipLevel
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender28QAbstractTextureImagePrivate10m_mipLevel(
    Qt3DRender::QAbstractTextureImagePrivate *self) {
  return self->m_mipLevel;
}

//  writes the data member int
//      Qt3DRender::QAbstractTextureImagePrivate::m_mipLevel
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QAbstractTextureImagePrivate10m_mipLevel(
    Qt3DRender::QAbstractTextureImagePrivate *self,
    int value) {
  self->m_mipLevel = value;
}

//  reads the data member int
//      Qt3DRender::QAbstractTextureImagePrivate::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender28QAbstractTextureImagePrivate7m_layer(
    Qt3DRender::QAbstractTextureImagePrivate *self) {
  return self->m_layer;
}

//  writes the data member int
//      Qt3DRender::QAbstractTextureImagePrivate::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QAbstractTextureImagePrivate7m_layer(
    Qt3DRender::QAbstractTextureImagePrivate *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::QAbstractTextureImagePrivate::m_face
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::CubeMapFace ritual_get_10Qt3DRender28QAbstractTextureImagePrivate6m_face(
    Qt3DRender::QAbstractTextureImagePrivate *self) {
  return self->m_face;
}

//  writes the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::QAbstractTextureImagePrivate::m_face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QAbstractTextureImagePrivate6m_face(
    Qt3DRender::QAbstractTextureImagePrivate *self,
    Qt3DRender::QAbstractTexture::CubeMapFace value) {
  self->m_face = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qtextureimagedatagenerator.h>

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGenerator *ritual_get_Qt3DRender_QAbstractTextureImagePrivate__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *ritual_share_Qt3DRender_QAbstractTextureImagePrivate__qsp_Qt3DRender_QTextureImageDataGenerator(
    Qt3DRender::QTextureImageDataGenerator *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageDataGenerator>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QAbstractTextureImagePrivate__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QAbstractTextureImagePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QAbstractTextureImagePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QAbstractTextureImagePrivate>());
}
