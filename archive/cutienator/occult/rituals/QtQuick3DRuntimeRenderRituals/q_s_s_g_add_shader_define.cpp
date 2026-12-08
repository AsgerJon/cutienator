//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGAddShaderDefine::QSSGAddShaderDefine()
extern "C" Q_DECL_EXPORT
QSSGAddShaderDefine *ritual_ZN19QSSGAddShaderDefineC1Ev() {
  return new QSSGAddShaderDefine();
}

//  QSSGAddShaderDefine::QSSGAddShaderDefine(const QByteArray &name, int
//      value)
extern "C" Q_DECL_EXPORT
QSSGAddShaderDefine *ritual_ZN19QSSGAddShaderDefineC1ERK10QByteArrayi(
    const QByteArray *name,
    int value) {
  return new QSSGAddShaderDefine(*name, value);
}

//  void QSSGAddShaderDefine::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QSSGAddShaderDefine8addDebugER6QDebug(
    const QSSGAddShaderDefine *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGAddShaderDefine::~QSSGAddShaderDefine()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGAddShaderDefineD1Ev(QSSGAddShaderDefine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGAddShaderDefine::QSSGAddShaderDefine(const QSSGAddShaderDefine
//      &other)
extern "C" Q_DECL_EXPORT
QSSGAddShaderDefine *ritual_ZN19QSSGAddShaderDefineC1ERKS_(
    const QSSGAddShaderDefine *other) {
  return new QSSGAddShaderDefine(*other);
}

//  reads the data member QByteArray QSSGAddShaderDefine::m_name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QSSGAddShaderDefine6m_name(
    QSSGAddShaderDefine *self) {
  return &self->m_name;
}

//  writes the data member QByteArray QSSGAddShaderDefine::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGAddShaderDefine6m_name(
    QSSGAddShaderDefine *self,
    const QByteArray *value) {
  self->m_name = *value;
}

//  reads the data member int QSSGAddShaderDefine::m_value
extern "C" Q_DECL_EXPORT
int ritual_get_19QSSGAddShaderDefine7m_value(QSSGAddShaderDefine *self) {
  return self->m_value;
}

//  writes the data member int QSSGAddShaderDefine::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGAddShaderDefine7m_value(
    QSSGAddShaderDefine *self,
    int value) {
  self->m_value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGAddShaderDefine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGAddShaderDefine() {
  return new QMetaType(QMetaType::fromType<QSSGAddShaderDefine>());
}
