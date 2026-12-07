//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderablesFilterCommand::QSSGRenderablesFilterCommand()
extern "C" Q_DECL_EXPORT
QSSGRenderablesFilterCommand *ritual_ZN28QSSGRenderablesFilterCommandC1Ev() {
  return new QSSGRenderablesFilterCommand();
}

//  void QSSGRenderablesFilterCommand::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK28QSSGRenderablesFilterCommand8addDebugER6QDebug(
    const QSSGRenderablesFilterCommand *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGRenderablesFilterCommand::~QSSGRenderablesFilterCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGRenderablesFilterCommandD1Ev(
    QSSGRenderablesFilterCommand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderablesFilterCommand::QSSGRenderablesFilterCommand(const
//      QSSGRenderablesFilterCommand &other)
extern "C" Q_DECL_EXPORT
QSSGRenderablesFilterCommand *ritual_ZN28QSSGRenderablesFilterCommandC1ERKS_(
    const QSSGRenderablesFilterCommand *other) {
  return new QSSGRenderablesFilterCommand(*other);
}

//  reads the data member quint32 QSSGRenderablesFilterCommand::layerMask
extern "C" Q_DECL_EXPORT
quint32 ritual_get_28QSSGRenderablesFilterCommand9layerMask(
    QSSGRenderablesFilterCommand *self) {
  return self->layerMask;
}

//  writes the data member quint32 QSSGRenderablesFilterCommand::layerMask
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderablesFilterCommand9layerMask(
    QSSGRenderablesFilterCommand *self,
    quint32 value) {
  self->layerMask = value;
}

//  reads the data member RenderableTypeT
//      QSSGRenderablesFilterCommand::renderableTypes
extern "C" Q_DECL_EXPORT
QSSGRenderablesFilterCommand::RenderableTypeT ritual_get_28QSSGRenderablesFilterCommand15renderableTypes(
    QSSGRenderablesFilterCommand *self) {
  return self->renderableTypes;
}

//  writes the data member RenderableTypeT
//      QSSGRenderablesFilterCommand::renderableTypes
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGRenderablesFilterCommand15renderableTypes(
    QSSGRenderablesFilterCommand *self,
    QSSGRenderablesFilterCommand::RenderableTypeT value) {
  self->renderableTypes = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderablesFilterCommand, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderablesFilterCommand() {
  return new QMetaType(QMetaType::fromType<QSSGRenderablesFilterCommand>());
}
