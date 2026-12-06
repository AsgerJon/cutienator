//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickmessagedialogimp
//  l_p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickmessagedialogimpl_p.h>
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickmessagedialogimpl_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickMessageDialogImplAttached
//      *QQuickMessageDialogImplAttachedPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickMessageDialogImplAttached *ritual_ZN38QQuickMessageDialogImplAttachedPrivate6q_funcEv(
    QQuickMessageDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  const QQuickMessageDialogImplAttached
//      *QQuickMessageDialogImplAttachedPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickMessageDialogImplAttached *ritual_ZNK38QQuickMessageDialogImplAttachedPrivate6q_funcEv(
    const QQuickMessageDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickMessageDialogImplAttachedPrivate::QQuickMessageDialogImplAttachedPr
//      ivate()
extern "C" Q_DECL_EXPORT
QQuickMessageDialogImplAttachedPrivate *ritual_ZN38QQuickMessageDialogImplAttachedPrivateC1Ev() {
  return new QQuickMessageDialogImplAttachedPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuickTemplates2/QtQuickTemplates2>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickbutton_p.h>

//  reads the data member QPointer<QQuickDialogButtonBox>
//      QQuickMessageDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
QQuickDialogButtonBox *ritual_get_38QQuickMessageDialogImplAttachedPrivate9buttonBox(
    QQuickMessageDialogImplAttachedPrivate *self) {
  return (self->buttonBox).data();
}

//  writes the data member QPointer<QQuickDialogButtonBox>
//      QQuickMessageDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
void ritual_set_38QQuickMessageDialogImplAttachedPrivate9buttonBox(
    QQuickMessageDialogImplAttachedPrivate *self,
    QQuickDialogButtonBox *value) {
  self->buttonBox = QPointer<QQuickDialogButtonBox>(value);
}

//  reads the data member QPointer<QQuickButton>
//      QQuickMessageDialogImplAttachedPrivate::detailedTextButton
extern "C" Q_DECL_EXPORT
QQuickButton *ritual_get_38QQuickMessageDialogImplAttachedPrivate18detailedTextButton(
    QQuickMessageDialogImplAttachedPrivate *self) {
  return (self->detailedTextButton).data();
}

//  writes the data member QPointer<QQuickButton>
//      QQuickMessageDialogImplAttachedPrivate::detailedTextButton
extern "C" Q_DECL_EXPORT
void ritual_set_38QQuickMessageDialogImplAttachedPrivate18detailedTextButton(
    QQuickMessageDialogImplAttachedPrivate *self,
    QQuickButton *value) {
  self->detailedTextButton = QPointer<QQuickButton>(value);
}
