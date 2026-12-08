//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolordialogimpl_
//  p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/private/qquickcolordialogimpl_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickcolordialogimpl_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickColorDialogImplAttachedPrivate that Python can take functions over in. Every QQuickColorDialogImplAttachedPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickColorDialogImplAttachedPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickColorDialogImplAttachedPrivate : public QQuickColorDialogImplAttachedPrivate {
public:
  using QQuickColorDialogImplAttachedPrivate::QQuickColorDialogImplAttachedPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickColorDialogImplAttachedPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickColorDialogImplAttachedPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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
  return new CuteQQuickColorDialogImplAttachedPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuickTemplates2/QtQuickTemplates2>
#include <QtQuickTemplates2/private/qquickabstractbutton_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickcolorinputs_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickabstractcolorpicker_p.h>
#include <QtQuickTemplates2/private/qquickslider_p.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickColorDialogImplAttachedPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickColorDialogImplAttachedPrivate(
    QQuickColorDialogImplAttachedPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickColorDialogImplAttachedPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickColorDialogImplAttachedPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickColorDialogImplAttachedPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickColorDialogImplAttachedPrivate>());
}
