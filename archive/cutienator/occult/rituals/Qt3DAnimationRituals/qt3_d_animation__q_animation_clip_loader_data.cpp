//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationcliploader_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qanimationcliploader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QAnimationClipLoaderData::~QAnimationClipLoaderData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation24QAnimationClipLoaderDataD1Ev(
    Qt3DAnimation::QAnimationClipLoaderData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  Qt3DAnimation::QAnimationClipLoaderData::QAnimationClipLoaderData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipLoaderData *ritual_ZN13Qt3DAnimation24QAnimationClipLoaderDataC1Ev() {
  return new Qt3DAnimation::QAnimationClipLoaderData();
}

//  Qt3DAnimation::QAnimationClipLoaderData::QAnimationClipLoaderData(const
//      Qt3DAnimation::QAnimationClipLoaderData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipLoaderData *ritual_ZN13Qt3DAnimation24QAnimationClipLoaderDataC1ERKS0_(
    const Qt3DAnimation::QAnimationClipLoaderData *other) {
  return new Qt3DAnimation::QAnimationClipLoaderData(*other);
}

//  reads the data member QUrl
//      Qt3DAnimation::QAnimationClipLoaderData::source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_13Qt3DAnimation24QAnimationClipLoaderData6source(
    Qt3DAnimation::QAnimationClipLoaderData *self) {
  return &self->source;
}

//  writes the data member QUrl
//      Qt3DAnimation::QAnimationClipLoaderData::source
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation24QAnimationClipLoaderData6source(
    Qt3DAnimation::QAnimationClipLoaderData *self,
    const QUrl *value) {
  self->source = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAnimationClipLoaderData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAnimationClipLoaderData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAnimationClipLoaderData>());
}
