//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Animation::Channel::~Channel()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc9Animation7ChannelD1Ev(
    QSSGSceneDesc::Animation::Channel *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGSceneDesc::Animation::Channel::Channel()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::Channel *ritual_ZN13QSSGSceneDesc9Animation7ChannelC1Ev() {
  return new QSSGSceneDesc::Animation::Channel();
}

//  QSSGSceneDesc::Animation::Channel::Channel(const
//      QSSGSceneDesc::Animation::Channel &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::Channel *ritual_ZN13QSSGSceneDesc9Animation7ChannelC1ERKS1_(
    const QSSGSceneDesc::Animation::Channel *other) {
  return new QSSGSceneDesc::Animation::Channel(*other);
}

//  reads the data member Node * QSSGSceneDesc::Animation::Channel::target
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Node *ritual_get_13QSSGSceneDesc9Animation7Channel6target(
    QSSGSceneDesc::Animation::Channel *self) {
  return self->target;
}

//  writes the data member Node * QSSGSceneDesc::Animation::Channel::target
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation7Channel6target(
    QSSGSceneDesc::Animation::Channel *self,
    QSSGSceneDesc::Node *value) {
  self->target = value;
}

//  reads the data member Keys QSSGSceneDesc::Animation::Channel::keys
extern "C" Q_DECL_EXPORT
QList<QSSGSceneDesc::Animation::KeyPosition *> *ritual_get_13QSSGSceneDesc9Animation7Channel4keys(
    QSSGSceneDesc::Animation::Channel *self) {
  return &self->keys;
}

//  writes the data member Keys QSSGSceneDesc::Animation::Channel::keys
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation7Channel4keys(
    QSSGSceneDesc::Animation::Channel *self,
    const QList<QSSGSceneDesc::Animation::KeyPosition *> *value) {
  self->keys = *value;
}

//  reads the data member TargetType
//      QSSGSceneDesc::Animation::Channel::targetType
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::Channel::TargetType ritual_get_13QSSGSceneDesc9Animation7Channel10targetType(
    QSSGSceneDesc::Animation::Channel *self) {
  return self->targetType;
}

//  writes the data member TargetType
//      QSSGSceneDesc::Animation::Channel::targetType
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation7Channel10targetType(
    QSSGSceneDesc::Animation::Channel *self,
    QSSGSceneDesc::Animation::Channel::TargetType value) {
  self->targetType = value;
}

//  reads the data member TargetProperty
//      QSSGSceneDesc::Animation::Channel::targetProperty
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation::Channel::TargetProperty ritual_get_13QSSGSceneDesc9Animation7Channel14targetProperty(
    QSSGSceneDesc::Animation::Channel *self) {
  return self->targetProperty;
}

//  writes the data member TargetProperty
//      QSSGSceneDesc::Animation::Channel::targetProperty
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation7Channel14targetProperty(
    QSSGSceneDesc::Animation::Channel *self,
    QSSGSceneDesc::Animation::Channel::TargetProperty value) {
  self->targetProperty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Animation::Channel, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Animation_Channel() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Animation::Channel>());
}
