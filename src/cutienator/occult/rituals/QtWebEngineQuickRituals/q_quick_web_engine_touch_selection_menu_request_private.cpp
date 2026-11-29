//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebenginetouchselectionmenureque
//  st_p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebenginetouchselectionmenurequest_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickWebEngineTouchSelectionMenuRequestPrivate::~QQuickWebEngineTouchSel
//      ectionMenuRequestPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN47QQuickWebEngineTouchSelectionMenuRequestPrivateD1Ev(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QQuickWebEngineTouchSelectionMenuRequestPrivate::QQuickWebEngineTouchSele
//      ctionMenuRequestPrivate(const
//      QQuickWebEngineTouchSelectionMenuRequestPrivate &other)
extern "C" Q_DECL_EXPORT
QQuickWebEngineTouchSelectionMenuRequestPrivate *ritual_ZN47QQuickWebEngineTouchSelectionMenuRequestPrivateC1ERKS_(
    const QQuickWebEngineTouchSelectionMenuRequestPrivate *other) {
  return new QQuickWebEngineTouchSelectionMenuRequestPrivate(*other);
}

//  reads the data member bool
//      QQuickWebEngineTouchSelectionMenuRequestPrivate::accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate8accepted(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self) {
  return self->accepted;
}

//  writes the data member bool
//      QQuickWebEngineTouchSelectionMenuRequestPrivate::accepted
extern "C" Q_DECL_EXPORT
void ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate8accepted(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self,
    bool value) {
  self->accepted = value;
}

//  reads the data member QRect
//      QQuickWebEngineTouchSelectionMenuRequestPrivate::selectionBounds
extern "C" Q_DECL_EXPORT
QRect *ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate15selectionBounds(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self) {
  return &self->selectionBounds;
}

//  writes the data member QRect
//      QQuickWebEngineTouchSelectionMenuRequestPrivate::selectionBounds
extern "C" Q_DECL_EXPORT
void ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate15selectionBounds(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self,
    const QRect *value) {
  self->selectionBounds = *value;
}

//  reads the data member uint QQuickWebEngineTouchSelectionMenuRequestPrivat
//      e::touchSelectionCommandFlags
extern "C" Q_DECL_EXPORT
uint ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate26touchSelectionCommandFlags(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self) {
  return self->touchSelectionCommandFlags;
}

//  writes the data member uint QQuickWebEngineTouchSelectionMenuRequestPriva
//      te::touchSelectionCommandFlags
extern "C" Q_DECL_EXPORT
void ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate26touchSelectionCommandFlags(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self,
    uint value) {
  self->touchSelectionCommandFlags = value;
}

//  reads the data member int
//      QQuickWebEngineTouchSelectionMenuRequestPrivate::buttonCount
extern "C" Q_DECL_EXPORT
int ritual_get_47QQuickWebEngineTouchSelectionMenuRequestPrivate11buttonCount(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self) {
  return self->buttonCount;
}

//  writes the data member int
//      QQuickWebEngineTouchSelectionMenuRequestPrivate::buttonCount
extern "C" Q_DECL_EXPORT
void ritual_set_47QQuickWebEngineTouchSelectionMenuRequestPrivate11buttonCount(
    QQuickWebEngineTouchSelectionMenuRequestPrivate *self,
    int value) {
  self->buttonCount = value;
}
