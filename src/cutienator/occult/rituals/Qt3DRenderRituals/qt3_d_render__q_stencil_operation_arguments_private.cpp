//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperationarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperationarguments_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QStencilOperationArgumentsPrivate::QStencilOperationArguments
//      Private(QStencilOperationArguments::FaceMode mode)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArgumentsPrivate *ritual_ZN10Qt3DRender33QStencilOperationArgumentsPrivateC1ENS_26QStencilOperationArguments8FaceModeE(
    Qt3DRender::QStencilOperationArguments::FaceMode mode) {
  return new Qt3DRender::QStencilOperationArgumentsPrivate(mode);
}

//  Qt3DRender::QStencilOperationArgumentsPrivate::~QStencilOperationArgument
//      sPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender33QStencilOperationArgumentsPrivateD1Ev(
    Qt3DRender::QStencilOperationArgumentsPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStencilOperationArguments::FaceMode
//      Qt3DRender::QStencilOperationArgumentsPrivate::m_face
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::FaceMode ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate6m_face(
    Qt3DRender::QStencilOperationArgumentsPrivate *self) {
  return self->m_face;
}

//  writes the data member QStencilOperationArguments::FaceMode
//      Qt3DRender::QStencilOperationArgumentsPrivate::m_face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate6m_face(
    Qt3DRender::QStencilOperationArgumentsPrivate *self,
    Qt3DRender::QStencilOperationArguments::FaceMode value) {
  self->m_face = value;
}

//  reads the data member QStencilOperationArguments::Operation Qt3DRender::Q
//      StencilOperationArgumentsPrivate::m_stencilTestFailureOperation
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::Operation ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate29m_stencilTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsPrivate *self) {
  return self->m_stencilTestFailureOperation;
}

//  writes the data member QStencilOperationArguments::Operation Qt3DRender::
//      QStencilOperationArgumentsPrivate::m_stencilTestFailureOperation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate29m_stencilTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsPrivate *self,
    Qt3DRender::QStencilOperationArguments::Operation value) {
  self->m_stencilTestFailureOperation = value;
}

//  reads the data member QStencilOperationArguments::Operation Qt3DRender::Q
//      StencilOperationArgumentsPrivate::m_depthTestFailureOperation
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::Operation ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate27m_depthTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsPrivate *self) {
  return self->m_depthTestFailureOperation;
}

//  writes the data member QStencilOperationArguments::Operation Qt3DRender::
//      QStencilOperationArgumentsPrivate::m_depthTestFailureOperation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate27m_depthTestFailureOperation(
    Qt3DRender::QStencilOperationArgumentsPrivate *self,
    Qt3DRender::QStencilOperationArguments::Operation value) {
  self->m_depthTestFailureOperation = value;
}

//  reads the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsPrivate::m_allTestsPassOperatio
//      n
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArguments::Operation ritual_get_10Qt3DRender33QStencilOperationArgumentsPrivate23m_allTestsPassOperation(
    Qt3DRender::QStencilOperationArgumentsPrivate *self) {
  return self->m_allTestsPassOperation;
}

//  writes the data member QStencilOperationArguments::Operation
//      Qt3DRender::QStencilOperationArgumentsPrivate::m_allTestsPassOperatio
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender33QStencilOperationArgumentsPrivate23m_allTestsPassOperation(
    Qt3DRender::QStencilOperationArgumentsPrivate *self,
    Qt3DRender::QStencilOperationArguments::Operation value) {
  self->m_allTestsPassOperation = value;
}
