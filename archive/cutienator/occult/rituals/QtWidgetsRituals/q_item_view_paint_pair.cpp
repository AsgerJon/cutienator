//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qabstractitemview_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qabstractitemview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QItemViewPaintPair::~QItemViewPaintPair()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QItemViewPaintPairD1Ev(QItemViewPaintPair *self) {
  delete self;
}

//  QList<QItemViewPaintPair>::QList()
extern "C" Q_DECL_EXPORT
QList<QItemViewPaintPair> *ritual_list_make_QItemViewPaintPair() {
  return new QList<QItemViewPaintPair>();
}

//  void QList<QItemViewPaintPair>::append(const QItemViewPaintPair &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QItemViewPaintPair(
    QList<QItemViewPaintPair> *self,
    const QItemViewPaintPair *element) {
  self->append(*element);
}

//  qsizetype QList<QItemViewPaintPair>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QItemViewPaintPair(
    const QList<QItemViewPaintPair> *self) {
  return self->size();
}

//  const QItemViewPaintPair &QList<QItemViewPaintPair>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QItemViewPaintPair *ritual_list_at_QItemViewPaintPair(
    const QList<QItemViewPaintPair> *self,
    long long index) {
  return new QItemViewPaintPair(self->at(index));
}

//  QList<QItemViewPaintPair>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QItemViewPaintPair(QList<QItemViewPaintPair> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtCore/qrect.h>
#include <QtCore/qabstractitemmodel.h>

//  QItemViewPaintPair::QItemViewPaintPair()
extern "C" Q_DECL_EXPORT
QItemViewPaintPair *ritual_ZN18QItemViewPaintPairC1Ev() {
  return new QItemViewPaintPair();
}

//  QItemViewPaintPair::QItemViewPaintPair(const QItemViewPaintPair &other)
extern "C" Q_DECL_EXPORT
QItemViewPaintPair *ritual_ZN18QItemViewPaintPairC1ERKS_(
    const QItemViewPaintPair *other) {
  return new QItemViewPaintPair(*other);
}

//  reads the data member QRect QItemViewPaintPair::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18QItemViewPaintPair4rect(QItemViewPaintPair *self) {
  return &self->rect;
}

//  writes the data member QRect QItemViewPaintPair::rect
extern "C" Q_DECL_EXPORT
void ritual_set_18QItemViewPaintPair4rect(
    QItemViewPaintPair *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member QModelIndex QItemViewPaintPair::index
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_18QItemViewPaintPair5index(
    QItemViewPaintPair *self) {
  return &self->index;
}

//  writes the data member QModelIndex QItemViewPaintPair::index
extern "C" Q_DECL_EXPORT
void ritual_set_18QItemViewPaintPair5index(
    QItemViewPaintPair *self,
    const QModelIndex *value) {
  self->index = *value;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  the QMetaType of QItemViewPaintPair, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QItemViewPaintPair() {
  return new QMetaType(QMetaType::fromType<QItemViewPaintPair>());
}

//  the QMetaType of QList<QItemViewPaintPair>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QItemViewPaintPair() {
  return new QMetaType(QMetaType::fromType<QList<QItemViewPaintPair>>());
}

//  the QMetaSequence of QList<QItemViewPaintPair>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QItemViewPaintPair() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QItemViewPaintPair>>());
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)
