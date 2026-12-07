//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperationarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qstenciloperationarguments_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A Qt3DRender::QStencilOperationArgumentsPrivate that Python can take functions over in. Every Qt3DRender::QStencilOperationArgumentsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QStencilOperationArgumentsPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QStencilOperationArgumentsPrivate : public Qt3DRender::QStencilOperationArgumentsPrivate {
public:
  using Qt3DRender::QStencilOperationArgumentsPrivate::QStencilOperationArgumentsPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QStencilOperationArgumentsPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QStencilOperationArgumentsPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QStencilOperationArgumentsPrivate::QStencilOperationArguments
//      Private(QStencilOperationArguments::FaceMode mode)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilOperationArgumentsPrivate *ritual_ZN10Qt3DRender33QStencilOperationArgumentsPrivateC1ENS_26QStencilOperationArguments8FaceModeE(
    Qt3DRender::QStencilOperationArguments::FaceMode mode) {
  return new CuteQt3DRender_QStencilOperationArgumentsPrivate(mode);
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQt3DRender_QStencilOperationArgumentsPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QStencilOperationArgumentsPrivate(
    Qt3DRender::QStencilOperationArgumentsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QStencilOperationArgumentsPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DRender::QStencilOperationArgumentsPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QStencilOperationArgumentsPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QStencilOperationArgumentsPrivate>());
}
