//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGApplyValue::QSSGApplyValue(const QByteArray &inName)
extern "C" Q_DECL_EXPORT
QSSGApplyValue *ritual_ZN14QSSGApplyValueC1ERK10QByteArray(
    const QByteArray *inName) {
  return new QSSGApplyValue(*inName);
}

//  QSSGApplyValue::QSSGApplyValue(const QSSGApplyValue &command)
extern "C" Q_DECL_EXPORT
QSSGApplyValue *ritual_ZN14QSSGApplyValueC1ERKS_(
    const QSSGApplyValue *command) {
  return new QSSGApplyValue(*command);
}

//  QSSGApplyValue::QSSGApplyValue()
extern "C" Q_DECL_EXPORT
QSSGApplyValue *ritual_ZN14QSSGApplyValueC1Ev() {
  return new QSSGApplyValue();
}

//  void QSSGApplyValue::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QSSGApplyValue8addDebugER6QDebug(
    const QSSGApplyValue *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGApplyValue::~QSSGApplyValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGApplyValueD1Ev(QSSGApplyValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  reads the data member QByteArray QSSGApplyValue::m_propertyName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QSSGApplyValue14m_propertyName(
    QSSGApplyValue *self) {
  return &self->m_propertyName;
}

//  writes the data member QByteArray QSSGApplyValue::m_propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGApplyValue14m_propertyName(
    QSSGApplyValue *self,
    const QByteArray *value) {
  self->m_propertyName = *value;
}

//  reads the data member QVariant QSSGApplyValue::m_value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_14QSSGApplyValue7m_value(QSSGApplyValue *self) {
  return &self->m_value;
}

//  writes the data member QVariant QSSGApplyValue::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGApplyValue7m_value(
    QSSGApplyValue *self,
    const QVariant *value) {
  self->m_value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGApplyValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGApplyValue() {
  return new QMetaType(QMetaType::fromType<QSSGApplyValue>());
}
