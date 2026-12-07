//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlistview_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(listview)
#if QT_CONFIG(listview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlistview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QListViewLayoutInfo::~QListViewLayoutInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QListViewLayoutInfoD1Ev(QListViewLayoutInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(listview)
#if QT_CONFIG(listview)
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>

//  QListViewLayoutInfo::QListViewLayoutInfo()
extern "C" Q_DECL_EXPORT
QListViewLayoutInfo *ritual_ZN19QListViewLayoutInfoC1Ev() {
  return new QListViewLayoutInfo();
}

//  QListViewLayoutInfo::QListViewLayoutInfo(const QListViewLayoutInfo
//      &other)
extern "C" Q_DECL_EXPORT
QListViewLayoutInfo *ritual_ZN19QListViewLayoutInfoC1ERKS_(
    const QListViewLayoutInfo *other) {
  return new QListViewLayoutInfo(*other);
}

//  reads the data member QRect QListViewLayoutInfo::bounds
extern "C" Q_DECL_EXPORT
QRect *ritual_get_19QListViewLayoutInfo6bounds(QListViewLayoutInfo *self) {
  return &self->bounds;
}

//  writes the data member QRect QListViewLayoutInfo::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo6bounds(
    QListViewLayoutInfo *self,
    const QRect *value) {
  self->bounds = *value;
}

//  reads the data member QSize QListViewLayoutInfo::grid
extern "C" Q_DECL_EXPORT
QSize *ritual_get_19QListViewLayoutInfo4grid(QListViewLayoutInfo *self) {
  return &self->grid;
}

//  writes the data member QSize QListViewLayoutInfo::grid
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo4grid(
    QListViewLayoutInfo *self,
    const QSize *value) {
  self->grid = *value;
}

//  reads the data member int QListViewLayoutInfo::spacing
extern "C" Q_DECL_EXPORT
int ritual_get_19QListViewLayoutInfo7spacing(QListViewLayoutInfo *self) {
  return self->spacing;
}

//  writes the data member int QListViewLayoutInfo::spacing
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo7spacing(
    QListViewLayoutInfo *self,
    int value) {
  self->spacing = value;
}

//  reads the data member int QListViewLayoutInfo::first
extern "C" Q_DECL_EXPORT
int ritual_get_19QListViewLayoutInfo5first(QListViewLayoutInfo *self) {
  return self->first;
}

//  writes the data member int QListViewLayoutInfo::first
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo5first(
    QListViewLayoutInfo *self,
    int value) {
  self->first = value;
}

//  reads the data member int QListViewLayoutInfo::last
extern "C" Q_DECL_EXPORT
int ritual_get_19QListViewLayoutInfo4last(QListViewLayoutInfo *self) {
  return self->last;
}

//  writes the data member int QListViewLayoutInfo::last
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo4last(
    QListViewLayoutInfo *self,
    int value) {
  self->last = value;
}

//  reads the data member bool QListViewLayoutInfo::wrap
extern "C" Q_DECL_EXPORT
bool ritual_get_19QListViewLayoutInfo4wrap(QListViewLayoutInfo *self) {
  return self->wrap;
}

//  writes the data member bool QListViewLayoutInfo::wrap
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo4wrap(
    QListViewLayoutInfo *self,
    bool value) {
  self->wrap = value;
}

//  reads the data member QListView::Flow QListViewLayoutInfo::flow
extern "C" Q_DECL_EXPORT
QListView::Flow ritual_get_19QListViewLayoutInfo4flow(
    QListViewLayoutInfo *self) {
  return self->flow;
}

//  writes the data member QListView::Flow QListViewLayoutInfo::flow
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo4flow(
    QListViewLayoutInfo *self,
    QListView::Flow value) {
  self->flow = value;
}

//  reads the data member int QListViewLayoutInfo::max
extern "C" Q_DECL_EXPORT
int ritual_get_19QListViewLayoutInfo3max(QListViewLayoutInfo *self) {
  return self->max;
}

//  writes the data member int QListViewLayoutInfo::max
extern "C" Q_DECL_EXPORT
void ritual_set_19QListViewLayoutInfo3max(
    QListViewLayoutInfo *self,
    int value) {
  self->max = value;
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(listview)
#if QT_CONFIG(listview)

//  the QMetaType of QListViewLayoutInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QListViewLayoutInfo() {
  return new QMetaType(QMetaType::fromType<QListViewLayoutInfo>());
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)
