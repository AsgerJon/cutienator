//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>

//  reads the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_depthTestEnabled
extern "C" Q_DECL_EXPORT
bool *ritual_get_32QSSGPipelineStateOverrideCommand18m_depthTestEnabled(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local bool held;
  return [](const std::optional<bool> &given) -> bool * {
    if (!given) return nullptr;
    held = static_cast<bool>(*given);
    return &held;
  }(self->m_depthTestEnabled);
}

//  writes the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_depthTestEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand18m_depthTestEnabled(
    QSSGPipelineStateOverrideCommand *self,
    const bool *value) {
  self->m_depthTestEnabled = value ? std::optional<bool>(static_cast<bool>(*value)) : std::optional<bool>();
}

//  reads the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_depthWriteEnabled
extern "C" Q_DECL_EXPORT
bool *ritual_get_32QSSGPipelineStateOverrideCommand19m_depthWriteEnabled(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local bool held;
  return [](const std::optional<bool> &given) -> bool * {
    if (!given) return nullptr;
    held = static_cast<bool>(*given);
    return &held;
  }(self->m_depthWriteEnabled);
}

//  writes the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_depthWriteEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand19m_depthWriteEnabled(
    QSSGPipelineStateOverrideCommand *self,
    const bool *value) {
  self->m_depthWriteEnabled = value ? std::optional<bool>(static_cast<bool>(*value)) : std::optional<bool>();
}

//  reads the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_blendEnabled
extern "C" Q_DECL_EXPORT
bool *ritual_get_32QSSGPipelineStateOverrideCommand14m_blendEnabled(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local bool held;
  return [](const std::optional<bool> &given) -> bool * {
    if (!given) return nullptr;
    held = static_cast<bool>(*given);
    return &held;
  }(self->m_blendEnabled);
}

//  writes the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_blendEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_blendEnabled(
    QSSGPipelineStateOverrideCommand *self,
    const bool *value) {
  self->m_blendEnabled = value ? std::optional<bool>(static_cast<bool>(*value)) : std::optional<bool>();
}

//  reads the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_usesStencilReference
extern "C" Q_DECL_EXPORT
bool *ritual_get_32QSSGPipelineStateOverrideCommand22m_usesStencilReference(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local bool held;
  return [](const std::optional<bool> &given) -> bool * {
    if (!given) return nullptr;
    held = static_cast<bool>(*given);
    return &held;
  }(self->m_usesStencilReference);
}

//  writes the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_usesStencilReference
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand22m_usesStencilReference(
    QSSGPipelineStateOverrideCommand *self,
    const bool *value) {
  self->m_usesStencilReference = value ? std::optional<bool>(static_cast<bool>(*value)) : std::optional<bool>();
}

//  reads the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_usesScissor
extern "C" Q_DECL_EXPORT
bool *ritual_get_32QSSGPipelineStateOverrideCommand13m_usesScissor(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local bool held;
  return [](const std::optional<bool> &given) -> bool * {
    if (!given) return nullptr;
    held = static_cast<bool>(*given);
    return &held;
  }(self->m_usesScissor);
}

//  writes the data member std::optional<bool>
//      QSSGPipelineStateOverrideCommand::m_usesScissor
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand13m_usesScissor(
    QSSGPipelineStateOverrideCommand *self,
    const bool *value) {
  self->m_usesScissor = value ? std::optional<bool>(static_cast<bool>(*value)) : std::optional<bool>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::CompareOp>
//      QSSGPipelineStateOverrideCommand::m_depthFunction
extern "C" Q_DECL_EXPORT
long long *ritual_get_32QSSGPipelineStateOverrideCommand15m_depthFunction(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local long long held;
  return [](const std::optional<QRhiGraphicsPipeline::CompareOp> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_depthFunction);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::CompareOp>
//      QSSGPipelineStateOverrideCommand::m_depthFunction
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand15m_depthFunction(
    QSSGPipelineStateOverrideCommand *self,
    const long long *value) {
  self->m_depthFunction = value ? std::optional<QRhiGraphicsPipeline::CompareOp>(static_cast<QRhiGraphicsPipeline::CompareOp>(*value)) : std::optional<QRhiGraphicsPipeline::CompareOp>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::CullMode>
//      QSSGPipelineStateOverrideCommand::m_cullMode
extern "C" Q_DECL_EXPORT
long long *ritual_get_32QSSGPipelineStateOverrideCommand10m_cullMode(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local long long held;
  return [](const std::optional<QRhiGraphicsPipeline::CullMode> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_cullMode);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::CullMode>
//      QSSGPipelineStateOverrideCommand::m_cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand10m_cullMode(
    QSSGPipelineStateOverrideCommand *self,
    const long long *value) {
  self->m_cullMode = value ? std::optional<QRhiGraphicsPipeline::CullMode>(static_cast<QRhiGraphicsPipeline::CullMode>(*value)) : std::optional<QRhiGraphicsPipeline::CullMode>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::PolygonMode>
//      QSSGPipelineStateOverrideCommand::m_polygonMode
extern "C" Q_DECL_EXPORT
long long *ritual_get_32QSSGPipelineStateOverrideCommand13m_polygonMode(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local long long held;
  return [](const std::optional<QRhiGraphicsPipeline::PolygonMode> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_polygonMode);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::PolygonMode>
//      QSSGPipelineStateOverrideCommand::m_polygonMode
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand13m_polygonMode(
    QSSGPipelineStateOverrideCommand *self,
    const long long *value) {
  self->m_polygonMode = value ? std::optional<QRhiGraphicsPipeline::PolygonMode>(static_cast<QRhiGraphicsPipeline::PolygonMode>(*value)) : std::optional<QRhiGraphicsPipeline::PolygonMode>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::StencilOpState>
//      QSSGPipelineStateOverrideCommand::m_stencilOpFrontState
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::StencilOpState *ritual_get_32QSSGPipelineStateOverrideCommand21m_stencilOpFrontState(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::StencilOpState> given) -> QRhiGraphicsPipeline::StencilOpState * {
    return given ? new QRhiGraphicsPipeline::StencilOpState(std::move(*given)) : nullptr;
  }(self->m_stencilOpFrontState);
}

//  writes the data member
//      std::optional<QRhiGraphicsPipeline::StencilOpState>
//      QSSGPipelineStateOverrideCommand::m_stencilOpFrontState
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand21m_stencilOpFrontState(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::StencilOpState *value) {
  self->m_stencilOpFrontState = value ? std::optional<QRhiGraphicsPipeline::StencilOpState>(*value) : std::optional<QRhiGraphicsPipeline::StencilOpState>();
}

//  reads the data member std::optional<quint32>
//      QSSGPipelineStateOverrideCommand::m_stencilWriteMask
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_32QSSGPipelineStateOverrideCommand18m_stencilWriteMask(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint32> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->m_stencilWriteMask);
}

//  writes the data member std::optional<quint32>
//      QSSGPipelineStateOverrideCommand::m_stencilWriteMask
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand18m_stencilWriteMask(
    QSSGPipelineStateOverrideCommand *self,
    const unsigned long long *value) {
  self->m_stencilWriteMask = value ? std::optional<quint32>(static_cast<quint32>(*value)) : std::optional<quint32>();
}

//  reads the data member std::optional<quint32>
//      QSSGPipelineStateOverrideCommand::m_stencilReference
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_32QSSGPipelineStateOverrideCommand18m_stencilReference(
    QSSGPipelineStateOverrideCommand *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint32> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->m_stencilReference);
}

//  writes the data member std::optional<quint32>
//      QSSGPipelineStateOverrideCommand::m_stencilReference
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand18m_stencilReference(
    QSSGPipelineStateOverrideCommand *self,
    const unsigned long long *value) {
  self->m_stencilReference = value ? std::optional<quint32>(static_cast<quint32>(*value)) : std::optional<quint32>();
}

//  reads the data member std::optional<QRhiViewport>
//      QSSGPipelineStateOverrideCommand::m_viewport
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_get_32QSSGPipelineStateOverrideCommand10m_viewport(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiViewport> given) -> QRhiViewport * {
    return given ? new QRhiViewport(std::move(*given)) : nullptr;
  }(self->m_viewport);
}

//  writes the data member std::optional<QRhiViewport>
//      QSSGPipelineStateOverrideCommand::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand10m_viewport(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiViewport *value) {
  self->m_viewport = value ? std::optional<QRhiViewport>(*value) : std::optional<QRhiViewport>();
}

//  reads the data member std::optional<QRhiScissor>
//      QSSGPipelineStateOverrideCommand::m_scissor
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_get_32QSSGPipelineStateOverrideCommand9m_scissor(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiScissor> given) -> QRhiScissor * {
    return given ? new QRhiScissor(std::move(*given)) : nullptr;
  }(self->m_scissor);
}

//  writes the data member std::optional<QRhiScissor>
//      QSSGPipelineStateOverrideCommand::m_scissor
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand9m_scissor(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiScissor *value) {
  self->m_scissor = value ? std::optional<QRhiScissor>(*value) : std::optional<QRhiScissor>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend0
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend0(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend0);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend0
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend0(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend0 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend1
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend1(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend1);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend1
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend1(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend1 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend2
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend2(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend2);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend2
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend2(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend2 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend3
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend3(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend3);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend3
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend3(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend3 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend4
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend4(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend4);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend4
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend4(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend4 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend5
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend5(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend5);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend5
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend5(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend5 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend6
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend6(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend6);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend6
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend6(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend6 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  reads the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend7
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::TargetBlend *ritual_get_32QSSGPipelineStateOverrideCommand14m_targetBlend7(
    QSSGPipelineStateOverrideCommand *self) {
  return [](std::optional<QRhiGraphicsPipeline::TargetBlend> given) -> QRhiGraphicsPipeline::TargetBlend * {
    return given ? new QRhiGraphicsPipeline::TargetBlend(std::move(*given)) : nullptr;
  }(self->m_targetBlend7);
}

//  writes the data member std::optional<QRhiGraphicsPipeline::TargetBlend>
//      QSSGPipelineStateOverrideCommand::m_targetBlend7
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGPipelineStateOverrideCommand14m_targetBlend7(
    QSSGPipelineStateOverrideCommand *self,
    const QRhiGraphicsPipeline::TargetBlend *value) {
  self->m_targetBlend7 = value ? std::optional<QRhiGraphicsPipeline::TargetBlend>(*value) : std::optional<QRhiGraphicsPipeline::TargetBlend>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGPipelineStateOverrideCommand, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGPipelineStateOverrideCommand() {
  return new QMetaType(QMetaType::fromType<QSSGPipelineStateOverrideCommand>());
}
