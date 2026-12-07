//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickwindow_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickWindowPrivate::Redirect::~Redirect()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowPrivate8RedirectD1Ev(
    QQuickWindowPrivate::Redirect *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickWindowPrivate::Redirect::Redirect()
extern "C" Q_DECL_EXPORT
QQuickWindowPrivate::Redirect *ritual_ZN19QQuickWindowPrivate8RedirectC1Ev() {
  return new QQuickWindowPrivate::Redirect();
}

//  QQuickWindowPrivate::Redirect::Redirect(const
//      QQuickWindowPrivate::Redirect &other)
extern "C" Q_DECL_EXPORT
QQuickWindowPrivate::Redirect *ritual_ZN19QQuickWindowPrivate8RedirectC1ERKS0_(
    const QQuickWindowPrivate::Redirect *other) {
  return new QQuickWindowPrivate::Redirect(*other);
}

//  reads the data member QRhiCommandBuffer *
//      QQuickWindowPrivate::Redirect::commandBuffer
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_get_19QQuickWindowPrivate8Redirect13commandBuffer(
    QQuickWindowPrivate::Redirect *self) {
  return self->commandBuffer;
}

//  writes the data member QRhiCommandBuffer *
//      QQuickWindowPrivate::Redirect::commandBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate8Redirect13commandBuffer(
    QQuickWindowPrivate::Redirect *self,
    QRhiCommandBuffer *value) {
  self->commandBuffer = value;
}

//  reads the data member QQuickWindowRenderTarget
//      QQuickWindowPrivate::Redirect::rt
extern "C" Q_DECL_EXPORT
QQuickWindowRenderTarget *ritual_get_19QQuickWindowPrivate8Redirect2rt(
    QQuickWindowPrivate::Redirect *self) {
  return &self->rt;
}

//  writes the data member QQuickWindowRenderTarget
//      QQuickWindowPrivate::Redirect::rt
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate8Redirect2rt(
    QQuickWindowPrivate::Redirect *self,
    const QQuickWindowRenderTarget *value) {
  self->rt = *value;
}

//  reads the data member bool
//      QQuickWindowPrivate::Redirect::renderTargetDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickWindowPrivate8Redirect17renderTargetDirty(
    QQuickWindowPrivate::Redirect *self) {
  return self->renderTargetDirty;
}

//  writes the data member bool
//      QQuickWindowPrivate::Redirect::renderTargetDirty
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickWindowPrivate8Redirect17renderTargetDirty(
    QQuickWindowPrivate::Redirect *self,
    bool value) {
  self->renderTargetDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickWindowPrivate::Redirect, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWindowPrivate_Redirect() {
  return new QMetaType(QMetaType::fromType<QQuickWindowPrivate::Redirect>());
}
