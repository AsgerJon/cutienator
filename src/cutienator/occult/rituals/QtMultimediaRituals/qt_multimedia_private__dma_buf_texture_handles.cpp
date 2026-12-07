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
#include <array>
#include <memory>

//  QtMultimediaPrivate::DmaBufTextureHandles::DmaBufTextureHandles(QRhi
//      &rhi, QOpenGLContext *glContext, int nPlanes, std::array<GLuint, 4>
//      textures, std::shared_ptr<void> parentKeepAlive)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DmaBufTextureHandles *ritual_ZN19QtMultimediaPrivate20DmaBufTextureHandlesC1ER4QRhiP14QOpenGLContextiSt5arrayIjLm4EESt10shared_ptrIvE(
    QRhi *rhi,
    QOpenGLContext *glContext,
    int nPlanes,
    const std::array<GLuint, 4> *textures,
    const std::shared_ptr<void> *parentKeepAlive) {
  return new QtMultimediaPrivate::DmaBufTextureHandles(
      *rhi,
      glContext,
      nPlanes,
      *textures,
      *parentKeepAlive);
}

//  QtMultimediaPrivate::DmaBufTextureHandles::~DmaBufTextureHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate20DmaBufTextureHandlesD1Ev(
    QtMultimediaPrivate::DmaBufTextureHandles *self) {
  delete self;
}

//  quint64 QtMultimediaPrivate::DmaBufTextureHandles::textureHandle(QRhi
//      &a0, int plane)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN19QtMultimediaPrivate20DmaBufTextureHandles13textureHandleER4QRhii(
    QtMultimediaPrivate::DmaBufTextureHandles *self,
    QRhi *a0,
    int plane) {
  return self->textureHandle(*a0, plane);
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(linux_dmabuf)

//  QtMultimediaPrivate::DmaBufTextureHandles::DmaBufTextureHandles(const
//      QtMultimediaPrivate::DmaBufTextureHandles &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DmaBufTextureHandles *ritual_ZN19QtMultimediaPrivate20DmaBufTextureHandlesC1ERKS0_(
    const QtMultimediaPrivate::DmaBufTextureHandles *other) {
  return new QtMultimediaPrivate::DmaBufTextureHandles(*other);
}

//  reads the data member QRhi &
//      QtMultimediaPrivate::DmaBufTextureHandles::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_19QtMultimediaPrivate20DmaBufTextureHandles5m_rhi(
    QtMultimediaPrivate::DmaBufTextureHandles *self) {
  return &(self->m_rhi);
}

//  reads the data member QOpenGLContext *const
//      QtMultimediaPrivate::DmaBufTextureHandles::m_glContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_19QtMultimediaPrivate20DmaBufTextureHandles11m_glContext(
    QtMultimediaPrivate::DmaBufTextureHandles *self) {
  return self->m_glContext;
}

//  reads the data member const int
//      QtMultimediaPrivate::DmaBufTextureHandles::m_nPlanes
extern "C" Q_DECL_EXPORT
int ritual_get_19QtMultimediaPrivate20DmaBufTextureHandles9m_nPlanes(
    QtMultimediaPrivate::DmaBufTextureHandles *self) {
  return self->m_nPlanes;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(linux_dmabuf)

//  the QMetaType of QtMultimediaPrivate::DmaBufTextureHandles, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_DmaBufTextureHandles() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::DmaBufTextureHandles>());
}

#endif  // QT_CONFIG(linux_dmabuf)
