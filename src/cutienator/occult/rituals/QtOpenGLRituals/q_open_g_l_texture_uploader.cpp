//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopengltextureuploader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopengltextureuploader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qsize.h>

//  qsizetype QOpenGLTextureUploader::textureImage(GLenum target, const
//      QImage &image, BindOptions options, QSize maxSize)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN22QOpenGLTextureUploader12textureImageEjRK6QImage6QFlagsINS_10BindOptionEE5QSize(
    GLenum target,
    const QImage *image,
    int options,
    const QSize *maxSize) {
  return QOpenGLTextureUploader::textureImage(
      target,
      *image,
      QFlags<QOpenGLTextureUploader::BindOption>::fromInt(options),
      *maxSize);
}

//  QOpenGLTextureUploader::~QOpenGLTextureUploader()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QOpenGLTextureUploaderD1Ev(QOpenGLTextureUploader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOpenGLTextureUploader::QOpenGLTextureUploader()
extern "C" Q_DECL_EXPORT
QOpenGLTextureUploader *ritual_ZN22QOpenGLTextureUploaderC1Ev() {
  return new QOpenGLTextureUploader();
}

//  QOpenGLTextureUploader::QOpenGLTextureUploader(const
//      QOpenGLTextureUploader &other)
extern "C" Q_DECL_EXPORT
QOpenGLTextureUploader *ritual_ZN22QOpenGLTextureUploaderC1ERKS_(
    const QOpenGLTextureUploader *other) {
  return new QOpenGLTextureUploader(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLTextureUploader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLTextureUploader() {
  return new QMetaType(QMetaType::fromType<QOpenGLTextureUploader>());
}
