//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickcolordialogutils
//  _p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/private/qquickcolordialogutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  HSVA::~HSVA()
extern "C" Q_DECL_EXPORT
void ritual_ZN4HSVAD1Ev(HSVA *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  HSVA::HSVA()
extern "C" Q_DECL_EXPORT
HSVA *ritual_ZN4HSVAC1Ev() {
  return new HSVA();
}

//  HSVA::HSVA(const HSVA &other)
extern "C" Q_DECL_EXPORT
HSVA *ritual_ZN4HSVAC1ERKS_(const HSVA *other) {
  return new HSVA(*other);
}

//  reads the data member qreal HSVA::h
extern "C" Q_DECL_EXPORT
qreal ritual_get_4HSVA1h(HSVA *self) {
  return self->h;
}

//  writes the data member qreal HSVA::h
extern "C" Q_DECL_EXPORT
void ritual_set_4HSVA1h(HSVA *self, qreal value) {
  self->h = value;
}

//  reads the data member qreal HSVA::s
extern "C" Q_DECL_EXPORT
qreal ritual_get_4HSVA1s(HSVA *self) {
  return self->s;
}

//  writes the data member qreal HSVA::s
extern "C" Q_DECL_EXPORT
void ritual_set_4HSVA1s(HSVA *self, qreal value) {
  self->s = value;
}

//  reads the data member qreal HSVA::a
extern "C" Q_DECL_EXPORT
qreal ritual_get_4HSVA1a(HSVA *self) {
  return self->a;
}

//  writes the data member qreal HSVA::a
extern "C" Q_DECL_EXPORT
void ritual_set_4HSVA1a(HSVA *self, qreal value) {
  self->a = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of HSVA, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_HSVA() {
  return new QMetaType(QMetaType::fromType<HSVA>());
}
