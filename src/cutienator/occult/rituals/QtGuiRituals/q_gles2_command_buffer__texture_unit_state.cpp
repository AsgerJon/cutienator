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

//  QGles2CommandBuffer::TextureUnitState::~TextureUnitState()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer16TextureUnitStateD1Ev(
    QGles2CommandBuffer::TextureUnitState *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2CommandBuffer::TextureUnitState::TextureUnitState()
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::TextureUnitState *ritual_ZN19QGles2CommandBuffer16TextureUnitStateC1Ev() {
  return new QGles2CommandBuffer::TextureUnitState();
}

//  QGles2CommandBuffer::TextureUnitState::TextureUnitState(const
//      QGles2CommandBuffer::TextureUnitState &other)
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::TextureUnitState *ritual_ZN19QGles2CommandBuffer16TextureUnitStateC1ERKS0_(
    const QGles2CommandBuffer::TextureUnitState *other) {
  return new QGles2CommandBuffer::TextureUnitState(*other);
}

//  reads the data member void * QGles2CommandBuffer::TextureUnitState::ps
extern "C" Q_DECL_EXPORT
void *ritual_get_19QGles2CommandBuffer16TextureUnitState2ps(
    QGles2CommandBuffer::TextureUnitState *self) {
  return self->ps;
}

//  writes the data member void * QGles2CommandBuffer::TextureUnitState::ps
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer16TextureUnitState2ps(
    QGles2CommandBuffer::TextureUnitState *self,
    void *value) {
  self->ps = value;
}

//  reads the data member uint
//      QGles2CommandBuffer::TextureUnitState::psGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_19QGles2CommandBuffer16TextureUnitState12psGeneration(
    QGles2CommandBuffer::TextureUnitState *self) {
  return self->psGeneration;
}

//  writes the data member uint
//      QGles2CommandBuffer::TextureUnitState::psGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer16TextureUnitState12psGeneration(
    QGles2CommandBuffer::TextureUnitState *self,
    uint value) {
  self->psGeneration = value;
}

//  reads the data member uint QGles2CommandBuffer::TextureUnitState::texture
extern "C" Q_DECL_EXPORT
uint ritual_get_19QGles2CommandBuffer16TextureUnitState7texture(
    QGles2CommandBuffer::TextureUnitState *self) {
  return self->texture;
}

//  writes the data member uint
//      QGles2CommandBuffer::TextureUnitState::texture
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer16TextureUnitState7texture(
    QGles2CommandBuffer::TextureUnitState *self,
    uint value) {
  self->texture = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2CommandBuffer::TextureUnitState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2CommandBuffer_TextureUnitState() {
  return new QMetaType(QMetaType::fromType<QGles2CommandBuffer::TextureUnitState>());
}

#endif  // QT_CONFIG(opengl)
