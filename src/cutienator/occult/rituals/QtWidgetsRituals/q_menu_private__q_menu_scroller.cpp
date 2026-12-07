//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmenu_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(menu)
#if QT_CONFIG(menu)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmenu_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMenuPrivate::QMenuScroller::QMenuScroller()
extern "C" Q_DECL_EXPORT
QMenuPrivate::QMenuScroller *ritual_ZN12QMenuPrivate13QMenuScrollerC1Ev() {
  return new QMenuPrivate::QMenuScroller();
}

//  QMenuPrivate::QMenuScroller::~QMenuScroller()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMenuPrivate13QMenuScrollerD1Ev(
    QMenuPrivate::QMenuScroller *self) {
  delete self;
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(menu)
#if QT_CONFIG(menu)

//  reads the data member int QMenuPrivate::QMenuScroller::scrollOffset
extern "C" Q_DECL_EXPORT
int ritual_get_12QMenuPrivate13QMenuScroller12scrollOffset(
    QMenuPrivate::QMenuScroller *self) {
  return self->scrollOffset;
}

//  writes the data member int QMenuPrivate::QMenuScroller::scrollOffset
extern "C" Q_DECL_EXPORT
void ritual_set_12QMenuPrivate13QMenuScroller12scrollOffset(
    QMenuPrivate::QMenuScroller *self,
    int value) {
  self->scrollOffset = value;
}

//  reads the data member quint8 QMenuPrivate::QMenuScroller::scrollFlags
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QMenuPrivate13QMenuScroller11scrollFlags(
    QMenuPrivate::QMenuScroller *self) {
  return self->scrollFlags;
}

//  writes the data member quint8 QMenuPrivate::QMenuScroller::scrollFlags
extern "C" Q_DECL_EXPORT
void ritual_set_12QMenuPrivate13QMenuScroller11scrollFlags(
    QMenuPrivate::QMenuScroller *self,
    quint8 value) {
  self->scrollFlags = value;
}

//  reads the data member quint8 QMenuPrivate::QMenuScroller::scrollDirection
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QMenuPrivate13QMenuScroller15scrollDirection(
    QMenuPrivate::QMenuScroller *self) {
  return self->scrollDirection;
}

//  writes the data member quint8
//      QMenuPrivate::QMenuScroller::scrollDirection
extern "C" Q_DECL_EXPORT
void ritual_set_12QMenuPrivate13QMenuScroller15scrollDirection(
    QMenuPrivate::QMenuScroller *self,
    quint8 value) {
  self->scrollDirection = value;
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(menu)
#if QT_CONFIG(menu)

//  the QMetaType of QMenuPrivate::QMenuScroller, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMenuPrivate_QMenuScroller() {
  return new QMetaType(QMetaType::fromType<QMenuPrivate::QMenuScroller>());
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)
