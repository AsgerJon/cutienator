//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qtexture_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::TextureLoadingHelper::~TextureLoadingHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20TextureLoadingHelperD1Ev(
    Qt3DRender::TextureLoadingHelper *self) {
  delete self;
}

//  a Qt3DRender::QTextureImageDataPtr a ritual of
//      Qt3DRender::TextureLoadingHelper gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_TextureLoadingHelper__Qt3DRender_QTextureImageDataPtr(
    Qt3DRender::QTextureImageDataPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::TextureLoadingHelper::TextureLoadingHelper()
extern "C" Q_DECL_EXPORT
Qt3DRender::TextureLoadingHelper *ritual_ZN10Qt3DRender20TextureLoadingHelperC1Ev() {
  return new Qt3DRender::TextureLoadingHelper();
}

//  Qt3DRender::TextureLoadingHelper::TextureLoadingHelper(const
//      Qt3DRender::TextureLoadingHelper &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::TextureLoadingHelper *ritual_ZN10Qt3DRender20TextureLoadingHelperC1ERKS0_(
    const Qt3DRender::TextureLoadingHelper *other) {
  return new Qt3DRender::TextureLoadingHelper(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qtextureimagedata.h>

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageData *ritual_get_Qt3DRender_TextureLoadingHelper__qsp_Qt3DRender_QTextureImageData(
    QSharedPointer<Qt3DRender::QTextureImageData> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageData> *ritual_share_Qt3DRender_TextureLoadingHelper__qsp_Qt3DRender_QTextureImageData(
    Qt3DRender::QTextureImageData *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageData>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_TextureLoadingHelper__qsp_Qt3DRender_QTextureImageData(
    QSharedPointer<Qt3DRender::QTextureImageData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::TextureLoadingHelper, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_TextureLoadingHelper() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::TextureLoadingHelper>());
}
