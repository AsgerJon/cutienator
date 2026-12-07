//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qvideotexturehelper_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideotexturehelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVideoTextureHelper::TextureDescription::SizeScale::~SizeScale()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoTextureHelper18TextureDescription9SizeScaleD1Ev(
    QVideoTextureHelper::TextureDescription::SizeScale *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVideoTextureHelper::TextureDescription::SizeScale::SizeScale()
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::TextureDescription::SizeScale *ritual_ZN19QVideoTextureHelper18TextureDescription9SizeScaleC1Ev() {
  return new QVideoTextureHelper::TextureDescription::SizeScale();
}

//  QVideoTextureHelper::TextureDescription::SizeScale::SizeScale(const
//      QVideoTextureHelper::TextureDescription::SizeScale &other)
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::TextureDescription::SizeScale *ritual_ZN19QVideoTextureHelper18TextureDescription9SizeScaleC1ERKS1_(
    const QVideoTextureHelper::TextureDescription::SizeScale *other) {
  return new QVideoTextureHelper::TextureDescription::SizeScale(*other);
}

//  reads the data member int
//      QVideoTextureHelper::TextureDescription::SizeScale::x
extern "C" Q_DECL_EXPORT
int ritual_get_19QVideoTextureHelper18TextureDescription9SizeScale1x(
    QVideoTextureHelper::TextureDescription::SizeScale *self) {
  return self->x;
}

//  writes the data member int
//      QVideoTextureHelper::TextureDescription::SizeScale::x
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper18TextureDescription9SizeScale1x(
    QVideoTextureHelper::TextureDescription::SizeScale *self,
    int value) {
  self->x = value;
}

//  reads the data member int
//      QVideoTextureHelper::TextureDescription::SizeScale::y
extern "C" Q_DECL_EXPORT
int ritual_get_19QVideoTextureHelper18TextureDescription9SizeScale1y(
    QVideoTextureHelper::TextureDescription::SizeScale *self) {
  return self->y;
}

//  writes the data member int
//      QVideoTextureHelper::TextureDescription::SizeScale::y
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper18TextureDescription9SizeScale1y(
    QVideoTextureHelper::TextureDescription::SizeScale *self,
    int value) {
  self->y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoTextureHelper::TextureDescription::SizeScale, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoTextureHelper_TextureDescription_SizeScale() {
  return new QMetaType(QMetaType::fromType<QVideoTextureHelper::TextureDescription::SizeScale>());
}
