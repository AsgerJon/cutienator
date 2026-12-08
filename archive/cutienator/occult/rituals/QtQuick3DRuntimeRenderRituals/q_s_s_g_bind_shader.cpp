//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGBindShader::QSSGBindShader(const QByteArray &inShaderPathKey)
extern "C" Q_DECL_EXPORT
QSSGBindShader *ritual_ZN14QSSGBindShaderC1ERK10QByteArray(
    const QByteArray *inShaderPathKey) {
  return new QSSGBindShader(*inShaderPathKey);
}

//  QSSGBindShader::QSSGBindShader()
extern "C" Q_DECL_EXPORT
QSSGBindShader *ritual_ZN14QSSGBindShaderC1Ev() {
  return new QSSGBindShader();
}

//  QSSGBindShader::QSSGBindShader(const QSSGBindShader &command)
extern "C" Q_DECL_EXPORT
QSSGBindShader *ritual_ZN14QSSGBindShaderC1ERKS_(
    const QSSGBindShader *command) {
  return new QSSGBindShader(*command);
}

//  void QSSGBindShader::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QSSGBindShader8addDebugER6QDebug(
    const QSSGBindShader *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGBindShader::~QSSGBindShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGBindShaderD1Ev(QSSGBindShader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGBindShader::m_shaderPathKey
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QSSGBindShader15m_shaderPathKey(
    QSSGBindShader *self) {
  return &self->m_shaderPathKey;
}

//  writes the data member QByteArray QSSGBindShader::m_shaderPathKey
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGBindShader15m_shaderPathKey(
    QSSGBindShader *self,
    const QByteArray *value) {
  self->m_shaderPathKey = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBindShader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBindShader() {
  return new QMetaType(QMetaType::fromType<QSSGBindShader>());
}
