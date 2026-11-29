//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciltestarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qstenciltestarguments_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QStencilTestArgumentsPrivate::QStencilTestArgumentsPrivate(QS
//      tencilTestArguments::StencilFaceMode face)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArgumentsPrivate *ritual_ZN10Qt3DRender28QStencilTestArgumentsPrivateC1ENS_21QStencilTestArguments15StencilFaceModeE(
    Qt3DRender::QStencilTestArguments::StencilFaceMode face) {
  return new Qt3DRender::QStencilTestArgumentsPrivate(face);
}

//  QStencilTestArguments *Qt3DRender::QStencilTestArgumentsPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArguments *ritual_ZN10Qt3DRender28QStencilTestArgumentsPrivate6q_funcEv(
    Qt3DRender::QStencilTestArgumentsPrivate *self) {
  return self->q_func();
}

//  const QStencilTestArguments
//      *Qt3DRender::QStencilTestArgumentsPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QStencilTestArguments *ritual_ZNK10Qt3DRender28QStencilTestArgumentsPrivate6q_funcEv(
    const Qt3DRender::QStencilTestArgumentsPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStencilTestArguments::StencilFaceMode
//      Qt3DRender::QStencilTestArgumentsPrivate::m_face
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArguments::StencilFaceMode ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate6m_face(
    Qt3DRender::QStencilTestArgumentsPrivate *self) {
  return self->m_face;
}

//  writes the data member QStencilTestArguments::StencilFaceMode
//      Qt3DRender::QStencilTestArgumentsPrivate::m_face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate6m_face(
    Qt3DRender::QStencilTestArgumentsPrivate *self,
    Qt3DRender::QStencilTestArguments::StencilFaceMode value) {
  self->m_face = value;
}

//  reads the data member uint
//      Qt3DRender::QStencilTestArgumentsPrivate::m_comparisonMask
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate16m_comparisonMask(
    Qt3DRender::QStencilTestArgumentsPrivate *self) {
  return self->m_comparisonMask;
}

//  writes the data member uint
//      Qt3DRender::QStencilTestArgumentsPrivate::m_comparisonMask
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate16m_comparisonMask(
    Qt3DRender::QStencilTestArgumentsPrivate *self,
    uint value) {
  self->m_comparisonMask = value;
}

//  reads the data member int
//      Qt3DRender::QStencilTestArgumentsPrivate::m_referenceValue
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate16m_referenceValue(
    Qt3DRender::QStencilTestArgumentsPrivate *self) {
  return self->m_referenceValue;
}

//  writes the data member int
//      Qt3DRender::QStencilTestArgumentsPrivate::m_referenceValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate16m_referenceValue(
    Qt3DRender::QStencilTestArgumentsPrivate *self,
    int value) {
  self->m_referenceValue = value;
}

//  reads the data member QStencilTestArguments::StencilFunction
//      Qt3DRender::QStencilTestArgumentsPrivate::m_stencilFunction
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArguments::StencilFunction ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate17m_stencilFunction(
    Qt3DRender::QStencilTestArgumentsPrivate *self) {
  return self->m_stencilFunction;
}

//  writes the data member QStencilTestArguments::StencilFunction
//      Qt3DRender::QStencilTestArgumentsPrivate::m_stencilFunction
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate17m_stencilFunction(
    Qt3DRender::QStencilTestArgumentsPrivate *self,
    Qt3DRender::QStencilTestArguments::StencilFunction value) {
  self->m_stencilFunction = value;
}
