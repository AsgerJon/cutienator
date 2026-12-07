//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextlayout.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextlayout.h>

//  bool operator==(const FormatRange &lhs, const FormatRange &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN11QTextLayout11FormatRangeES2_(
    const QTextLayout::FormatRange *lhs,
    const QTextLayout::FormatRange *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const FormatRange &lhs, const FormatRange &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN11QTextLayout11FormatRangeES2_(
    const QTextLayout::FormatRange *lhs,
    const QTextLayout::FormatRange *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QTextLayout::FormatRange::~FormatRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextLayout11FormatRangeD1Ev(
    QTextLayout::FormatRange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qtextformat.h>
#include <QtCore/qlist.h>

//  QTextLayout::FormatRange::FormatRange()
extern "C" Q_DECL_EXPORT
QTextLayout::FormatRange *ritual_ZN11QTextLayout11FormatRangeC1Ev() {
  return new QTextLayout::FormatRange();
}

//  QTextLayout::FormatRange::FormatRange(const QTextLayout::FormatRange
//      &other)
extern "C" Q_DECL_EXPORT
QTextLayout::FormatRange *ritual_ZN11QTextLayout11FormatRangeC1ERKS0_(
    const QTextLayout::FormatRange *other) {
  return new QTextLayout::FormatRange(*other);
}

//  reads the data member int QTextLayout::FormatRange::start
extern "C" Q_DECL_EXPORT
int ritual_get_11QTextLayout11FormatRange5start(
    QTextLayout::FormatRange *self) {
  return self->start;
}

//  writes the data member int QTextLayout::FormatRange::start
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextLayout11FormatRange5start(
    QTextLayout::FormatRange *self,
    int value) {
  self->start = value;
}

//  reads the data member int QTextLayout::FormatRange::length
extern "C" Q_DECL_EXPORT
int ritual_get_11QTextLayout11FormatRange6length(
    QTextLayout::FormatRange *self) {
  return self->length;
}

//  writes the data member int QTextLayout::FormatRange::length
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextLayout11FormatRange6length(
    QTextLayout::FormatRange *self,
    int value) {
  self->length = value;
}

//  reads the data member QTextCharFormat QTextLayout::FormatRange::format
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_get_11QTextLayout11FormatRange6format(
    QTextLayout::FormatRange *self) {
  return &self->format;
}

//  writes the data member QTextCharFormat QTextLayout::FormatRange::format
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextLayout11FormatRange6format(
    QTextLayout::FormatRange *self,
    const QTextCharFormat *value) {
  self->format = *value;
}

//  QList<QTextLayout::FormatRange>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextLayout::FormatRange> *ritual_list_make_QTextLayout__FormatRange() {
  return new QList<QTextLayout::FormatRange>();
}

//  void QList<QTextLayout::FormatRange>::append(const
//      QTextLayout::FormatRange &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextLayout__FormatRange(
    QList<QTextLayout::FormatRange> *self,
    const QTextLayout::FormatRange *element) {
  self->append(*element);
}

//  qsizetype QList<QTextLayout::FormatRange>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextLayout__FormatRange(
    const QList<QTextLayout::FormatRange> *self) {
  return self->size();
}

//  const QTextLayout::FormatRange
//      &QList<QTextLayout::FormatRange>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextLayout::FormatRange *ritual_list_at_QTextLayout__FormatRange(
    const QList<QTextLayout::FormatRange> *self,
    long long index) {
  return new QTextLayout::FormatRange(self->at(index));
}

//  QList<QTextLayout::FormatRange>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextLayout__FormatRange(
    QList<QTextLayout::FormatRange> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextLayout::FormatRange, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextLayout_FormatRange() {
  return new QMetaType(QMetaType::fromType<QTextLayout::FormatRange>());
}

//  the QMetaType of QList<QTextLayout::FormatRange>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextLayout__FormatRange() {
  return new QMetaType(QMetaType::fromType<QList<QTextLayout::FormatRange>>());
}

//  the QMetaSequence of QList<QTextLayout::FormatRange>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextLayout__FormatRange() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextLayout::FormatRange>>());
}
