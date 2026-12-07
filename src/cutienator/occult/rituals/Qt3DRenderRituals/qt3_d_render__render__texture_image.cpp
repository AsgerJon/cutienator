//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/textureimage_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/textureimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::Render::TextureImage that Python can take functions over in. Every Qt3DRender::Render::TextureImage
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_TextureImageCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_TextureImage : public Qt3DRender::Render::TextureImage {
public:
  using Qt3DRender::Render::TextureImage::TextureImage;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::TextureImage::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_TextureImageCall0 call = reinterpret_cast<CuteQt3DRender_Render_TextureImageCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::TextureImage::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::TextureImage::TextureImage()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureImage *ritual_ZN10Qt3DRender6Render12TextureImageC1Ev() {
  return new CuteQt3DRender_Render_TextureImage();
}

//  Qt3DRender::Render::TextureImage::~TextureImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12TextureImageD1Ev(
    Qt3DRender::Render::TextureImage *self) {
  delete self;
}

//  void Qt3DRender::Render::TextureImage::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12TextureImage7cleanupEv(
    Qt3DRender::Render::TextureImage *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::TextureImage::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12TextureImage16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::TextureImage *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  int Qt3DRender::Render::TextureImage::layer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12TextureImage5layerEv(
    const Qt3DRender::Render::TextureImage *self) {
  return self->layer();
}

//  int Qt3DRender::Render::TextureImage::mipLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12TextureImage8mipLevelEv(
    const Qt3DRender::Render::TextureImage *self) {
  return self->mipLevel();
}

//  QAbstractTexture::CubeMapFace Qt3DRender::Render::TextureImage::face()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::CubeMapFace ritual_ZNK10Qt3DRender6Render12TextureImage4faceEv(
    const Qt3DRender::Render::TextureImage *self) {
  return self->face();
}

//  QTextureImageDataGeneratorPtr
//      Qt3DRender::Render::TextureImage::dataGenerator() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGeneratorPtr *ritual_ZNK10Qt3DRender6Render12TextureImage13dataGeneratorEv(
    const Qt3DRender::Render::TextureImage *self) {
  return new Qt3DRender::QTextureImageDataGeneratorPtr(
      self->dataGenerator());
}

//  bool Qt3DRender::Render::TextureImage::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12TextureImage7isDirtyEv(
    const Qt3DRender::Render::TextureImage *self) {
  return self->isDirty();
}

//  void Qt3DRender::Render::TextureImage::unsetDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12TextureImage10unsetDirtyEv(
    Qt3DRender::Render::TextureImage *self) {
  self->unsetDirty();
}

//  a Python function taken by a CuteQt3DRender_Render_TextureImage, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_TextureImage(
    Qt3DRender::Render::TextureImage *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_TextureImage *>(self)->take(key, call);
}

//  void Qt3DRender::Render::TextureImage::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render12TextureImage16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::TextureImage *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::TextureImage::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  a Qt3DRender::QTextureImageDataGeneratorPtr a ritual of
//      Qt3DRender::Render::TextureImage gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_TextureImage__Qt3DRender_QTextureImageDataGeneratorPtr(
    Qt3DRender::QTextureImageDataGeneratorPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool Qt3DRender::Render::TextureImage::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12TextureImage7m_dirty(
    Qt3DRender::Render::TextureImage *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DRender::Render::TextureImage::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12TextureImage7m_dirty(
    Qt3DRender::Render::TextureImage *self,
    bool value) {
  self->m_dirty = value;
}

//  reads the data member int Qt3DRender::Render::TextureImage::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12TextureImage7m_layer(
    Qt3DRender::Render::TextureImage *self) {
  return self->m_layer;
}

//  writes the data member int Qt3DRender::Render::TextureImage::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12TextureImage7m_layer(
    Qt3DRender::Render::TextureImage *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member int Qt3DRender::Render::TextureImage::m_mipLevel
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12TextureImage10m_mipLevel(
    Qt3DRender::Render::TextureImage *self) {
  return self->m_mipLevel;
}

//  writes the data member int Qt3DRender::Render::TextureImage::m_mipLevel
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12TextureImage10m_mipLevel(
    Qt3DRender::Render::TextureImage *self,
    int value) {
  self->m_mipLevel = value;
}

//  reads the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::Render::TextureImage::m_face
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::CubeMapFace ritual_get_10Qt3DRender6Render12TextureImage6m_face(
    Qt3DRender::Render::TextureImage *self) {
  return self->m_face;
}

//  writes the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::Render::TextureImage::m_face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12TextureImage6m_face(
    Qt3DRender::Render::TextureImage *self,
    Qt3DRender::QAbstractTexture::CubeMapFace value) {
  self->m_face = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qtextureimagedatagenerator.h>

//  reads the data member QTextureImageDataGeneratorPtr
//      Qt3DRender::Render::TextureImage::m_generator
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *ritual_get_10Qt3DRender6Render12TextureImage11m_generator(
    Qt3DRender::Render::TextureImage *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageDataGenerator>(self->m_generator);
}

//  writes the data member QTextureImageDataGeneratorPtr
//      Qt3DRender::Render::TextureImage::m_generator
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12TextureImage11m_generator(
    Qt3DRender::Render::TextureImage *self,
    const QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *value) {
  self->m_generator = value ? *value : QSharedPointer<Qt3DRender::QTextureImageDataGenerator>();
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGenerator *ritual_get_Qt3DRender_Render_TextureImage__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *ritual_share_Qt3DRender_Render_TextureImage__qsp_Qt3DRender_QTextureImageDataGenerator(
    Qt3DRender::QTextureImageDataGenerator *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageDataGenerator>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureImageDataGenerator> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_TextureImage__qsp_Qt3DRender_QTextureImageDataGenerator(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::TextureImage, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_TextureImage() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::TextureImage>());
}
