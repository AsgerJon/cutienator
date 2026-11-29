//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand()
extern "C" Q_DECL_EXPORT
QSSGPipelineStateOverrideCommand *ritual_ZN32QSSGPipelineStateOverrideCommandC1Ev() {
  return new QSSGPipelineStateOverrideCommand();
}

//  void QSSGPipelineStateOverrideCommand::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK32QSSGPipelineStateOverrideCommand8addDebugER6QDebug(
    const QSSGPipelineStateOverrideCommand *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGPipelineStateOverrideCommand::~QSSGPipelineStateOverrideCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGPipelineStateOverrideCommandD1Ev(
    QSSGPipelineStateOverrideCommand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGPipelineStateOverrideCommand::QSSGPipelineStateOverrideCommand(const
//      QSSGPipelineStateOverrideCommand &other)
extern "C" Q_DECL_EXPORT
QSSGPipelineStateOverrideCommand *ritual_ZN32QSSGPipelineStateOverrideCommandC1ERKS_(
    const QSSGPipelineStateOverrideCommand *other) {
  return new QSSGPipelineStateOverrideCommand(*other);
}
