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

//  QGles2CommandBuffer::GraphicsPassState::ColorMask::~ColorMask()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer17GraphicsPassState9ColorMaskD1Ev(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2CommandBuffer::GraphicsPassState::ColorMask::ColorMask()
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState::ColorMask *ritual_ZN19QGles2CommandBuffer17GraphicsPassState9ColorMaskC1Ev() {
  return new QGles2CommandBuffer::GraphicsPassState::ColorMask();
}

//  QGles2CommandBuffer::GraphicsPassState::ColorMask::ColorMask(const
//      QGles2CommandBuffer::GraphicsPassState::ColorMask &other)
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState::ColorMask *ritual_ZN19QGles2CommandBuffer17GraphicsPassState9ColorMaskC1ERKS1_(
    const QGles2CommandBuffer::GraphicsPassState::ColorMask *other) {
  return new QGles2CommandBuffer::GraphicsPassState::ColorMask(*other);
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::r
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1r(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self) {
  return self->r;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::r
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1r(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self,
    bool value) {
  self->r = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::g
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1g(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self) {
  return self->g;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::g
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1g(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self,
    bool value) {
  self->g = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::b
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1b(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self) {
  return self->b;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::b
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1b(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self,
    bool value) {
  self->b = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::a
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState9ColorMask1a(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self) {
  return self->a;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::ColorMask::a
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9ColorMask1a(
    QGles2CommandBuffer::GraphicsPassState::ColorMask *self,
    bool value) {
  self->a = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2CommandBuffer::GraphicsPassState::ColorMask, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2CommandBuffer_GraphicsPassState_ColorMask() {
  return new QMetaType(QMetaType::fromType<QGles2CommandBuffer::GraphicsPassState::ColorMask>());
}

#endif  // QT_CONFIG(opengl)
