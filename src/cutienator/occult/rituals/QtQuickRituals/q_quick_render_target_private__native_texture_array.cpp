//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickrendertarget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrendertarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickRenderTargetPrivate::NativeTextureArray::~NativeTextureArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickRenderTargetPrivate18NativeTextureArrayD1Ev(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickRenderTargetPrivate::NativeTextureArray::NativeTextureArray()
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate::NativeTextureArray *ritual_ZN25QQuickRenderTargetPrivate18NativeTextureArrayC1Ev() {
  return new QQuickRenderTargetPrivate::NativeTextureArray();
}

//  QQuickRenderTargetPrivate::NativeTextureArray::NativeTextureArray(const
//      QQuickRenderTargetPrivate::NativeTextureArray &other)
extern "C" Q_DECL_EXPORT
QQuickRenderTargetPrivate::NativeTextureArray *ritual_ZN25QQuickRenderTargetPrivate18NativeTextureArrayC1ERKS0_(
    const QQuickRenderTargetPrivate::NativeTextureArray *other) {
  return new QQuickRenderTargetPrivate::NativeTextureArray(*other);
}

//  reads the data member quint64
//      QQuickRenderTargetPrivate::NativeTextureArray::object
extern "C" Q_DECL_EXPORT
quint64 ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray6object(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  return self->object;
}

//  writes the data member quint64
//      QQuickRenderTargetPrivate::NativeTextureArray::object
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray6object(
    QQuickRenderTargetPrivate::NativeTextureArray *self,
    quint64 value) {
  self->object = value;
}

//  reads the data member int
//      QQuickRenderTargetPrivate::NativeTextureArray::layoutOrState
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray13layoutOrState(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  return self->layoutOrState;
}

//  writes the data member int
//      QQuickRenderTargetPrivate::NativeTextureArray::layoutOrState
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray13layoutOrState(
    QQuickRenderTargetPrivate::NativeTextureArray *self,
    int value) {
  self->layoutOrState = value;
}

//  reads the data member int
//      QQuickRenderTargetPrivate::NativeTextureArray::arraySize
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray9arraySize(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  return self->arraySize;
}

//  writes the data member int
//      QQuickRenderTargetPrivate::NativeTextureArray::arraySize
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray9arraySize(
    QQuickRenderTargetPrivate::NativeTextureArray *self,
    int value) {
  self->arraySize = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray9rhiFormat(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  return self->rhiFormat;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormat
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray9rhiFormat(
    QQuickRenderTargetPrivate::NativeTextureArray *self,
    uint value) {
  self->rhiFormat = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormatFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray14rhiFormatFlags(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  return self->rhiFormatFlags;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormatFlags
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray14rhiFormatFlags(
    QQuickRenderTargetPrivate::NativeTextureArray *self,
    uint value) {
  self->rhiFormatFlags = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormat
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray13rhiViewFormat(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  return self->rhiViewFormat;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormat
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray13rhiViewFormat(
    QQuickRenderTargetPrivate::NativeTextureArray *self,
    uint value) {
  self->rhiViewFormat = value;
}

//  reads the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormatFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray18rhiViewFormatFlags(
    QQuickRenderTargetPrivate::NativeTextureArray *self) {
  return self->rhiViewFormatFlags;
}

//  writes the data member uint
//      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormatFlags
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray18rhiViewFormatFlags(
    QQuickRenderTargetPrivate::NativeTextureArray *self,
    uint value) {
  self->rhiViewFormatFlags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickRenderTargetPrivate::NativeTextureArray, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRenderTargetPrivate_NativeTextureArray() {
  return new QMetaType(QMetaType::fromType<QQuickRenderTargetPrivate::NativeTextureArray>());
}
