//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const InputAssemblerState &QSSGRhiInputAssemblerStatePrivate::get(const
//      QSSGRhiGraphicsPipelineState &ps)
extern "C" Q_DECL_EXPORT
const QSSGRhiInputAssemblerStatePrivate::InputAssemblerState *ritual_ZN33QSSGRhiInputAssemblerStatePrivate3getERK28QSSGRhiGraphicsPipelineState(
    const QSSGRhiGraphicsPipelineState *ps) {
  return &(QSSGRhiInputAssemblerStatePrivate::get(*ps));
}

//  InputAssemblerState
//      &QSSGRhiInputAssemblerStatePrivate::get(QSSGRhiGraphicsPipelineState
//      &ps)
extern "C" Q_DECL_EXPORT
QSSGRhiInputAssemblerStatePrivate::InputAssemblerState *ritual_ZN33QSSGRhiInputAssemblerStatePrivate3getER28QSSGRhiGraphicsPipelineState(
    QSSGRhiGraphicsPipelineState *ps) {
  return &(QSSGRhiInputAssemblerStatePrivate::get(*ps));
}

//  QSSGRhiInputAssemblerStatePrivate::~QSSGRhiInputAssemblerStatePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QSSGRhiInputAssemblerStatePrivateD1Ev(
    QSSGRhiInputAssemblerStatePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiInputAssemblerStatePrivate::QSSGRhiInputAssemblerStatePrivate()
extern "C" Q_DECL_EXPORT
QSSGRhiInputAssemblerStatePrivate *ritual_ZN33QSSGRhiInputAssemblerStatePrivateC1Ev() {
  return new QSSGRhiInputAssemblerStatePrivate();
}

//  QSSGRhiInputAssemblerStatePrivate::QSSGRhiInputAssemblerStatePrivate(cons
//      t QSSGRhiInputAssemblerStatePrivate &other)
extern "C" Q_DECL_EXPORT
QSSGRhiInputAssemblerStatePrivate *ritual_ZN33QSSGRhiInputAssemblerStatePrivateC1ERKS_(
    const QSSGRhiInputAssemblerStatePrivate *other) {
  return new QSSGRhiInputAssemblerStatePrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiInputAssemblerStatePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiInputAssemblerStatePrivate() {
  return new QMetaType(QMetaType::fromType<QSSGRhiInputAssemblerStatePrivate>());
}
