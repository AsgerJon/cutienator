//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGles2CommandBuffer::GraphicsPassState::Blend::~Blend()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer17GraphicsPassState5BlendD1Ev(
    QGles2CommandBuffer::GraphicsPassState::Blend *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2CommandBuffer::GraphicsPassState::Blend::Blend()
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState::Blend *ritual_ZN19QGles2CommandBuffer17GraphicsPassState5BlendC1Ev() {
  return new QGles2CommandBuffer::GraphicsPassState::Blend();
}

//  QGles2CommandBuffer::GraphicsPassState::Blend::Blend(const
//      QGles2CommandBuffer::GraphicsPassState::Blend &other)
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState::Blend *ritual_ZN19QGles2CommandBuffer17GraphicsPassState5BlendC1ERKS1_(
    const QGles2CommandBuffer::GraphicsPassState::Blend *other) {
  return new QGles2CommandBuffer::GraphicsPassState::Blend(*other);
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::srcColor
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8srcColor(
    QGles2CommandBuffer::GraphicsPassState::Blend *self) {
  return self->srcColor;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::srcColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8srcColor(
    QGles2CommandBuffer::GraphicsPassState::Blend *self,
    GLenum value) {
  self->srcColor = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::dstColor
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8dstColor(
    QGles2CommandBuffer::GraphicsPassState::Blend *self) {
  return self->dstColor;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::dstColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8dstColor(
    QGles2CommandBuffer::GraphicsPassState::Blend *self,
    GLenum value) {
  self->dstColor = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::srcAlpha
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8srcAlpha(
    QGles2CommandBuffer::GraphicsPassState::Blend *self) {
  return self->srcAlpha;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::srcAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8srcAlpha(
    QGles2CommandBuffer::GraphicsPassState::Blend *self,
    GLenum value) {
  self->srcAlpha = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::dstAlpha
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend8dstAlpha(
    QGles2CommandBuffer::GraphicsPassState::Blend *self) {
  return self->dstAlpha;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::dstAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend8dstAlpha(
    QGles2CommandBuffer::GraphicsPassState::Blend *self,
    GLenum value) {
  self->dstAlpha = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::opColor
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend7opColor(
    QGles2CommandBuffer::GraphicsPassState::Blend *self) {
  return self->opColor;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::opColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend7opColor(
    QGles2CommandBuffer::GraphicsPassState::Blend *self,
    GLenum value) {
  self->opColor = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::opAlpha
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState5Blend7opAlpha(
    QGles2CommandBuffer::GraphicsPassState::Blend *self) {
  return self->opAlpha;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::Blend::opAlpha
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState5Blend7opAlpha(
    QGles2CommandBuffer::GraphicsPassState::Blend *self,
    GLenum value) {
  self->opAlpha = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2CommandBuffer::GraphicsPassState::Blend, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2CommandBuffer_GraphicsPassState_Blend() {
  return new QMetaType(QMetaType::fromType<QGles2CommandBuffer::GraphicsPassState::Blend>());
}

#endif  // QT_CONFIG(opengl)
