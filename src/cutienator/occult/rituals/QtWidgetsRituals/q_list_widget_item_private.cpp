//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QListWidgetItemPrivate::QListWidgetItemPrivate(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
QListWidgetItemPrivate *ritual_ZN22QListWidgetItemPrivateC1EP15QListWidgetItem(
    QListWidgetItem *item) {
  return new QListWidgetItemPrivate(item);
}

//  QListWidgetItemPrivate::~QListWidgetItemPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QListWidgetItemPrivateD1Ev(QListWidgetItemPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#include <QtWidgets/6.12.0/QtWidgets/private/qwidgetitemdata_p.h>
#include <QtCore/qlist.h>

//  QListWidgetItemPrivate::QListWidgetItemPrivate(const
//      QListWidgetItemPrivate &other)
extern "C" Q_DECL_EXPORT
QListWidgetItemPrivate *ritual_ZN22QListWidgetItemPrivateC1ERKS_(
    const QListWidgetItemPrivate *other) {
  return new QListWidgetItemPrivate(*other);
}

//  reads the data member QListWidgetItem * QListWidgetItemPrivate::q
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_get_22QListWidgetItemPrivate1q(
    QListWidgetItemPrivate *self) {
  return self->q;
}

//  writes the data member QListWidgetItem * QListWidgetItemPrivate::q
extern "C" Q_DECL_EXPORT
void ritual_set_22QListWidgetItemPrivate1q(
    QListWidgetItemPrivate *self,
    QListWidgetItem *value) {
  self->q = value;
}

//  reads the data member QList<QWidgetItemData>
//      QListWidgetItemPrivate::values
extern "C" Q_DECL_EXPORT
QList<QWidgetItemData> *ritual_get_22QListWidgetItemPrivate6values(
    QListWidgetItemPrivate *self) {
  return &self->values;
}

//  writes the data member QList<QWidgetItemData>
//      QListWidgetItemPrivate::values
extern "C" Q_DECL_EXPORT
void ritual_set_22QListWidgetItemPrivate6values(
    QListWidgetItemPrivate *self,
    const QList<QWidgetItemData> *value) {
  self->values = *value;
}

//  reads the data member int QListWidgetItemPrivate::theid
extern "C" Q_DECL_EXPORT
int ritual_get_22QListWidgetItemPrivate5theid(QListWidgetItemPrivate *self) {
  return self->theid;
}

//  writes the data member int QListWidgetItemPrivate::theid
extern "C" Q_DECL_EXPORT
void ritual_set_22QListWidgetItemPrivate5theid(
    QListWidgetItemPrivate *self,
    int value) {
  self->theid = value;
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)
