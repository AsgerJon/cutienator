//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendereffect_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendereffect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderEffect::QSSGRenderEffect()
extern "C" Q_DECL_EXPORT
QSSGRenderEffect *ritual_ZN16QSSGRenderEffectC1Ev() {
  return new QSSGRenderEffect();
}

//  QSSGRenderEffect::~QSSGRenderEffect()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffectD1Ev(QSSGRenderEffect *self) {
  delete self;
}

//  void QSSGRenderEffect::finalizeShaders(const QSSGRenderLayer &layer,
//      QSSGRenderContextInterface *renderContext)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect15finalizeShadersERK15QSSGRenderLayerP26QSSGRenderContextInterface(
    QSSGRenderEffect *self,
    const QSSGRenderLayer *layer,
    QSSGRenderContextInterface *renderContext) {
  self->finalizeShaders(*layer, renderContext);
}

//  void QSSGRenderEffect::markDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect9markDirtyEv(QSSGRenderEffect *self) {
  self->markDirty();
}

//  void QSSGRenderEffect::clearDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect10clearDirtyEv(QSSGRenderEffect *self) {
  self->clearDirty();
}

//  bool QSSGRenderEffect::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSSGRenderEffect7isDirtyEv(const QSSGRenderEffect *self) {
  return self->isDirty();
}

//  void QSSGRenderEffect::setFlag(QSSGRenderEffect::Flags flag, bool
//      enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect7setFlagENS_5FlagsEb(
    QSSGRenderEffect *self,
    QSSGRenderEffect::Flags flag,
    bool enabled) {
  self->setFlag(flag, enabled);
}

//  bool QSSGRenderEffect::testFlag(QSSGRenderEffect::Flags flag) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSSGRenderEffect8testFlagENS_5FlagsE(
    const QSSGRenderEffect *self,
    QSSGRenderEffect::Flags flag) {
  return self->testFlag(flag);
}

//  void QSSGRenderEffect::resetCommands()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect13resetCommandsEv(QSSGRenderEffect *self) {
  self->resetCommands();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QVector<TextureProperty>
//      QSSGRenderEffect::textureProperties
extern "C" Q_DECL_EXPORT
QList<QSSGRenderEffect::TextureProperty> *ritual_get_16QSSGRenderEffect17textureProperties(
    QSSGRenderEffect *self) {
  return &self->textureProperties;
}

//  writes the data member QVector<TextureProperty>
//      QSSGRenderEffect::textureProperties
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect17textureProperties(
    QSSGRenderEffect *self,
    const QList<QSSGRenderEffect::TextureProperty> *value) {
  self->textureProperties = *value;
}

//  reads the data member QVector<Property> QSSGRenderEffect::properties
extern "C" Q_DECL_EXPORT
QList<QSSGRenderEffect::Property> *ritual_get_16QSSGRenderEffect10properties(
    QSSGRenderEffect *self) {
  return &self->properties;
}

//  writes the data member QVector<Property> QSSGRenderEffect::properties
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect10properties(
    QSSGRenderEffect *self,
    const QList<QSSGRenderEffect::Property> *value) {
  self->properties = *value;
}

//  reads the data member QSSGRenderEffect * QSSGRenderEffect::m_nextEffect
extern "C" Q_DECL_EXPORT
QSSGRenderEffect *ritual_get_16QSSGRenderEffect12m_nextEffect(
    QSSGRenderEffect *self) {
  return self->m_nextEffect;
}

//  writes the data member QSSGRenderEffect * QSSGRenderEffect::m_nextEffect
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect12m_nextEffect(
    QSSGRenderEffect *self,
    QSSGRenderEffect *value) {
  self->m_nextEffect = value;
}

//  reads the data member QVector<QSSGCommand *> QSSGRenderEffect::commands
extern "C" Q_DECL_EXPORT
QList<QSSGCommand *> *ritual_get_16QSSGRenderEffect8commands(
    QSSGRenderEffect *self) {
  return &self->commands;
}

//  writes the data member QVector<QSSGCommand *> QSSGRenderEffect::commands
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect8commands(
    QSSGRenderEffect *self,
    const QList<QSSGCommand *> *value) {
  self->commands = *value;
}

//  reads the data member const char * QSSGRenderEffect::className
extern "C" Q_DECL_EXPORT
const char *ritual_get_16QSSGRenderEffect9className(QSSGRenderEffect *self) {
  return self->className;
}

//  writes the data member const char * QSSGRenderEffect::className
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect9className(
    QSSGRenderEffect *self,
    const char *value) {
  self->className = value;
}

//  reads the data member FlagT QSSGRenderEffect::flags
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::FlagT ritual_get_16QSSGRenderEffect5flags(
    QSSGRenderEffect *self) {
  return self->flags;
}

//  writes the data member FlagT QSSGRenderEffect::flags
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect5flags(
    QSSGRenderEffect *self,
    QSSGRenderEffect::FlagT value) {
  self->flags = value;
}

//  reads the data member bool QSSGRenderEffect::incompleteBuildTimeObject
extern "C" Q_DECL_EXPORT
bool ritual_get_16QSSGRenderEffect25incompleteBuildTimeObject(
    QSSGRenderEffect *self) {
  return self->incompleteBuildTimeObject;
}

//  writes the data member bool QSSGRenderEffect::incompleteBuildTimeObject
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect25incompleteBuildTimeObject(
    QSSGRenderEffect *self,
    bool value) {
  self->incompleteBuildTimeObject = value;
}

//  reads the data member QSSGRenderTextureFormat::Format
//      QSSGRenderEffect::outputFormat
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat::Format ritual_get_16QSSGRenderEffect12outputFormat(
    QSSGRenderEffect *self) {
  return self->outputFormat;
}

//  writes the data member QSSGRenderTextureFormat::Format
//      QSSGRenderEffect::outputFormat
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect12outputFormat(
    QSSGRenderEffect *self,
    QSSGRenderTextureFormat::Format value) {
  self->outputFormat = value;
}

//  reads the data member QString QSSGRenderEffect::debugObjectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QSSGRenderEffect15debugObjectName(
    QSSGRenderEffect *self) {
  return new QString(self->debugObjectName);
}

//  writes the data member QString QSSGRenderEffect::debugObjectName
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15debugObjectName(
    QSSGRenderEffect *self,
    const QString *value) {
  self->debugObjectName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderEffect, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderEffect() {
  return new QMetaType(QMetaType::fromType<QSSGRenderEffect>());
}
