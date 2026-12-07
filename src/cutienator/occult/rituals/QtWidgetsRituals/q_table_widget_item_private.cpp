//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtablewidget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qtablewidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTableWidgetItemPrivate::QTableWidgetItemPrivate(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
QTableWidgetItemPrivate *ritual_ZN23QTableWidgetItemPrivateC1EP16QTableWidgetItem(
    QTableWidgetItem *item) {
  return new QTableWidgetItemPrivate(item);
}

//  QTableWidgetItemPrivate::~QTableWidgetItemPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QTableWidgetItemPrivateD1Ev(QTableWidgetItemPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)

//  QTableWidgetItemPrivate::QTableWidgetItemPrivate(const
//      QTableWidgetItemPrivate &other)
extern "C" Q_DECL_EXPORT
QTableWidgetItemPrivate *ritual_ZN23QTableWidgetItemPrivateC1ERKS_(
    const QTableWidgetItemPrivate *other) {
  return new QTableWidgetItemPrivate(*other);
}

//  reads the data member QTableWidgetItem * QTableWidgetItemPrivate::q
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_get_23QTableWidgetItemPrivate1q(
    QTableWidgetItemPrivate *self) {
  return self->q;
}

//  writes the data member QTableWidgetItem * QTableWidgetItemPrivate::q
extern "C" Q_DECL_EXPORT
void ritual_set_23QTableWidgetItemPrivate1q(
    QTableWidgetItemPrivate *self,
    QTableWidgetItem *value) {
  self->q = value;
}

//  reads the data member int QTableWidgetItemPrivate::id
extern "C" Q_DECL_EXPORT
int ritual_get_23QTableWidgetItemPrivate2id(QTableWidgetItemPrivate *self) {
  return self->id;
}

//  writes the data member int QTableWidgetItemPrivate::id
extern "C" Q_DECL_EXPORT
void ritual_set_23QTableWidgetItemPrivate2id(
    QTableWidgetItemPrivate *self,
    int value) {
  self->id = value;
}

//  reads the data member bool QTableWidgetItemPrivate::headerItem
extern "C" Q_DECL_EXPORT
bool ritual_get_23QTableWidgetItemPrivate10headerItem(
    QTableWidgetItemPrivate *self) {
  return self->headerItem;
}

//  writes the data member bool QTableWidgetItemPrivate::headerItem
extern "C" Q_DECL_EXPORT
void ritual_set_23QTableWidgetItemPrivate10headerItem(
    QTableWidgetItemPrivate *self,
    bool value) {
  self->headerItem = value;
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)

//  the QMetaType of QTableWidgetItemPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTableWidgetItemPrivate() {
  return new QMetaType(QMetaType::fromType<QTableWidgetItemPrivate>());
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)
