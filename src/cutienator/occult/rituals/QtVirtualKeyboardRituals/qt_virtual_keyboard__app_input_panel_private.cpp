//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/appinputpanel_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/appinputpanel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtVirtualKeyboard::AppInputPanelPrivate::AppInputPanelPrivate()
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::AppInputPanelPrivate *ritual_ZN17QtVirtualKeyboard20AppInputPanelPrivateC1Ev() {
  return new QtVirtualKeyboard::AppInputPanelPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      QtVirtualKeyboard::AppInputPanelPrivate::visible
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard20AppInputPanelPrivate7visible(
    QtVirtualKeyboard::AppInputPanelPrivate *self) {
  return self->visible;
}

//  writes the data member bool
//      QtVirtualKeyboard::AppInputPanelPrivate::visible
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20AppInputPanelPrivate7visible(
    QtVirtualKeyboard::AppInputPanelPrivate *self,
    bool value) {
  self->visible = value;
}
