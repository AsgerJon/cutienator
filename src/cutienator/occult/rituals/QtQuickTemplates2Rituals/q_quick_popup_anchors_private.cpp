//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickpopupanchors_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpopupanchors_p.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpopupanchors_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickPopupAnchors *QQuickPopupAnchorsPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPopupAnchors *ritual_ZN25QQuickPopupAnchorsPrivate6q_funcEv(
    QQuickPopupAnchorsPrivate *self) {
  return self->q_func();
}

//  const QQuickPopupAnchors *QQuickPopupAnchorsPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPopupAnchors *ritual_ZNK25QQuickPopupAnchorsPrivate6q_funcEv(
    const QQuickPopupAnchorsPrivate *self) {
  return self->q_func();
}

//  QQuickPopupAnchorsPrivate
//      *QQuickPopupAnchorsPrivate::get(QQuickPopupAnchors *popupAnchors)
extern "C" Q_DECL_EXPORT
QQuickPopupAnchorsPrivate *ritual_ZN25QQuickPopupAnchorsPrivate3getEP18QQuickPopupAnchors(
    QQuickPopupAnchors *popupAnchors) {
  return QQuickPopupAnchorsPrivate::get(popupAnchors);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickPopupAnchorsPrivate::QQuickPopupAnchorsPrivate()
extern "C" Q_DECL_EXPORT
QQuickPopupAnchorsPrivate *ritual_ZN25QQuickPopupAnchorsPrivateC1Ev() {
  return new QQuickPopupAnchorsPrivate();
}

//  reads the data member QQuickPopup * QQuickPopupAnchorsPrivate::popup
extern "C" Q_DECL_EXPORT
QQuickPopup *ritual_get_25QQuickPopupAnchorsPrivate5popup(
    QQuickPopupAnchorsPrivate *self) {
  return self->popup;
}

//  writes the data member QQuickPopup * QQuickPopupAnchorsPrivate::popup
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickPopupAnchorsPrivate5popup(
    QQuickPopupAnchorsPrivate *self,
    QQuickPopup *value) {
  self->popup = value;
}

//  reads the data member QQuickItem * QQuickPopupAnchorsPrivate::centerIn
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_25QQuickPopupAnchorsPrivate8centerIn(
    QQuickPopupAnchorsPrivate *self) {
  return self->centerIn;
}

//  writes the data member QQuickItem * QQuickPopupAnchorsPrivate::centerIn
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickPopupAnchorsPrivate8centerIn(
    QQuickPopupAnchorsPrivate *self,
    QQuickItem *value) {
  self->centerIn = value;
}
