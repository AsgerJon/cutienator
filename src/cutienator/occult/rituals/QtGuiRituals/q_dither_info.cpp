//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpixellayout_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qpixellayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDitherInfo::~QDitherInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QDitherInfoD1Ev(QDitherInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDitherInfo::QDitherInfo()
extern "C" Q_DECL_EXPORT
QDitherInfo *ritual_ZN11QDitherInfoC1Ev() {
  return new QDitherInfo();
}

//  QDitherInfo::QDitherInfo(const QDitherInfo &other)
extern "C" Q_DECL_EXPORT
QDitherInfo *ritual_ZN11QDitherInfoC1ERKS_(const QDitherInfo *other) {
  return new QDitherInfo(*other);
}

//  reads the data member int QDitherInfo::x
extern "C" Q_DECL_EXPORT
int ritual_get_11QDitherInfo1x(QDitherInfo *self) {
  return self->x;
}

//  writes the data member int QDitherInfo::x
extern "C" Q_DECL_EXPORT
void ritual_set_11QDitherInfo1x(QDitherInfo *self, int value) {
  self->x = value;
}

//  reads the data member int QDitherInfo::y
extern "C" Q_DECL_EXPORT
int ritual_get_11QDitherInfo1y(QDitherInfo *self) {
  return self->y;
}

//  writes the data member int QDitherInfo::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QDitherInfo1y(QDitherInfo *self, int value) {
  self->y = value;
}
