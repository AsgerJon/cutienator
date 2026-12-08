//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidget_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWidgetPrivate::TextureData::~TextureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWidgetPrivate11TextureDataD1Ev(
    QWidgetPrivate::TextureData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWidgetPrivate::TextureData::TextureData()
extern "C" Q_DECL_EXPORT
QWidgetPrivate::TextureData *ritual_ZN14QWidgetPrivate11TextureDataC1Ev() {
  return new QWidgetPrivate::TextureData();
}

//  QWidgetPrivate::TextureData::TextureData(const
//      QWidgetPrivate::TextureData &other)
extern "C" Q_DECL_EXPORT
QWidgetPrivate::TextureData *ritual_ZN14QWidgetPrivate11TextureDataC1ERKS0_(
    const QWidgetPrivate::TextureData *other) {
  return new QWidgetPrivate::TextureData(*other);
}

//  reads the data member QRhiTexture *
//      QWidgetPrivate::TextureData::textureLeft
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_14QWidgetPrivate11TextureData11textureLeft(
    QWidgetPrivate::TextureData *self) {
  return self->textureLeft;
}

//  writes the data member QRhiTexture *
//      QWidgetPrivate::TextureData::textureLeft
extern "C" Q_DECL_EXPORT
void ritual_set_14QWidgetPrivate11TextureData11textureLeft(
    QWidgetPrivate::TextureData *self,
    QRhiTexture *value) {
  self->textureLeft = value;
}

//  reads the data member QRhiTexture *
//      QWidgetPrivate::TextureData::textureRight
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_14QWidgetPrivate11TextureData12textureRight(
    QWidgetPrivate::TextureData *self) {
  return self->textureRight;
}

//  writes the data member QRhiTexture *
//      QWidgetPrivate::TextureData::textureRight
extern "C" Q_DECL_EXPORT
void ritual_set_14QWidgetPrivate11TextureData12textureRight(
    QWidgetPrivate::TextureData *self,
    QRhiTexture *value) {
  self->textureRight = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWidgetPrivate::TextureData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetPrivate_TextureData() {
  return new QMetaType(QMetaType::fromType<QWidgetPrivate::TextureData>());
}
