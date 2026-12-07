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

//  QRhiGles2::Caps::Caps()
extern "C" Q_DECL_EXPORT
QRhiGles2::Caps *ritual_ZN9QRhiGles24CapsC1Ev() {
  return new QRhiGles2::Caps();
}

//  QRhiGles2::Caps::~Caps()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles24CapsD1Ev(QRhiGles2::Caps *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QRhiGles2::Caps::Caps(const QRhiGles2::Caps &other)
extern "C" Q_DECL_EXPORT
QRhiGles2::Caps *ritual_ZN9QRhiGles24CapsC1ERKS0_(
    const QRhiGles2::Caps *other) {
  return new QRhiGles2::Caps(*other);
}

//  reads the data member int QRhiGles2::Caps::ctxMajor
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps8ctxMajor(QRhiGles2::Caps *self) {
  return self->ctxMajor;
}

//  writes the data member int QRhiGles2::Caps::ctxMajor
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps8ctxMajor(QRhiGles2::Caps *self, int value) {
  self->ctxMajor = value;
}

//  reads the data member int QRhiGles2::Caps::ctxMinor
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps8ctxMinor(QRhiGles2::Caps *self) {
  return self->ctxMinor;
}

//  writes the data member int QRhiGles2::Caps::ctxMinor
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps8ctxMinor(QRhiGles2::Caps *self, int value) {
  self->ctxMinor = value;
}

//  reads the data member int QRhiGles2::Caps::maxTextureSize
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps14maxTextureSize(QRhiGles2::Caps *self) {
  return self->maxTextureSize;
}

//  writes the data member int QRhiGles2::Caps::maxTextureSize
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps14maxTextureSize(
    QRhiGles2::Caps *self,
    int value) {
  self->maxTextureSize = value;
}

//  reads the data member int QRhiGles2::Caps::maxDrawBuffers
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps14maxDrawBuffers(QRhiGles2::Caps *self) {
  return self->maxDrawBuffers;
}

//  writes the data member int QRhiGles2::Caps::maxDrawBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps14maxDrawBuffers(
    QRhiGles2::Caps *self,
    int value) {
  self->maxDrawBuffers = value;
}

//  reads the data member int QRhiGles2::Caps::maxSamples
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps10maxSamples(QRhiGles2::Caps *self) {
  return self->maxSamples;
}

//  writes the data member int QRhiGles2::Caps::maxSamples
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps10maxSamples(
    QRhiGles2::Caps *self,
    int value) {
  self->maxSamples = value;
}

//  reads the data member int QRhiGles2::Caps::maxTextureArraySize
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps19maxTextureArraySize(QRhiGles2::Caps *self) {
  return self->maxTextureArraySize;
}

//  writes the data member int QRhiGles2::Caps::maxTextureArraySize
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps19maxTextureArraySize(
    QRhiGles2::Caps *self,
    int value) {
  self->maxTextureArraySize = value;
}

//  reads the data member int QRhiGles2::Caps::maxThreadGroupsPerDimension
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps27maxThreadGroupsPerDimension(
    QRhiGles2::Caps *self) {
  return self->maxThreadGroupsPerDimension;
}

//  writes the data member int QRhiGles2::Caps::maxThreadGroupsPerDimension
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps27maxThreadGroupsPerDimension(
    QRhiGles2::Caps *self,
    int value) {
  self->maxThreadGroupsPerDimension = value;
}

//  reads the data member int QRhiGles2::Caps::maxThreadsPerThreadGroup
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps24maxThreadsPerThreadGroup(
    QRhiGles2::Caps *self) {
  return self->maxThreadsPerThreadGroup;
}

//  writes the data member int QRhiGles2::Caps::maxThreadsPerThreadGroup
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps24maxThreadsPerThreadGroup(
    QRhiGles2::Caps *self,
    int value) {
  self->maxThreadsPerThreadGroup = value;
}

//  reads the data member int QRhiGles2::Caps::maxThreadGroupsX
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps16maxThreadGroupsX(QRhiGles2::Caps *self) {
  return self->maxThreadGroupsX;
}

//  writes the data member int QRhiGles2::Caps::maxThreadGroupsX
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps16maxThreadGroupsX(
    QRhiGles2::Caps *self,
    int value) {
  self->maxThreadGroupsX = value;
}

//  reads the data member int QRhiGles2::Caps::maxThreadGroupsY
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps16maxThreadGroupsY(QRhiGles2::Caps *self) {
  return self->maxThreadGroupsY;
}

//  writes the data member int QRhiGles2::Caps::maxThreadGroupsY
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps16maxThreadGroupsY(
    QRhiGles2::Caps *self,
    int value) {
  self->maxThreadGroupsY = value;
}

//  reads the data member int QRhiGles2::Caps::maxThreadGroupsZ
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps16maxThreadGroupsZ(QRhiGles2::Caps *self) {
  return self->maxThreadGroupsZ;
}

//  writes the data member int QRhiGles2::Caps::maxThreadGroupsZ
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps16maxThreadGroupsZ(
    QRhiGles2::Caps *self,
    int value) {
  self->maxThreadGroupsZ = value;
}

//  reads the data member int QRhiGles2::Caps::maxUniformVectors
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps17maxUniformVectors(QRhiGles2::Caps *self) {
  return self->maxUniformVectors;
}

//  writes the data member int QRhiGles2::Caps::maxUniformVectors
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps17maxUniformVectors(
    QRhiGles2::Caps *self,
    int value) {
  self->maxUniformVectors = value;
}

//  reads the data member int QRhiGles2::Caps::maxVertexInputs
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps15maxVertexInputs(QRhiGles2::Caps *self) {
  return self->maxVertexInputs;
}

//  writes the data member int QRhiGles2::Caps::maxVertexInputs
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps15maxVertexInputs(
    QRhiGles2::Caps *self,
    int value) {
  self->maxVertexInputs = value;
}

//  reads the data member int QRhiGles2::Caps::maxVertexOutputs
extern "C" Q_DECL_EXPORT
int ritual_get_9QRhiGles24Caps16maxVertexOutputs(QRhiGles2::Caps *self) {
  return self->maxVertexOutputs;
}

//  writes the data member int QRhiGles2::Caps::maxVertexOutputs
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps16maxVertexOutputs(
    QRhiGles2::Caps *self,
    int value) {
  self->maxVertexOutputs = value;
}

//  reads the data member uint QRhiGles2::Caps::msaaRenderBuffer
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps16msaaRenderBuffer(QRhiGles2::Caps *self) {
  return self->msaaRenderBuffer;
}

//  writes the data member uint QRhiGles2::Caps::msaaRenderBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps16msaaRenderBuffer(
    QRhiGles2::Caps *self,
    uint value) {
  self->msaaRenderBuffer = value;
}

//  reads the data member uint QRhiGles2::Caps::multisampledTexture
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps19multisampledTexture(QRhiGles2::Caps *self) {
  return self->multisampledTexture;
}

//  writes the data member uint QRhiGles2::Caps::multisampledTexture
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps19multisampledTexture(
    QRhiGles2::Caps *self,
    uint value) {
  self->multisampledTexture = value;
}

//  reads the data member uint QRhiGles2::Caps::npotTextureFull
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps15npotTextureFull(QRhiGles2::Caps *self) {
  return self->npotTextureFull;
}

//  writes the data member uint QRhiGles2::Caps::npotTextureFull
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps15npotTextureFull(
    QRhiGles2::Caps *self,
    uint value) {
  self->npotTextureFull = value;
}

//  reads the data member uint QRhiGles2::Caps::gles
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps4gles(QRhiGles2::Caps *self) {
  return self->gles;
}

//  writes the data member uint QRhiGles2::Caps::gles
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps4gles(QRhiGles2::Caps *self, uint value) {
  self->gles = value;
}

//  reads the data member uint QRhiGles2::Caps::fixedIndexPrimitiveRestart
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps26fixedIndexPrimitiveRestart(
    QRhiGles2::Caps *self) {
  return self->fixedIndexPrimitiveRestart;
}

//  writes the data member uint QRhiGles2::Caps::fixedIndexPrimitiveRestart
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps26fixedIndexPrimitiveRestart(
    QRhiGles2::Caps *self,
    uint value) {
  self->fixedIndexPrimitiveRestart = value;
}

//  reads the data member uint QRhiGles2::Caps::bgraExternalFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps18bgraExternalFormat(QRhiGles2::Caps *self) {
  return self->bgraExternalFormat;
}

//  writes the data member uint QRhiGles2::Caps::bgraExternalFormat
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps18bgraExternalFormat(
    QRhiGles2::Caps *self,
    uint value) {
  self->bgraExternalFormat = value;
}

//  reads the data member uint QRhiGles2::Caps::bgraInternalFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps18bgraInternalFormat(QRhiGles2::Caps *self) {
  return self->bgraInternalFormat;
}

//  writes the data member uint QRhiGles2::Caps::bgraInternalFormat
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps18bgraInternalFormat(
    QRhiGles2::Caps *self,
    uint value) {
  self->bgraInternalFormat = value;
}

//  reads the data member uint QRhiGles2::Caps::r8Format
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps8r8Format(QRhiGles2::Caps *self) {
  return self->r8Format;
}

//  writes the data member uint QRhiGles2::Caps::r8Format
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps8r8Format(QRhiGles2::Caps *self, uint value) {
  self->r8Format = value;
}

//  reads the data member uint QRhiGles2::Caps::r16Format
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps9r16Format(QRhiGles2::Caps *self) {
  return self->r16Format;
}

//  writes the data member uint QRhiGles2::Caps::r16Format
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps9r16Format(
    QRhiGles2::Caps *self,
    uint value) {
  self->r16Format = value;
}

//  reads the data member uint QRhiGles2::Caps::r32uiFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps11r32uiFormat(QRhiGles2::Caps *self) {
  return self->r32uiFormat;
}

//  writes the data member uint QRhiGles2::Caps::r32uiFormat
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps11r32uiFormat(
    QRhiGles2::Caps *self,
    uint value) {
  self->r32uiFormat = value;
}

//  reads the data member uint QRhiGles2::Caps::floatFormats
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps12floatFormats(QRhiGles2::Caps *self) {
  return self->floatFormats;
}

//  writes the data member uint QRhiGles2::Caps::floatFormats
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps12floatFormats(
    QRhiGles2::Caps *self,
    uint value) {
  self->floatFormats = value;
}

//  reads the data member uint QRhiGles2::Caps::rgb10Formats
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps12rgb10Formats(QRhiGles2::Caps *self) {
  return self->rgb10Formats;
}

//  writes the data member uint QRhiGles2::Caps::rgb10Formats
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps12rgb10Formats(
    QRhiGles2::Caps *self,
    uint value) {
  self->rgb10Formats = value;
}

//  reads the data member uint QRhiGles2::Caps::depthTexture
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps12depthTexture(QRhiGles2::Caps *self) {
  return self->depthTexture;
}

//  writes the data member uint QRhiGles2::Caps::depthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps12depthTexture(
    QRhiGles2::Caps *self,
    uint value) {
  self->depthTexture = value;
}

//  reads the data member uint QRhiGles2::Caps::packedDepthStencil
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps18packedDepthStencil(QRhiGles2::Caps *self) {
  return self->packedDepthStencil;
}

//  writes the data member uint QRhiGles2::Caps::packedDepthStencil
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps18packedDepthStencil(
    QRhiGles2::Caps *self,
    uint value) {
  self->packedDepthStencil = value;
}

//  reads the data member uint
//      QRhiGles2::Caps::needsDepthStencilCombinedAttach
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps31needsDepthStencilCombinedAttach(
    QRhiGles2::Caps *self) {
  return self->needsDepthStencilCombinedAttach;
}

//  writes the data member uint
//      QRhiGles2::Caps::needsDepthStencilCombinedAttach
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps31needsDepthStencilCombinedAttach(
    QRhiGles2::Caps *self,
    uint value) {
  self->needsDepthStencilCombinedAttach = value;
}

//  reads the data member uint QRhiGles2::Caps::srgbWriteControl
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps16srgbWriteControl(QRhiGles2::Caps *self) {
  return self->srgbWriteControl;
}

//  writes the data member uint QRhiGles2::Caps::srgbWriteControl
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps16srgbWriteControl(
    QRhiGles2::Caps *self,
    uint value) {
  self->srgbWriteControl = value;
}

//  reads the data member uint QRhiGles2::Caps::coreProfile
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps11coreProfile(QRhiGles2::Caps *self) {
  return self->coreProfile;
}

//  writes the data member uint QRhiGles2::Caps::coreProfile
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps11coreProfile(
    QRhiGles2::Caps *self,
    uint value) {
  self->coreProfile = value;
}

//  reads the data member uint QRhiGles2::Caps::vertexArrayObject
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps17vertexArrayObject(QRhiGles2::Caps *self) {
  return self->vertexArrayObject;
}

//  writes the data member uint QRhiGles2::Caps::vertexArrayObject
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps17vertexArrayObject(
    QRhiGles2::Caps *self,
    uint value) {
  self->vertexArrayObject = value;
}

//  reads the data member uint QRhiGles2::Caps::uniformBuffers
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps14uniformBuffers(QRhiGles2::Caps *self) {
  return self->uniformBuffers;
}

//  writes the data member uint QRhiGles2::Caps::uniformBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps14uniformBuffers(
    QRhiGles2::Caps *self,
    uint value) {
  self->uniformBuffers = value;
}

//  reads the data member uint QRhiGles2::Caps::elementIndexUint
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps16elementIndexUint(QRhiGles2::Caps *self) {
  return self->elementIndexUint;
}

//  writes the data member uint QRhiGles2::Caps::elementIndexUint
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps16elementIndexUint(
    QRhiGles2::Caps *self,
    uint value) {
  self->elementIndexUint = value;
}

//  reads the data member uint QRhiGles2::Caps::depth24
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps7depth24(QRhiGles2::Caps *self) {
  return self->depth24;
}

//  writes the data member uint QRhiGles2::Caps::depth24
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps7depth24(QRhiGles2::Caps *self, uint value) {
  self->depth24 = value;
}

//  reads the data member uint QRhiGles2::Caps::rgba8Format
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps11rgba8Format(QRhiGles2::Caps *self) {
  return self->rgba8Format;
}

//  writes the data member uint QRhiGles2::Caps::rgba8Format
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps11rgba8Format(
    QRhiGles2::Caps *self,
    uint value) {
  self->rgba8Format = value;
}

//  reads the data member uint QRhiGles2::Caps::instancing
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps10instancing(QRhiGles2::Caps *self) {
  return self->instancing;
}

//  writes the data member uint QRhiGles2::Caps::instancing
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps10instancing(
    QRhiGles2::Caps *self,
    uint value) {
  self->instancing = value;
}

//  reads the data member uint QRhiGles2::Caps::baseVertex
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps10baseVertex(QRhiGles2::Caps *self) {
  return self->baseVertex;
}

//  writes the data member uint QRhiGles2::Caps::baseVertex
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps10baseVertex(
    QRhiGles2::Caps *self,
    uint value) {
  self->baseVertex = value;
}

//  reads the data member uint QRhiGles2::Caps::compute
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps7compute(QRhiGles2::Caps *self) {
  return self->compute;
}

//  writes the data member uint QRhiGles2::Caps::compute
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps7compute(QRhiGles2::Caps *self, uint value) {
  self->compute = value;
}

//  reads the data member uint QRhiGles2::Caps::textureCompareMode
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps18textureCompareMode(QRhiGles2::Caps *self) {
  return self->textureCompareMode;
}

//  writes the data member uint QRhiGles2::Caps::textureCompareMode
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps18textureCompareMode(
    QRhiGles2::Caps *self,
    uint value) {
  self->textureCompareMode = value;
}

//  reads the data member uint QRhiGles2::Caps::depthClamp
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps10depthClamp(QRhiGles2::Caps *self) {
  return self->depthClamp;
}

//  writes the data member uint QRhiGles2::Caps::depthClamp
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps10depthClamp(
    QRhiGles2::Caps *self,
    uint value) {
  self->depthClamp = value;
}

//  reads the data member uint QRhiGles2::Caps::properMapBuffer
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps15properMapBuffer(QRhiGles2::Caps *self) {
  return self->properMapBuffer;
}

//  writes the data member uint QRhiGles2::Caps::properMapBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps15properMapBuffer(
    QRhiGles2::Caps *self,
    uint value) {
  self->properMapBuffer = value;
}

//  reads the data member uint
//      QRhiGles2::Caps::nonBaseLevelFramebufferTexture
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps30nonBaseLevelFramebufferTexture(
    QRhiGles2::Caps *self) {
  return self->nonBaseLevelFramebufferTexture;
}

//  writes the data member uint
//      QRhiGles2::Caps::nonBaseLevelFramebufferTexture
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps30nonBaseLevelFramebufferTexture(
    QRhiGles2::Caps *self,
    uint value) {
  self->nonBaseLevelFramebufferTexture = value;
}

//  reads the data member uint QRhiGles2::Caps::texelFetch
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps10texelFetch(QRhiGles2::Caps *self) {
  return self->texelFetch;
}

//  writes the data member uint QRhiGles2::Caps::texelFetch
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps10texelFetch(
    QRhiGles2::Caps *self,
    uint value) {
  self->texelFetch = value;
}

//  reads the data member uint QRhiGles2::Caps::intAttributes
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps13intAttributes(QRhiGles2::Caps *self) {
  return self->intAttributes;
}

//  writes the data member uint QRhiGles2::Caps::intAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps13intAttributes(
    QRhiGles2::Caps *self,
    uint value) {
  self->intAttributes = value;
}

//  reads the data member uint QRhiGles2::Caps::screenSpaceDerivatives
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps22screenSpaceDerivatives(
    QRhiGles2::Caps *self) {
  return self->screenSpaceDerivatives;
}

//  writes the data member uint QRhiGles2::Caps::screenSpaceDerivatives
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps22screenSpaceDerivatives(
    QRhiGles2::Caps *self,
    uint value) {
  self->screenSpaceDerivatives = value;
}

//  reads the data member uint QRhiGles2::Caps::programBinary
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps13programBinary(QRhiGles2::Caps *self) {
  return self->programBinary;
}

//  writes the data member uint QRhiGles2::Caps::programBinary
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps13programBinary(
    QRhiGles2::Caps *self,
    uint value) {
  self->programBinary = value;
}

//  reads the data member uint QRhiGles2::Caps::texture3D
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps9texture3D(QRhiGles2::Caps *self) {
  return self->texture3D;
}

//  writes the data member uint QRhiGles2::Caps::texture3D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps9texture3D(
    QRhiGles2::Caps *self,
    uint value) {
  self->texture3D = value;
}

//  reads the data member uint QRhiGles2::Caps::tessellation
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps12tessellation(QRhiGles2::Caps *self) {
  return self->tessellation;
}

//  writes the data member uint QRhiGles2::Caps::tessellation
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps12tessellation(
    QRhiGles2::Caps *self,
    uint value) {
  self->tessellation = value;
}

//  reads the data member uint QRhiGles2::Caps::geometryShader
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps14geometryShader(QRhiGles2::Caps *self) {
  return self->geometryShader;
}

//  writes the data member uint QRhiGles2::Caps::geometryShader
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps14geometryShader(
    QRhiGles2::Caps *self,
    uint value) {
  self->geometryShader = value;
}

//  reads the data member uint QRhiGles2::Caps::texture1D
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps9texture1D(QRhiGles2::Caps *self) {
  return self->texture1D;
}

//  writes the data member uint QRhiGles2::Caps::texture1D
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps9texture1D(
    QRhiGles2::Caps *self,
    uint value) {
  self->texture1D = value;
}

//  reads the data member uint QRhiGles2::Caps::hasDrawBuffersFunc
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps18hasDrawBuffersFunc(QRhiGles2::Caps *self) {
  return self->hasDrawBuffersFunc;
}

//  writes the data member uint QRhiGles2::Caps::hasDrawBuffersFunc
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps18hasDrawBuffersFunc(
    QRhiGles2::Caps *self,
    uint value) {
  self->hasDrawBuffersFunc = value;
}

//  reads the data member uint QRhiGles2::Caps::halfAttributes
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps14halfAttributes(QRhiGles2::Caps *self) {
  return self->halfAttributes;
}

//  writes the data member uint QRhiGles2::Caps::halfAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps14halfAttributes(
    QRhiGles2::Caps *self,
    uint value) {
  self->halfAttributes = value;
}

//  reads the data member uint QRhiGles2::Caps::multiView
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps9multiView(QRhiGles2::Caps *self) {
  return self->multiView;
}

//  writes the data member uint QRhiGles2::Caps::multiView
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps9multiView(
    QRhiGles2::Caps *self,
    uint value) {
  self->multiView = value;
}

//  reads the data member uint QRhiGles2::Caps::timestamps
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps10timestamps(QRhiGles2::Caps *self) {
  return self->timestamps;
}

//  writes the data member uint QRhiGles2::Caps::timestamps
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps10timestamps(
    QRhiGles2::Caps *self,
    uint value) {
  self->timestamps = value;
}

//  reads the data member uint QRhiGles2::Caps::objectLabel
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps11objectLabel(QRhiGles2::Caps *self) {
  return self->objectLabel;
}

//  writes the data member uint QRhiGles2::Caps::objectLabel
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps11objectLabel(
    QRhiGles2::Caps *self,
    uint value) {
  self->objectLabel = value;
}

//  reads the data member uint
//      QRhiGles2::Caps::glesMultisampleRenderToTexture
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps30glesMultisampleRenderToTexture(
    QRhiGles2::Caps *self) {
  return self->glesMultisampleRenderToTexture;
}

//  writes the data member uint
//      QRhiGles2::Caps::glesMultisampleRenderToTexture
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps30glesMultisampleRenderToTexture(
    QRhiGles2::Caps *self,
    uint value) {
  self->glesMultisampleRenderToTexture = value;
}

//  reads the data member uint
//      QRhiGles2::Caps::glesMultiviewMultisampleRenderToTexture
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps39glesMultiviewMultisampleRenderToTexture(
    QRhiGles2::Caps *self) {
  return self->glesMultiviewMultisampleRenderToTexture;
}

//  writes the data member uint
//      QRhiGles2::Caps::glesMultiviewMultisampleRenderToTexture
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps39glesMultiviewMultisampleRenderToTexture(
    QRhiGles2::Caps *self,
    uint value) {
  self->glesMultiviewMultisampleRenderToTexture = value;
}

//  reads the data member uint QRhiGles2::Caps::unpackRowLength
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps15unpackRowLength(QRhiGles2::Caps *self) {
  return self->unpackRowLength;
}

//  writes the data member uint QRhiGles2::Caps::unpackRowLength
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps15unpackRowLength(
    QRhiGles2::Caps *self,
    uint value) {
  self->unpackRowLength = value;
}

//  reads the data member uint QRhiGles2::Caps::perRenderTargetBlending
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps23perRenderTargetBlending(
    QRhiGles2::Caps *self) {
  return self->perRenderTargetBlending;
}

//  writes the data member uint QRhiGles2::Caps::perRenderTargetBlending
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps23perRenderTargetBlending(
    QRhiGles2::Caps *self,
    uint value) {
  self->perRenderTargetBlending = value;
}

//  reads the data member uint QRhiGles2::Caps::sampleVariables
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps15sampleVariables(QRhiGles2::Caps *self) {
  return self->sampleVariables;
}

//  writes the data member uint QRhiGles2::Caps::sampleVariables
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps15sampleVariables(
    QRhiGles2::Caps *self,
    uint value) {
  self->sampleVariables = value;
}

//  reads the data member uint QRhiGles2::Caps::drawIndirect
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps12drawIndirect(QRhiGles2::Caps *self) {
  return self->drawIndirect;
}

//  writes the data member uint QRhiGles2::Caps::drawIndirect
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps12drawIndirect(
    QRhiGles2::Caps *self,
    uint value) {
  self->drawIndirect = value;
}

//  reads the data member uint QRhiGles2::Caps::drawIndirectMulti
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps17drawIndirectMulti(QRhiGles2::Caps *self) {
  return self->drawIndirectMulti;
}

//  writes the data member uint QRhiGles2::Caps::drawIndirectMulti
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps17drawIndirectMulti(
    QRhiGles2::Caps *self,
    uint value) {
  self->drawIndirectMulti = value;
}

//  reads the data member uint QRhiGles2::Caps::shaderDrawParameters
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps20shaderDrawParameters(
    QRhiGles2::Caps *self) {
  return self->shaderDrawParameters;
}

//  writes the data member uint QRhiGles2::Caps::shaderDrawParameters
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps20shaderDrawParameters(
    QRhiGles2::Caps *self,
    uint value) {
  self->shaderDrawParameters = value;
}

//  reads the data member uint QRhiGles2::Caps::imageLoadStore
extern "C" Q_DECL_EXPORT
uint ritual_get_9QRhiGles24Caps14imageLoadStore(QRhiGles2::Caps *self) {
  return self->imageLoadStore;
}

//  writes the data member uint QRhiGles2::Caps::imageLoadStore
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles24Caps14imageLoadStore(
    QRhiGles2::Caps *self,
    uint value) {
  self->imageLoadStore = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QRhiGles2::Caps, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGles2_Caps() {
  return new QMetaType(QMetaType::fromType<QRhiGles2::Caps>());
}

#endif  // QT_CONFIG(opengl)
