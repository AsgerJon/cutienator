//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qsurfaceformat.h>

//  QRhiGles2InitParams::QRhiGles2InitParams()
extern "C" Q_DECL_EXPORT
QRhiGles2InitParams *ritual_ZN19QRhiGles2InitParamsC1Ev() {
  return new QRhiGles2InitParams();
}

//  QOffscreenSurface *QRhiGles2InitParams::newFallbackSurface(const
//      QSurfaceFormat &format)
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_ZN19QRhiGles2InitParams18newFallbackSurfaceERK14QSurfaceFormat(
    const QSurfaceFormat *format) {
  return QRhiGles2InitParams::newFallbackSurface(*format);
}

//  QRhiGles2InitParams::~QRhiGles2InitParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiGles2InitParamsD1Ev(QRhiGles2InitParams *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl) || defined(Q_QDOC)

//  QRhiGles2InitParams::QRhiGles2InitParams(const QRhiGles2InitParams
//      &other)
extern "C" Q_DECL_EXPORT
QRhiGles2InitParams *ritual_ZN19QRhiGles2InitParamsC1ERKS_(
    const QRhiGles2InitParams *other) {
  return new QRhiGles2InitParams(*other);
}

//  reads the data member QSurfaceFormat QRhiGles2InitParams::format
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_get_19QRhiGles2InitParams6format(
    QRhiGles2InitParams *self) {
  return &self->format;
}

//  writes the data member QSurfaceFormat QRhiGles2InitParams::format
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiGles2InitParams6format(
    QRhiGles2InitParams *self,
    const QSurfaceFormat *value) {
  self->format = *value;
}

//  reads the data member QSurface * QRhiGles2InitParams::fallbackSurface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_19QRhiGles2InitParams15fallbackSurface(
    QRhiGles2InitParams *self) {
  return self->fallbackSurface;
}

//  writes the data member QSurface * QRhiGles2InitParams::fallbackSurface
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiGles2InitParams15fallbackSurface(
    QRhiGles2InitParams *self,
    QSurface *value) {
  self->fallbackSurface = value;
}

//  reads the data member QWindow * QRhiGles2InitParams::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_19QRhiGles2InitParams6window(QRhiGles2InitParams *self) {
  return self->window;
}

//  writes the data member QWindow * QRhiGles2InitParams::window
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiGles2InitParams6window(
    QRhiGles2InitParams *self,
    QWindow *value) {
  self->window = value;
}

//  reads the data member QOpenGLContext * QRhiGles2InitParams::shareContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_19QRhiGles2InitParams12shareContext(
    QRhiGles2InitParams *self) {
  return self->shareContext;
}

//  writes the data member QOpenGLContext * QRhiGles2InitParams::shareContext
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiGles2InitParams12shareContext(
    QRhiGles2InitParams *self,
    QOpenGLContext *value) {
  self->shareContext = value;
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl) || defined(Q_QDOC)

//  the QMetaType of QRhiGles2InitParams, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGles2InitParams() {
  return new QMetaType(QMetaType::fromType<QRhiGles2InitParams>());
}

#endif  // QT_CONFIG(opengl) || defined(Q_QDOC)
