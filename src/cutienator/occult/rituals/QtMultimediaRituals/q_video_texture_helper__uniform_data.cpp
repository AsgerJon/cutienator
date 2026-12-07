//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qvideotexturehelper_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideotexturehelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVideoTextureHelper::UniformData::~UniformData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoTextureHelper11UniformDataD1Ev(
    QVideoTextureHelper::UniformData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVideoTextureHelper::UniformData::UniformData()
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::UniformData *ritual_ZN19QVideoTextureHelper11UniformDataC1Ev() {
  return new QVideoTextureHelper::UniformData();
}

//  QVideoTextureHelper::UniformData::UniformData(const
//      QVideoTextureHelper::UniformData &other)
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::UniformData *ritual_ZN19QVideoTextureHelper11UniformDataC1ERKS0_(
    const QVideoTextureHelper::UniformData *other) {
  return new QVideoTextureHelper::UniformData(*other);
}

//  reads the data member float QVideoTextureHelper::UniformData::opacity
extern "C" Q_DECL_EXPORT
float ritual_get_19QVideoTextureHelper11UniformData7opacity(
    QVideoTextureHelper::UniformData *self) {
  return self->opacity;
}

//  writes the data member float QVideoTextureHelper::UniformData::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper11UniformData7opacity(
    QVideoTextureHelper::UniformData *self,
    float value) {
  self->opacity = value;
}

//  reads the data member float QVideoTextureHelper::UniformData::width
extern "C" Q_DECL_EXPORT
float ritual_get_19QVideoTextureHelper11UniformData5width(
    QVideoTextureHelper::UniformData *self) {
  return self->width;
}

//  writes the data member float QVideoTextureHelper::UniformData::width
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper11UniformData5width(
    QVideoTextureHelper::UniformData *self,
    float value) {
  self->width = value;
}

//  reads the data member float
//      QVideoTextureHelper::UniformData::masteringWhite
extern "C" Q_DECL_EXPORT
float ritual_get_19QVideoTextureHelper11UniformData14masteringWhite(
    QVideoTextureHelper::UniformData *self) {
  return self->masteringWhite;
}

//  writes the data member float
//      QVideoTextureHelper::UniformData::masteringWhite
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper11UniformData14masteringWhite(
    QVideoTextureHelper::UniformData *self,
    float value) {
  self->masteringWhite = value;
}

//  reads the data member float QVideoTextureHelper::UniformData::maxLum
extern "C" Q_DECL_EXPORT
float ritual_get_19QVideoTextureHelper11UniformData6maxLum(
    QVideoTextureHelper::UniformData *self) {
  return self->maxLum;
}

//  writes the data member float QVideoTextureHelper::UniformData::maxLum
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper11UniformData6maxLum(
    QVideoTextureHelper::UniformData *self,
    float value) {
  self->maxLum = value;
}

//  reads the data member int
//      QVideoTextureHelper::UniformData::redOrAlphaIndex
extern "C" Q_DECL_EXPORT
int ritual_get_19QVideoTextureHelper11UniformData15redOrAlphaIndex(
    QVideoTextureHelper::UniformData *self) {
  return self->redOrAlphaIndex;
}

//  writes the data member int
//      QVideoTextureHelper::UniformData::redOrAlphaIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper11UniformData15redOrAlphaIndex(
    QVideoTextureHelper::UniformData *self,
    int value) {
  self->redOrAlphaIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoTextureHelper::UniformData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoTextureHelper_UniformData() {
  return new QMetaType(QMetaType::fromType<QVideoTextureHelper::UniformData>());
}
