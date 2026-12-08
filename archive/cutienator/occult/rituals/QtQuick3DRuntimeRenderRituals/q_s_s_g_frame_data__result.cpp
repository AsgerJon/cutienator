//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGFrameData::Result::~Result()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGFrameData6ResultD1Ev(QSSGFrameData::Result *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGFrameData::Result::Result()
extern "C" Q_DECL_EXPORT
QSSGFrameData::Result *ritual_ZN13QSSGFrameData6ResultC1Ev() {
  return new QSSGFrameData::Result();
}

//  QSSGFrameData::Result::Result(const QSSGFrameData::Result &other)
extern "C" Q_DECL_EXPORT
QSSGFrameData::Result *ritual_ZN13QSSGFrameData6ResultC1ERKS0_(
    const QSSGFrameData::Result *other) {
  return new QSSGFrameData::Result(*other);
}

//  reads the data member QRhiTexture * QSSGFrameData::Result::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_13QSSGFrameData6Result7texture(
    QSSGFrameData::Result *self) {
  return self->texture;
}

//  writes the data member QRhiTexture * QSSGFrameData::Result::texture
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGFrameData6Result7texture(
    QSSGFrameData::Result *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QRhiRenderBuffer * QSSGFrameData::Result::buffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_13QSSGFrameData6Result6buffer(
    QSSGFrameData::Result *self) {
  return self->buffer;
}

//  writes the data member QRhiRenderBuffer * QSSGFrameData::Result::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGFrameData6Result6buffer(
    QSSGFrameData::Result *self,
    QRhiRenderBuffer *value) {
  self->buffer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGFrameData::Result, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGFrameData_Result() {
  return new QMetaType(QMetaType::fromType<QSSGFrameData::Result>());
}
