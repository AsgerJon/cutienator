//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>

//  QGraphicsItemPrivate::ExtraStruct::ExtraStruct()
extern "C" Q_DECL_EXPORT
QGraphicsItemPrivate::ExtraStruct *ritual_ZN20QGraphicsItemPrivate11ExtraStructC1Ev() {
  return new QGraphicsItemPrivate::ExtraStruct();
}

//  QGraphicsItemPrivate::ExtraStruct::ExtraStruct(Extra type, const QVariant
//      &value)
extern "C" Q_DECL_EXPORT
QGraphicsItemPrivate::ExtraStruct *ritual_ZN20QGraphicsItemPrivate11ExtraStructC1ENS_5ExtraERK8QVariant(
    QGraphicsItemPrivate::Extra type,
    const QVariant *value) {
  return new QGraphicsItemPrivate::ExtraStruct(type, *value);
}

//  bool QGraphicsItemPrivate::ExtraStruct::operator<(Extra extra) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QGraphicsItemPrivate11ExtraStructltENS_5ExtraE(
    const QGraphicsItemPrivate::ExtraStruct *self,
    QGraphicsItemPrivate::Extra extra) {
  return self->operator<(extra);
}

//  QGraphicsItemPrivate::ExtraStruct::~ExtraStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsItemPrivate11ExtraStructD1Ev(
    QGraphicsItemPrivate::ExtraStruct *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qlist.h>

//  QGraphicsItemPrivate::ExtraStruct::ExtraStruct(const
//      QGraphicsItemPrivate::ExtraStruct &other)
extern "C" Q_DECL_EXPORT
QGraphicsItemPrivate::ExtraStruct *ritual_ZN20QGraphicsItemPrivate11ExtraStructC1ERKS0_(
    const QGraphicsItemPrivate::ExtraStruct *other) {
  return new QGraphicsItemPrivate::ExtraStruct(*other);
}

//  reads the data member Extra QGraphicsItemPrivate::ExtraStruct::type
extern "C" Q_DECL_EXPORT
QGraphicsItemPrivate::Extra ritual_get_20QGraphicsItemPrivate11ExtraStruct4type(
    QGraphicsItemPrivate::ExtraStruct *self) {
  return self->type;
}

//  writes the data member Extra QGraphicsItemPrivate::ExtraStruct::type
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate11ExtraStruct4type(
    QGraphicsItemPrivate::ExtraStruct *self,
    QGraphicsItemPrivate::Extra value) {
  self->type = value;
}

//  reads the data member QVariant QGraphicsItemPrivate::ExtraStruct::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_20QGraphicsItemPrivate11ExtraStruct5value(
    QGraphicsItemPrivate::ExtraStruct *self) {
  return &self->value;
}

//  writes the data member QVariant QGraphicsItemPrivate::ExtraStruct::value
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate11ExtraStruct5value(
    QGraphicsItemPrivate::ExtraStruct *self,
    const QVariant *value) {
  self->value = *value;
}

//  QList<QGraphicsItemPrivate::ExtraStruct>::QList()
extern "C" Q_DECL_EXPORT
QList<QGraphicsItemPrivate::ExtraStruct> *ritual_list_make_QGraphicsItemPrivate__ExtraStruct() {
  return new QList<QGraphicsItemPrivate::ExtraStruct>();
}

//  void QList<QGraphicsItemPrivate::ExtraStruct>::append(const
//      QGraphicsItemPrivate::ExtraStruct &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGraphicsItemPrivate__ExtraStruct(
    QList<QGraphicsItemPrivate::ExtraStruct> *self,
    const QGraphicsItemPrivate::ExtraStruct *element) {
  self->append(*element);
}

//  qsizetype QList<QGraphicsItemPrivate::ExtraStruct>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGraphicsItemPrivate__ExtraStruct(
    const QList<QGraphicsItemPrivate::ExtraStruct> *self) {
  return self->size();
}

//  const QGraphicsItemPrivate::ExtraStruct
//      &QList<QGraphicsItemPrivate::ExtraStruct>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGraphicsItemPrivate::ExtraStruct *ritual_list_at_QGraphicsItemPrivate__ExtraStruct(
    const QList<QGraphicsItemPrivate::ExtraStruct> *self,
    long long index) {
  return new QGraphicsItemPrivate::ExtraStruct(self->at(index));
}

//  QList<QGraphicsItemPrivate::ExtraStruct>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGraphicsItemPrivate__ExtraStruct(
    QList<QGraphicsItemPrivate::ExtraStruct> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
