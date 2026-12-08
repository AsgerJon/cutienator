//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Animation::~Animation()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc9AnimationD1Ev(QSSGSceneDesc::Animation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QSSGSceneDesc::Animation::Animation()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation *ritual_ZN13QSSGSceneDesc9AnimationC1Ev() {
  return new QSSGSceneDesc::Animation();
}

//  QSSGSceneDesc::Animation::Animation(const QSSGSceneDesc::Animation
//      &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Animation *ritual_ZN13QSSGSceneDesc9AnimationC1ERKS0_(
    const QSSGSceneDesc::Animation *other) {
  return new QSSGSceneDesc::Animation(*other);
}

//  reads the data member Channels QSSGSceneDesc::Animation::channels
extern "C" Q_DECL_EXPORT
QList<QSSGSceneDesc::Animation::Channel *> *ritual_get_13QSSGSceneDesc9Animation8channels(
    QSSGSceneDesc::Animation *self) {
  return &self->channels;
}

//  writes the data member Channels QSSGSceneDesc::Animation::channels
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation8channels(
    QSSGSceneDesc::Animation *self,
    const QList<QSSGSceneDesc::Animation::Channel *> *value) {
  self->channels = *value;
}

//  reads the data member float QSSGSceneDesc::Animation::length
extern "C" Q_DECL_EXPORT
float ritual_get_13QSSGSceneDesc9Animation6length(
    QSSGSceneDesc::Animation *self) {
  return self->length;
}

//  writes the data member float QSSGSceneDesc::Animation::length
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation6length(
    QSSGSceneDesc::Animation *self,
    float value) {
  self->length = value;
}

//  reads the data member float QSSGSceneDesc::Animation::framesPerSecond
extern "C" Q_DECL_EXPORT
float ritual_get_13QSSGSceneDesc9Animation15framesPerSecond(
    QSSGSceneDesc::Animation *self) {
  return self->framesPerSecond;
}

//  writes the data member float QSSGSceneDesc::Animation::framesPerSecond
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation15framesPerSecond(
    QSSGSceneDesc::Animation *self,
    float value) {
  self->framesPerSecond = value;
}

//  reads the data member QByteArray QSSGSceneDesc::Animation::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QSSGSceneDesc9Animation4name(
    QSSGSceneDesc::Animation *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGSceneDesc::Animation::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc9Animation4name(
    QSSGSceneDesc::Animation *self,
    const QByteArray *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Animation, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Animation() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Animation>());
}
