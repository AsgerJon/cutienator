//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>

//  ValueType QSSGSceneDesc::Animation::KeyPosition::getValueType() const
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::KeyPosition::ValueType ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition12getValueTypeEv(
    const QSSGSceneDesc::Animation::KeyPosition *self) {
  return self->getValueType();
}

//  KeyType QSSGSceneDesc::Animation::KeyPosition::getKeyType() const
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::KeyPosition::KeyType ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition10getKeyTypeEv(
    const QSSGSceneDesc::Animation::KeyPosition *self) {
  return self->getKeyType();
}

//  QVariant QSSGSceneDesc::Animation::KeyPosition::getValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition8getValueEv(
    const QSSGSceneDesc::Animation::KeyPosition *self) {
  return new QVariant(self->getValue());
}

//  QMetaType::Type
//      QSSGSceneDesc::Animation::KeyPosition::getValueQMetaType() const
extern "C" Q_DECL_EXPORT
QMetaType::Type ritual_ZNK13QSSGSceneDesc9Animation11KeyPosition17getValueQMetaTypeEv(
    const QSSGSceneDesc::Animation::KeyPosition *self) {
  return self->getValueQMetaType();
}

//  QSSGSceneDesc::Animation::KeyPosition::~KeyPosition()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc9Animation11KeyPositionD1Ev(
    QSSGSceneDesc::Animation::KeyPosition *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGSceneDesc::Animation::KeyPosition::KeyPosition()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::KeyPosition *ritual_ZN13QSSGSceneDesc9Animation11KeyPositionC1Ev() {
  return new QSSGSceneDesc::Animation::KeyPosition();
}

//  QSSGSceneDesc::Animation::KeyPosition::KeyPosition(const
//      QSSGSceneDesc::Animation::KeyPosition &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::KeyPosition *ritual_ZN13QSSGSceneDesc9Animation11KeyPositionC1ERKS1_(
    const QSSGSceneDesc::Animation::KeyPosition *other) {
  return new QSSGSceneDesc::Animation::KeyPosition(*other);
}

//  reads the data member QVector4D
//      QSSGSceneDesc::Animation::KeyPosition::value
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_13QSSGSceneDesc9Animation11KeyPosition5value(
    QSSGSceneDesc::Animation::KeyPosition *self) {
  return &self->value;
}

//  writes the data member QVector4D
//      QSSGSceneDesc::Animation::KeyPosition::value
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation11KeyPosition5value(
    QSSGSceneDesc::Animation::KeyPosition *self,
    const QVector4D *value) {
  self->value = *value;
}

//  reads the data member float QSSGSceneDesc::Animation::KeyPosition::time
extern "C" Q_DECL_EXPORT
float ritual_get_13QSSGSceneDesc9Animation11KeyPosition4time(
    QSSGSceneDesc::Animation::KeyPosition *self) {
  return self->time;
}

//  writes the data member float QSSGSceneDesc::Animation::KeyPosition::time
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation11KeyPosition4time(
    QSSGSceneDesc::Animation::KeyPosition *self,
    float value) {
  self->time = value;
}

//  reads the data member quint16 QSSGSceneDesc::Animation::KeyPosition::flag
extern "C" Q_DECL_EXPORT
quint16 ritual_get_13QSSGSceneDesc9Animation11KeyPosition4flag(
    QSSGSceneDesc::Animation::KeyPosition *self) {
  return self->flag;
}

//  writes the data member quint16
//      QSSGSceneDesc::Animation::KeyPosition::flag
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation11KeyPosition4flag(
    QSSGSceneDesc::Animation::KeyPosition *self,
    quint16 value) {
  self->flag = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Animation::KeyPosition, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Animation_KeyPosition() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Animation::KeyPosition>());
}
