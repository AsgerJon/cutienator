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

//  void QGles2CommandBuffer::GraphicsPassState::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer17GraphicsPassState5resetEv(
    QGles2CommandBuffer::GraphicsPassState *self) {
  self->reset();
}

//  QGles2CommandBuffer::GraphicsPassState::~GraphicsPassState()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGles2CommandBuffer17GraphicsPassStateD1Ev(
    QGles2CommandBuffer::GraphicsPassState *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QGles2CommandBuffer::GraphicsPassState::GraphicsPassState()
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState *ritual_ZN19QGles2CommandBuffer17GraphicsPassStateC1Ev() {
  return new QGles2CommandBuffer::GraphicsPassState();
}

//  QGles2CommandBuffer::GraphicsPassState::GraphicsPassState(const
//      QGles2CommandBuffer::GraphicsPassState &other)
extern "C" Q_DECL_EXPORT
QGles2CommandBuffer::GraphicsPassState *ritual_ZN19QGles2CommandBuffer17GraphicsPassStateC1ERKS0_(
    const QGles2CommandBuffer::GraphicsPassState *other) {
  return new QGles2CommandBuffer::GraphicsPassState(*other);
}

//  reads the data member bool QGles2CommandBuffer::GraphicsPassState::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState5valid(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->valid;
}

//  writes the data member bool QGles2CommandBuffer::GraphicsPassState::valid
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState5valid(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->valid = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::scissor
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState7scissor(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->scissor;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::scissor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState7scissor(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->scissor = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::cullFace
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState8cullFace(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->cullFace;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::cullFace
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState8cullFace(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->cullFace = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::cullMode
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState8cullMode(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->cullMode;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState8cullMode(
    QGles2CommandBuffer::GraphicsPassState *self,
    GLenum value) {
  self->cullMode = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::frontFace
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState9frontFace(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->frontFace;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::frontFace
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9frontFace(
    QGles2CommandBuffer::GraphicsPassState *self,
    GLenum value) {
  self->frontFace = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::depthTest
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState9depthTest(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->depthTest;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::depthTest
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9depthTest(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->depthTest = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::depthWrite
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState10depthWrite(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->depthWrite;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::depthWrite
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState10depthWrite(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->depthWrite = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::depthClamp
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState10depthClamp(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->depthClamp;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::depthClamp
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState10depthClamp(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->depthClamp = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::depthFunc
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState9depthFunc(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->depthFunc;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::depthFunc
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9depthFunc(
    QGles2CommandBuffer::GraphicsPassState *self,
    GLenum value) {
  self->depthFunc = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::stencilTest
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState11stencilTest(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->stencilTest;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::stencilTest
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState11stencilTest(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->stencilTest = value;
}

//  reads the data member GLuint
//      QGles2CommandBuffer::GraphicsPassState::stencilReadMask
extern "C" Q_DECL_EXPORT
GLuint ritual_get_19QGles2CommandBuffer17GraphicsPassState15stencilReadMask(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->stencilReadMask;
}

//  writes the data member GLuint
//      QGles2CommandBuffer::GraphicsPassState::stencilReadMask
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState15stencilReadMask(
    QGles2CommandBuffer::GraphicsPassState *self,
    GLuint value) {
  self->stencilReadMask = value;
}

//  reads the data member GLuint
//      QGles2CommandBuffer::GraphicsPassState::stencilWriteMask
extern "C" Q_DECL_EXPORT
GLuint ritual_get_19QGles2CommandBuffer17GraphicsPassState16stencilWriteMask(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->stencilWriteMask;
}

//  writes the data member GLuint
//      QGles2CommandBuffer::GraphicsPassState::stencilWriteMask
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState16stencilWriteMask(
    QGles2CommandBuffer::GraphicsPassState *self,
    GLuint value) {
  self->stencilWriteMask = value;
}

//  reads the data member bool
//      QGles2CommandBuffer::GraphicsPassState::polyOffsetFill
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGles2CommandBuffer17GraphicsPassState14polyOffsetFill(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->polyOffsetFill;
}

//  writes the data member bool
//      QGles2CommandBuffer::GraphicsPassState::polyOffsetFill
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState14polyOffsetFill(
    QGles2CommandBuffer::GraphicsPassState *self,
    bool value) {
  self->polyOffsetFill = value;
}

//  reads the data member float
//      QGles2CommandBuffer::GraphicsPassState::polyOffsetFactor
extern "C" Q_DECL_EXPORT
float ritual_get_19QGles2CommandBuffer17GraphicsPassState16polyOffsetFactor(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->polyOffsetFactor;
}

//  writes the data member float
//      QGles2CommandBuffer::GraphicsPassState::polyOffsetFactor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState16polyOffsetFactor(
    QGles2CommandBuffer::GraphicsPassState *self,
    float value) {
  self->polyOffsetFactor = value;
}

//  reads the data member float
//      QGles2CommandBuffer::GraphicsPassState::polyOffsetUnits
extern "C" Q_DECL_EXPORT
float ritual_get_19QGles2CommandBuffer17GraphicsPassState15polyOffsetUnits(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->polyOffsetUnits;
}

//  writes the data member float
//      QGles2CommandBuffer::GraphicsPassState::polyOffsetUnits
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState15polyOffsetUnits(
    QGles2CommandBuffer::GraphicsPassState *self,
    float value) {
  self->polyOffsetUnits = value;
}

//  reads the data member float
//      QGles2CommandBuffer::GraphicsPassState::lineWidth
extern "C" Q_DECL_EXPORT
float ritual_get_19QGles2CommandBuffer17GraphicsPassState9lineWidth(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->lineWidth;
}

//  writes the data member float
//      QGles2CommandBuffer::GraphicsPassState::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState9lineWidth(
    QGles2CommandBuffer::GraphicsPassState *self,
    float value) {
  self->lineWidth = value;
}

//  reads the data member int QGles2CommandBuffer::GraphicsPassState::cpCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QGles2CommandBuffer17GraphicsPassState7cpCount(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->cpCount;
}

//  writes the data member int
//      QGles2CommandBuffer::GraphicsPassState::cpCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState7cpCount(
    QGles2CommandBuffer::GraphicsPassState *self,
    int value) {
  self->cpCount = value;
}

//  reads the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::polygonMode
extern "C" Q_DECL_EXPORT
GLenum ritual_get_19QGles2CommandBuffer17GraphicsPassState11polygonMode(
    QGles2CommandBuffer::GraphicsPassState *self) {
  return self->polygonMode;
}

//  writes the data member GLenum
//      QGles2CommandBuffer::GraphicsPassState::polygonMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QGles2CommandBuffer17GraphicsPassState11polygonMode(
    QGles2CommandBuffer::GraphicsPassState *self,
    GLenum value) {
  self->polygonMode = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2CommandBuffer::GraphicsPassState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2CommandBuffer_GraphicsPassState() {
  return new QMetaType(QMetaType::fromType<QGles2CommandBuffer::GraphicsPassState>());
}

#endif  // QT_CONFIG(opengl)
