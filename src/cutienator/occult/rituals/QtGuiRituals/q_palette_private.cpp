//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpalette_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpalette_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPalettePrivate::QPalettePrivate(const QExplicitlySharedDataPointer<Data>
//      &data)
extern "C" Q_DECL_EXPORT
QPalettePrivate *ritual_ZN15QPalettePrivateC1ERK28QExplicitlySharedDataPointerINS_4DataEE(
    const QExplicitlySharedDataPointer<QPalettePrivate::Data> *data) {
  return new QPalettePrivate(*data);
}

//  QPalettePrivate::QPalettePrivate()
extern "C" Q_DECL_EXPORT
QPalettePrivate *ritual_ZN15QPalettePrivateC1Ev() {
  return new QPalettePrivate();
}

//  QPalette::ResolveMask
//      QPalettePrivate::colorRoleOffset(QPalette::ColorGroup colorGroup)
extern "C" Q_DECL_EXPORT
QPalette::ResolveMask ritual_ZN15QPalettePrivate15colorRoleOffsetEN8QPalette10ColorGroupE(
    QPalette::ColorGroup colorGroup) {
  return QPalettePrivate::colorRoleOffset(colorGroup);
}

//  QPalette::ResolveMask QPalettePrivate::bitPosition(QPalette::ColorGroup
//      colorGroup, QPalette::ColorRole colorRole)
extern "C" Q_DECL_EXPORT
QPalette::ResolveMask ritual_ZN15QPalettePrivate11bitPositionEN8QPalette10ColorGroupENS0_9ColorRoleE(
    QPalette::ColorGroup colorGroup,
    QPalette::ColorRole colorRole) {
  return QPalettePrivate::bitPosition(colorGroup, colorRole);
}

//  QPalettePrivate::~QPalettePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPalettePrivateD1Ev(QPalettePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  QPalettePrivate::QPalettePrivate(const QPalettePrivate &other)
extern "C" Q_DECL_EXPORT
QPalettePrivate *ritual_ZN15QPalettePrivateC1ERKS_(
    const QPalettePrivate *other) {
  return new QPalettePrivate(*other);
}

//  reads the data member QAtomicInt QPalettePrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_15QPalettePrivate3ref(QPalettePrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QPalettePrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_15QPalettePrivate3ref(
    QPalettePrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QPalette::ResolveMask QPalettePrivate::resolveMask
extern "C" Q_DECL_EXPORT
QPalette::ResolveMask ritual_get_15QPalettePrivate11resolveMask(
    QPalettePrivate *self) {
  return self->resolveMask;
}

//  writes the data member QPalette::ResolveMask QPalettePrivate::resolveMask
extern "C" Q_DECL_EXPORT
void ritual_set_15QPalettePrivate11resolveMask(
    QPalettePrivate *self,
    QPalette::ResolveMask value) {
  self->resolveMask = value;
}

//  reads the data member int QPalettePrivate::detach_no
extern "C" Q_DECL_EXPORT
int ritual_get_15QPalettePrivate9detach_no(QPalettePrivate *self) {
  return self->detach_no;
}

//  writes the data member int QPalettePrivate::detach_no
extern "C" Q_DECL_EXPORT
void ritual_set_15QPalettePrivate9detach_no(
    QPalettePrivate *self,
    int value) {
  self->detach_no = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPalettePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPalettePrivate() {
  return new QMetaType(QMetaType::fromType<QPalettePrivate>());
}
