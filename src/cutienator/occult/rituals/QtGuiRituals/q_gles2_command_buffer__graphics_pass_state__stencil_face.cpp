//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGles2CommandBuffer::GraphicsPassState::StencilFace::~StencilFace()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer17GraphicsPassState11StencilFaceD1Ev(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2CommandBuffer::GraphicsPassState::StencilFace::StencilFace()
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState::StencilFace *ritual_ZN19QGles2CommandBuffer17GraphicsPassState11StencilFaceC1Ev() {
  return new QGles2CommandBuffer::GraphicsPassState::StencilFace();
}

//  QGles2CommandBuffer::GraphicsPassState::StencilFace::StencilFace(const
//      QGles2CommandBuffer::GraphicsPassState::StencilFace &other)
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState::StencilFace *ritual_ZN19QGles2CommandBuffer17GraphicsPassState11StencilFaceC1ERKS1_(
    const QGles2CommandBuffer::GraphicsPassState::StencilFace *other) {
  return new QGles2CommandBuffer::GraphicsPassState::StencilFace(*other);
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::func
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFace4func(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self) {
  return self->func;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::func
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFace4func(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self,
    GLenum value) {
  self->func = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::failOp
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFace6failOp(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self) {
  return self->failOp;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::failOp
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFace6failOp(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self,
    GLenum value) {
  self->failOp = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::zfailOp
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFace7zfailOp(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self) {
  return self->zfailOp;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::zfailOp
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFace7zfailOp(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self,
    GLenum value) {
  self->zfailOp = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::zpassOp
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState11StencilFace7zpassOp(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self) {
  return self->zpassOp;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::StencilFace::zpassOp
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState11StencilFace7zpassOp(
    QGles2CommandBuffer::GraphicsPassState::StencilFace *self,
    GLenum value) {
  self->zpassOp = value;
}

#endif  // QT_CONFIG(opengl)
