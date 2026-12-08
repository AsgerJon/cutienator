//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qstenciltestarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qstenciltestarguments_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A Qt3DRender::QStencilTestArgumentsPrivate that Python can take functions over in. Every Qt3DRender::QStencilTestArgumentsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QStencilTestArgumentsPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QStencilTestArgumentsPrivate : public Qt3DRender::QStencilTestArgumentsPrivate {
public:
  using Qt3DRender::QStencilTestArgumentsPrivate::QStencilTestArgumentsPrivate;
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
      CuteQt3DRender_QStencilTestArgumentsPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QStencilTestArgumentsPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QStencilTestArgumentsPrivate::QStencilTestArgumentsPrivate(QS
//      tencilTestArguments::StencilFaceMode face)
extern "C" Q_DECL_EXPORT
Qt3DRender::QStencilTestArgumentsPrivate *ritual_ZN10Qt3DRender28QStencilTestArgumentsPrivateC1ENS_21QStencilTestArguments15StencilFaceModeE(
    Qt3DRender::QStencilTestArguments::StencilFaceMode face) {
  return new CuteQt3DRender_QStencilTestArgumentsPrivate(face);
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQt3DRender_QStencilTestArgumentsPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QStencilTestArgumentsPrivate(
    Qt3DRender::QStencilTestArgumentsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QStencilTestArgumentsPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DRender::QStencilTestArgumentsPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QStencilTestArgumentsPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QStencilTestArgumentsPrivate>());
}
