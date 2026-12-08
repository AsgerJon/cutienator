//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBindTarget::QSSGBindTarget(QSSGRenderTextureFormat inFormat)
extern "C" Q_DECL_EXPORT
QSSGBindTarget *ritual_ZN14QSSGBindTargetC1E23QSSGRenderTextureFormat(
    const QSSGRenderTextureFormat *inFormat) {
  return new QSSGBindTarget(*inFormat);
}

//  QSSGBindTarget::QSSGBindTarget(const QSSGBindTarget &command)
extern "C" Q_DECL_EXPORT
QSSGBindTarget *ritual_ZN14QSSGBindTargetC1ERKS_(
    const QSSGBindTarget *command) {
  return new QSSGBindTarget(*command);
}

//  void QSSGBindTarget::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QSSGBindTarget8addDebugER6QDebug(
    const QSSGBindTarget *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGBindTarget::~QSSGBindTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGBindTargetD1Ev(QSSGBindTarget *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGRenderTextureFormat
//      QSSGBindTarget::m_outputFormat
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_get_14QSSGBindTarget14m_outputFormat(
    QSSGBindTarget *self) {
  return &self->m_outputFormat;
}

//  writes the data member QSSGRenderTextureFormat
//      QSSGBindTarget::m_outputFormat
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGBindTarget14m_outputFormat(
    QSSGBindTarget *self,
    const QSSGRenderTextureFormat *value) {
  self->m_outputFormat = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBindTarget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBindTarget() {
  return new QMetaType(QMetaType::fromType<QSSGBindTarget>());
}
