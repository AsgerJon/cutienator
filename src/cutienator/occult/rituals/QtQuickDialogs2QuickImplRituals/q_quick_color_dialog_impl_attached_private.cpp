//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolordialogimpl_
//  p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolordialogimpl_p.h>
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolordialogimpl_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickColorDialogImplAttached
//      *QQuickColorDialogImplAttachedPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickColorDialogImplAttached *ritual_ZN36QQuickColorDialogImplAttachedPrivate6q_funcEv(
    QQuickColorDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  const QQuickColorDialogImplAttached
//      *QQuickColorDialogImplAttachedPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickColorDialogImplAttached *ritual_ZNK36QQuickColorDialogImplAttachedPrivate6q_funcEv(
    const QQuickColorDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickColorDialogImplAttachedPrivate::QQuickColorDialogImplAttachedPrivat
//      e()
extern "C" Q_DECL_EXPORT
QQuickColorDialogImplAttachedPrivate *ritual_ZN36QQuickColorDialogImplAttachedPrivateC1Ev() {
  return new QQuickColorDialogImplAttachedPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuickTemplates2/QtQuickTemplates2>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickabstractbutton_p.h>
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolorinputs_p.h>
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickabstractcolorpicker_p.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickslider_p.h>

//  reads the data member QPointer<QQuickDialogButtonBox>
//      QQuickColorDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
QQuickDialogButtonBox *ritual_get_36QQuickColorDialogImplAttachedPrivate9buttonBox(
    QQuickColorDialogImplAttachedPrivate *self) {
  return (self->buttonBox).data();
}

//  writes the data member QPointer<QQuickDialogButtonBox>
//      QQuickColorDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
void ritual_set_36QQuickColorDialogImplAttachedPrivate9buttonBox(
    QQuickColorDialogImplAttachedPrivate *self,
    QQuickDialogButtonBox *value) {
  self->buttonBox = QPointer<QQuickDialogButtonBox>(value);
}

//  reads the data member QPointer<QQuickAbstractButton>
//      QQuickColorDialogImplAttachedPrivate::eyeDropperButton
extern "C" Q_DECL_EXPORT
QQuickAbstractButton *ritual_get_36QQuickColorDialogImplAttachedPrivate16eyeDropperButton(
    QQuickColorDialogImplAttachedPrivate *self) {
  return (self->eyeDropperButton).data();
}

//  writes the data member QPointer<QQuickAbstractButton>
//      QQuickColorDialogImplAttachedPrivate::eyeDropperButton
extern "C" Q_DECL_EXPORT
void ritual_set_36QQuickColorDialogImplAttachedPrivate16eyeDropperButton(
    QQuickColorDialogImplAttachedPrivate *self,
    QQuickAbstractButton *value) {
  self->eyeDropperButton = QPointer<QQuickAbstractButton>(value);
}

//  reads the data member QPointer<QQuickColorInputs>
//      QQuickColorDialogImplAttachedPrivate::colorInputs
extern "C" Q_DECL_EXPORT
QQuickColorInputs *ritual_get_36QQuickColorDialogImplAttachedPrivate11colorInputs(
    QQuickColorDialogImplAttachedPrivate *self) {
  return (self->colorInputs).data();
}

//  writes the data member QPointer<QQuickColorInputs>
//      QQuickColorDialogImplAttachedPrivate::colorInputs
extern "C" Q_DECL_EXPORT
void ritual_set_36QQuickColorDialogImplAttachedPrivate11colorInputs(
    QQuickColorDialogImplAttachedPrivate *self,
    QQuickColorInputs *value) {
  self->colorInputs = QPointer<QQuickColorInputs>(value);
}

//  reads the data member QPointer<QQuickAbstractColorPicker>
//      QQuickColorDialogImplAttachedPrivate::colorPicker
extern "C" Q_DECL_EXPORT
QQuickAbstractColorPicker *ritual_get_36QQuickColorDialogImplAttachedPrivate11colorPicker(
    QQuickColorDialogImplAttachedPrivate *self) {
  return (self->colorPicker).data();
}

//  writes the data member QPointer<QQuickAbstractColorPicker>
//      QQuickColorDialogImplAttachedPrivate::colorPicker
extern "C" Q_DECL_EXPORT
void ritual_set_36QQuickColorDialogImplAttachedPrivate11colorPicker(
    QQuickColorDialogImplAttachedPrivate *self,
    QQuickAbstractColorPicker *value) {
  self->colorPicker = QPointer<QQuickAbstractColorPicker>(value);
}

//  reads the data member QPointer<QQuickSlider>
//      QQuickColorDialogImplAttachedPrivate::alphaSlider
extern "C" Q_DECL_EXPORT
QQuickSlider *ritual_get_36QQuickColorDialogImplAttachedPrivate11alphaSlider(
    QQuickColorDialogImplAttachedPrivate *self) {
  return (self->alphaSlider).data();
}

//  writes the data member QPointer<QQuickSlider>
//      QQuickColorDialogImplAttachedPrivate::alphaSlider
extern "C" Q_DECL_EXPORT
void ritual_set_36QQuickColorDialogImplAttachedPrivate11alphaSlider(
    QQuickColorDialogImplAttachedPrivate *self,
    QQuickSlider *value) {
  self->alphaSlider = QPointer<QQuickSlider>(value);
}
