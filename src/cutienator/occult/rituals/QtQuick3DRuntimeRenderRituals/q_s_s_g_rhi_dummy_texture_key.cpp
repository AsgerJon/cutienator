//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiDummyTextureKey::~QSSGRhiDummyTextureKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGRhiDummyTextureKeyD1Ev(QSSGRhiDummyTextureKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtGui/qcolor.h>

//  QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey()
extern "C" Q_DECL_EXPORT
QSSGRhiDummyTextureKey *ritual_ZN22QSSGRhiDummyTextureKeyC1Ev() {
  return new QSSGRhiDummyTextureKey();
}

//  QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey(const
//      QSSGRhiDummyTextureKey &other)
extern "C" Q_DECL_EXPORT
QSSGRhiDummyTextureKey *ritual_ZN22QSSGRhiDummyTextureKeyC1ERKS_(
    const QSSGRhiDummyTextureKey *other) {
  return new QSSGRhiDummyTextureKey(*other);
}

//  reads the data member QRhiTexture::Flags QSSGRhiDummyTextureKey::flags
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGRhiDummyTextureKey5flags(QSSGRhiDummyTextureKey *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QRhiTexture::Flags QSSGRhiDummyTextureKey::flags
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey5flags(
    QSSGRhiDummyTextureKey *self,
    int value) {
  self->flags = QFlags<QRhiTexture::Flag>::fromInt(value);
}

//  reads the data member QSize QSSGRhiDummyTextureKey::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QSSGRhiDummyTextureKey4size(
    QSSGRhiDummyTextureKey *self) {
  return &self->size;
}

//  writes the data member QSize QSSGRhiDummyTextureKey::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey4size(
    QSSGRhiDummyTextureKey *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QColor QSSGRhiDummyTextureKey::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_22QSSGRhiDummyTextureKey5color(
    QSSGRhiDummyTextureKey *self) {
  return &self->color;
}

//  writes the data member QColor QSSGRhiDummyTextureKey::color
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey5color(
    QSSGRhiDummyTextureKey *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member int QSSGRhiDummyTextureKey::arraySize
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGRhiDummyTextureKey9arraySize(
    QSSGRhiDummyTextureKey *self) {
  return self->arraySize;
}

//  writes the data member int QSSGRhiDummyTextureKey::arraySize
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey9arraySize(
    QSSGRhiDummyTextureKey *self,
    int value) {
  self->arraySize = value;
}
