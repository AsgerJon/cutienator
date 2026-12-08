//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtableview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(tableview)
#if QT_CONFIG(tableview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qtableview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpanCollection::Span::Span()
extern "C" Q_DECL_EXPORT
QSpanCollection::Span *ritual_ZN15QSpanCollection4SpanC1Ev() {
  return new QSpanCollection::Span();
}

//  QSpanCollection::Span::Span(int row, int column, int rowCount, int
//      columnCount)
extern "C" Q_DECL_EXPORT
QSpanCollection::Span *ritual_ZN15QSpanCollection4SpanC1Eiiii(
    int row,
    int column,
    int rowCount,
    int columnCount) {
  return new QSpanCollection::Span(row, column, rowCount, columnCount);
}

//  int QSpanCollection::Span::top() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSpanCollection4Span3topEv(
    const QSpanCollection::Span *self) {
  return self->top();
}

//  int QSpanCollection::Span::left() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSpanCollection4Span4leftEv(
    const QSpanCollection::Span *self) {
  return self->left();
}

//  int QSpanCollection::Span::bottom() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSpanCollection4Span6bottomEv(
    const QSpanCollection::Span *self) {
  return self->bottom();
}

//  int QSpanCollection::Span::right() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSpanCollection4Span5rightEv(
    const QSpanCollection::Span *self) {
  return self->right();
}

//  int QSpanCollection::Span::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSpanCollection4Span6heightEv(
    const QSpanCollection::Span *self) {
  return self->height();
}

//  int QSpanCollection::Span::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSpanCollection4Span5widthEv(
    const QSpanCollection::Span *self) {
  return self->width();
}

//  QSpanCollection::Span::~Span()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpanCollection4SpanD1Ev(QSpanCollection::Span *self) {
  delete self;
}

#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tableview)
#if QT_CONFIG(tableview)

//  QSpanCollection::Span::Span(const QSpanCollection::Span &other)
extern "C" Q_DECL_EXPORT
QSpanCollection::Span *ritual_ZN15QSpanCollection4SpanC1ERKS0_(
    const QSpanCollection::Span *other) {
  return new QSpanCollection::Span(*other);
}

//  reads the data member int QSpanCollection::Span::m_top
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpanCollection4Span5m_top(QSpanCollection::Span *self) {
  return self->m_top;
}

//  writes the data member int QSpanCollection::Span::m_top
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpanCollection4Span5m_top(
    QSpanCollection::Span *self,
    int value) {
  self->m_top = value;
}

//  reads the data member int QSpanCollection::Span::m_left
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpanCollection4Span6m_left(QSpanCollection::Span *self) {
  return self->m_left;
}

//  writes the data member int QSpanCollection::Span::m_left
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpanCollection4Span6m_left(
    QSpanCollection::Span *self,
    int value) {
  self->m_left = value;
}

//  reads the data member int QSpanCollection::Span::m_bottom
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpanCollection4Span8m_bottom(QSpanCollection::Span *self) {
  return self->m_bottom;
}

//  writes the data member int QSpanCollection::Span::m_bottom
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpanCollection4Span8m_bottom(
    QSpanCollection::Span *self,
    int value) {
  self->m_bottom = value;
}

//  reads the data member int QSpanCollection::Span::m_right
extern "C" Q_DECL_EXPORT
int ritual_get_15QSpanCollection4Span7m_right(QSpanCollection::Span *self) {
  return self->m_right;
}

//  writes the data member int QSpanCollection::Span::m_right
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpanCollection4Span7m_right(
    QSpanCollection::Span *self,
    int value) {
  self->m_right = value;
}

//  reads the data member bool QSpanCollection::Span::will_be_deleted
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSpanCollection4Span15will_be_deleted(
    QSpanCollection::Span *self) {
  return self->will_be_deleted;
}

//  writes the data member bool QSpanCollection::Span::will_be_deleted
extern "C" Q_DECL_EXPORT
void ritual_set_15QSpanCollection4Span15will_be_deleted(
    QSpanCollection::Span *self,
    bool value) {
  self->will_be_deleted = value;
}

#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(tableview)
#if QT_CONFIG(tableview)

//  QSet<QSpanCollection::Span *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QSpanCollection::Span *> *ritual_qset_make_QSpanCollection__Span_ptr() {
  return new QSet<QSpanCollection::Span *>();
}

//  void QSet<QSpanCollection::Span *>::insert(const QSpanCollection::Span *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QSpanCollection__Span_ptr(
    QSet<QSpanCollection::Span *> *self,
    QSpanCollection::Span *element) {
  self->insert(element);
}

//  qsizetype QSet<QSpanCollection::Span *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QSpanCollection__Span_ptr(
    const QSet<QSpanCollection::Span *> *self) {
  return self->size();
}

//  const QSpanCollection::Span * &QSet<QSpanCollection::Span
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QSpanCollection::Span *ritual_qset_at_QSpanCollection__Span_ptr(
    const QSet<QSpanCollection::Span *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QSpanCollection::Span *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QSpanCollection__Span_ptr(
    QSet<QSpanCollection::Span *> *self) {
  delete self;
}

#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(tableview)
#if QT_CONFIG(tableview)

//  the QMetaType of QSpanCollection::Span, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSpanCollection_Span() {
  return new QMetaType(QMetaType::fromType<QSpanCollection::Span>());
}

//  the QMetaType of QSet<QSpanCollection::Span *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QSpanCollection__Span_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QSpanCollection::Span *>>());
}

//  the QMetaSequence of QSet<QSpanCollection::Span *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QSpanCollection__Span_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QSpanCollection::Span *>>());
}

#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(tableview)
