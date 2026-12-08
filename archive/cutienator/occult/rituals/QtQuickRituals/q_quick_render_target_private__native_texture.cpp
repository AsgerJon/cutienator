//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickrendertarget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrendertarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickRenderTargetPrivate::NativeTexture::~NativeTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickRenderTargetPrivate13NativeTextureD1Ev(
    QQuickRenderTargetPrivate::NativeTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickRenderTargetPrivate::NativeTexture::NativeTexture()
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate::NativeTexture *ritual_ZN25QQuickRenderTargetPrivate13NativeTextureC1Ev() {
  return new QQuickRenderTargetPrivate::NativeTexture();
}

//  QQuickRenderTargetPrivate::NativeTexture::NativeTexture(const
//      QQuickRenderTargetPrivate::NativeTexture &other)
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate::NativeTexture *ritual_ZN25QQuickRenderTargetPrivate13NativeTextureC1ERKS0_(
    const QQuickRenderTargetPrivate::NativeTexture *other) {
  return new QQuickRenderTargetPrivate::NativeTexture(*other);
}

//  reads the data member quint64
//      QQuickRenderTargetPrivate::NativeTexture::object
extern "C" Q_DECL_EXPORT
quint64 ritual_get_25QQuickRenderTargetPrivate13NativeTexture6object(
    QQuickRenderTargetPrivate::NativeTexture *self) {
  return self->object;
}

//  writes the data member quint64
//      QQuickRenderTargetPrivate::NativeTexture::object
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate13NativeTexture6object(
    QQuickRenderTargetPrivate::NativeTexture *self,
    quint64 value) {
  self->object = value;
}

//  reads the data member int
//      QQuickRenderTargetPrivate::NativeTexture::layoutOrState
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuickRenderTargetPrivate13NativeTexture13layoutOrState(
    QQuickRenderTargetPrivate::NativeTexture *self) {
  return self->layoutOrState;
}

//  writes the data member int
//      QQuickRenderTargetPrivate::NativeTexture::layoutOrState
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate13NativeTexture13layoutOrState(
    QQuickRenderTargetPrivate::NativeTexture *self,
    int value) {
  self->layoutOrState = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate13NativeTexture9rhiFormat(
    QQuickRenderTargetPrivate::NativeTexture *self) {
  return self->rhiFormat;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiFormat
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate13NativeTexture9rhiFormat(
    QQuickRenderTargetPrivate::NativeTexture *self,
    uint value) {
  self->rhiFormat = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiFormatFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate13NativeTexture14rhiFormatFlags(
    QQuickRenderTargetPrivate::NativeTexture *self) {
  return self->rhiFormatFlags;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiFormatFlags
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate13NativeTexture14rhiFormatFlags(
    QQuickRenderTargetPrivate::NativeTexture *self,
    uint value) {
  self->rhiFormatFlags = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate13NativeTexture13rhiViewFormat(
    QQuickRenderTargetPrivate::NativeTexture *self) {
  return self->rhiViewFormat;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormat
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate13NativeTexture13rhiViewFormat(
    QQuickRenderTargetPrivate::NativeTexture *self,
    uint value) {
  self->rhiViewFormat = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormatFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate13NativeTexture18rhiViewFormatFlags(
    QQuickRenderTargetPrivate::NativeTexture *self) {
  return self->rhiViewFormatFlags;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormatFlags
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate13NativeTexture18rhiViewFormatFlags(
    QQuickRenderTargetPrivate::NativeTexture *self,
    uint value) {
  self->rhiViewFormatFlags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickRenderTargetPrivate::NativeTexture, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRenderTargetPrivate_NativeTexture() {
  return new QMetaType(QMetaType::fromType<QQuickRenderTargetPrivate::NativeTexture>());
}
