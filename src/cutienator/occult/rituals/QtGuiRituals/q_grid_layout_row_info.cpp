//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGridLayoutRowInfo::QGridLayoutRowInfo()
extern "C" Q_DECL_EXPORT
QGridLayoutRowInfo *ritual_ZN18QGridLayoutRowInfoC1Ev() {
  return new QGridLayoutRowInfo();
}

//  QGridLayoutRowInfo::~QGridLayoutRowInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowInfoD1Ev(QGridLayoutRowInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QGridLayoutRowInfo::QGridLayoutRowInfo(const QGridLayoutRowInfo &other)
extern "C" Q_DECL_EXPORT
QGridLayoutRowInfo *ritual_ZN18QGridLayoutRowInfoC1ERKS_(
    const QGridLayoutRowInfo *other) {
  return new QGridLayoutRowInfo(*other);
}

//  reads the data member int QGridLayoutRowInfo::count
extern "C" Q_DECL_EXPORT
int ritual_get_18QGridLayoutRowInfo5count(QGridLayoutRowInfo *self) {
  return self->count;
}

//  writes the data member int QGridLayoutRowInfo::count
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowInfo5count(
    QGridLayoutRowInfo *self,
    int value) {
  self->count = value;
}

//  reads the data member QList<QStretchParameter>
//      QGridLayoutRowInfo::stretches
extern "C" Q_DECL_EXPORT
QList<QStretchParameter> *ritual_get_18QGridLayoutRowInfo9stretches(
    QGridLayoutRowInfo *self) {
  return &self->stretches;
}

//  writes the data member QList<QStretchParameter>
//      QGridLayoutRowInfo::stretches
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowInfo9stretches(
    QGridLayoutRowInfo *self,
    const QList<QStretchParameter> *value) {
  self->stretches = *value;
}

//  reads the data member QList<QGridLayoutBox> QGridLayoutRowInfo::boxes
extern "C" Q_DECL_EXPORT
QList<QGridLayoutBox> *ritual_get_18QGridLayoutRowInfo5boxes(
    QGridLayoutRowInfo *self) {
  return &self->boxes;
}

//  writes the data member QList<QGridLayoutBox> QGridLayoutRowInfo::boxes
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowInfo5boxes(
    QGridLayoutRowInfo *self,
    const QList<QGridLayoutBox> *value) {
  self->boxes = *value;
}
