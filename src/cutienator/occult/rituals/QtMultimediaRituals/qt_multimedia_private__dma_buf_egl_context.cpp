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

//  QtMultimediaPrivate::DmaBufEglContext::DmaBufEglContext(QRhi *rhi)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DmaBufEglContext *ritual_ZN19QtMultimediaPrivate16DmaBufEglContextC1EP4QRhi(
    QRhi *rhi) {
  return new QtMultimediaPrivate::DmaBufEglContext(rhi);
}

//  bool QtMultimediaPrivate::DmaBufEglContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QtMultimediaPrivate16DmaBufEglContext7isValidEv(
    const QtMultimediaPrivate::DmaBufEglContext *self) {
  return self->isValid();
}

//  void QtMultimediaPrivate::DmaBufEglContext::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate16DmaBufEglContext10invalidateEv(
    QtMultimediaPrivate::DmaBufEglContext *self) {
  self->invalidate();
}

//  QOpenGLContext *QtMultimediaPrivate::DmaBufEglContext::glContext() const
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_ZNK19QtMultimediaPrivate16DmaBufEglContext9glContextEv(
    const QtMultimediaPrivate::DmaBufEglContext *self) {
  return self->glContext();
}

//  EGLDisplay QtMultimediaPrivate::DmaBufEglContext::eglDisplay() const
extern "C" Q_DECL_EXPORT
EGLDisplay ritual_ZNK19QtMultimediaPrivate16DmaBufEglContext10eglDisplayEv(
    const QtMultimediaPrivate::DmaBufEglContext *self) {
  return self->eglDisplay();
}

//  QtMultimediaPrivate::DmaBufEglContext::~DmaBufEglContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate16DmaBufEglContextD1Ev(
    QtMultimediaPrivate::DmaBufEglContext *self) {
  delete self;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(linux_dmabuf)

//  QtMultimediaPrivate::DmaBufEglContext::DmaBufEglContext(const
//      QtMultimediaPrivate::DmaBufEglContext &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DmaBufEglContext *ritual_ZN19QtMultimediaPrivate16DmaBufEglContextC1ERKS0_(
    const QtMultimediaPrivate::DmaBufEglContext *other) {
  return new QtMultimediaPrivate::DmaBufEglContext(*other);
}

//  reads the data member QOpenGLContext *
//      QtMultimediaPrivate::DmaBufEglContext::m_glContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_19QtMultimediaPrivate16DmaBufEglContext11m_glContext(
    QtMultimediaPrivate::DmaBufEglContext *self) {
  return self->m_glContext;
}

//  writes the data member QOpenGLContext *
//      QtMultimediaPrivate::DmaBufEglContext::m_glContext
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate16DmaBufEglContext11m_glContext(
    QtMultimediaPrivate::DmaBufEglContext *self,
    QOpenGLContext *value) {
  self->m_glContext = value;
}

//  reads the data member EGLDisplay
//      QtMultimediaPrivate::DmaBufEglContext::m_eglDisplay
extern "C" Q_DECL_EXPORT
EGLDisplay ritual_get_19QtMultimediaPrivate16DmaBufEglContext12m_eglDisplay(
    QtMultimediaPrivate::DmaBufEglContext *self) {
  return self->m_eglDisplay;
}

//  writes the data member EGLDisplay
//      QtMultimediaPrivate::DmaBufEglContext::m_eglDisplay
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate16DmaBufEglContext12m_eglDisplay(
    QtMultimediaPrivate::DmaBufEglContext *self,
    EGLDisplay value) {
  self->m_eglDisplay = value;
}

//  reads the data member bool QtMultimediaPrivate::DmaBufEglContext::m_valid
extern "C" Q_DECL_EXPORT
bool ritual_get_19QtMultimediaPrivate16DmaBufEglContext7m_valid(
    QtMultimediaPrivate::DmaBufEglContext *self) {
  return self->m_valid;
}

//  writes the data member bool
//      QtMultimediaPrivate::DmaBufEglContext::m_valid
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate16DmaBufEglContext7m_valid(
    QtMultimediaPrivate::DmaBufEglContext *self,
    bool value) {
  self->m_valid = value;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(linux_dmabuf)

//  the QMetaType of QtMultimediaPrivate::DmaBufEglContext, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_DmaBufEglContext() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::DmaBufEglContext>());
}

#endif  // QT_CONFIG(linux_dmabuf)
