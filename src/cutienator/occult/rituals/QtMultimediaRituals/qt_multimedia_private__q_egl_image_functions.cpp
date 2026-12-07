//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qdmabuftextureimporter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(linux_dmabuf)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qdmabuftextureimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::QEglImageFunctions::QEglImageFunctions()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QEglImageFunctions *ritual_ZN19QtMultimediaPrivate18QEglImageFunctionsC1Ev() {
  return new QtMultimediaPrivate::QEglImageFunctions();
}

//  const QEglImageFunctions
//      &QtMultimediaPrivate::QEglImageFunctions::instance()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QEglImageFunctions *ritual_ZN19QtMultimediaPrivate18QEglImageFunctions8instanceEv() {
  return new QtMultimediaPrivate::QEglImageFunctions(
      QtMultimediaPrivate::QEglImageFunctions::instance());
}

//  bool QtMultimediaPrivate::QEglImageFunctions::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QtMultimediaPrivate18QEglImageFunctions7isValidEv(
    const QtMultimediaPrivate::QEglImageFunctions *self) {
  return self->isValid();
}

//  void QtMultimediaPrivate::QEglImageFunctions::glEGLImageTargetTexture2DOE
//      S(GLenum a0, GLeglImageOES a1) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QtMultimediaPrivate18QEglImageFunctions28glEGLImageTargetTexture2DOESEjPv(
    const QtMultimediaPrivate::QEglImageFunctions *self,
    GLenum a0,
    GLeglImageOES a1) {
  self->glEGLImageTargetTexture2DOES(a0, a1);
}

//  QtMultimediaPrivate::QEglImageFunctions::~QEglImageFunctions()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate18QEglImageFunctionsD1Ev(
    QtMultimediaPrivate::QEglImageFunctions *self) {
  delete self;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(linux_dmabuf)

//  QtMultimediaPrivate::QEglImageFunctions::QEglImageFunctions(const
//      QtMultimediaPrivate::QEglImageFunctions &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QEglImageFunctions *ritual_ZN19QtMultimediaPrivate18QEglImageFunctionsC1ERKS0_(
    const QtMultimediaPrivate::QEglImageFunctions *other) {
  return new QtMultimediaPrivate::QEglImageFunctions(*other);
}

//  reads the data member PFNGLEGLIMAGETARGETTEXTURE2DOESPROC
//      QtMultimediaPrivate::QEglImageFunctions::m_glEGLImageTargetTexture2DO
//      ES
extern "C" Q_DECL_EXPORT
void *ritual_get_19QtMultimediaPrivate18QEglImageFunctions30m_glEGLImageTargetTexture2DOES(
    QtMultimediaPrivate::QEglImageFunctions *self) {
  return reinterpret_cast<void *>(self->m_glEGLImageTargetTexture2DOES);
}

//  writes the data member PFNGLEGLIMAGETARGETTEXTURE2DOESPROC
//      QtMultimediaPrivate::QEglImageFunctions::m_glEGLImageTargetTexture2DO
//      ES
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate18QEglImageFunctions30m_glEGLImageTargetTexture2DOES(
    QtMultimediaPrivate::QEglImageFunctions *self,
    void *value) {
  self->m_glEGLImageTargetTexture2DOES = reinterpret_cast<PFNGLEGLIMAGETARGETTEXTURE2DOESPROC>(value);
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(linux_dmabuf)

//  the QMetaType of QtMultimediaPrivate::QEglImageFunctions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_QEglImageFunctions() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::QEglImageFunctions>());
}

#endif  // QT_CONFIG(linux_dmabuf)
