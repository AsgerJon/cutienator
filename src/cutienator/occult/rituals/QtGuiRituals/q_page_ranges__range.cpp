//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpageranges.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qpageranges.h>

//  bool QPageRanges::Range::contains(int pageNumber) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPageRanges5Range8containsEi(
    const QPageRanges::Range *self,
    int pageNumber) {
  return self->contains(pageNumber);
}

//  bool operator==(Range lhs, Range rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN11QPageRanges5RangeES0_(
    const QPageRanges::Range *lhs,
    const QPageRanges::Range *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(Range lhs, Range rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN11QPageRanges5RangeES0_(
    const QPageRanges::Range *lhs,
    const QPageRanges::Range *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(Range lhs, Range rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltN11QPageRanges5RangeES0_(
    const QPageRanges::Range *lhs,
    const QPageRanges::Range *rhs) {
  return operator<(*lhs, *rhs);
}

//  QPageRanges::Range::~Range()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPageRanges5RangeD1Ev(QPageRanges::Range *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPageRanges::Range::Range()
extern "C" Q_DECL_EXPORT
QPageRanges::Range *ritual_ZN11QPageRanges5RangeC1Ev() {
  return new QPageRanges::Range();
}

//  QPageRanges::Range::Range(const QPageRanges::Range &other)
extern "C" Q_DECL_EXPORT
QPageRanges::Range *ritual_ZN11QPageRanges5RangeC1ERKS0_(
    const QPageRanges::Range *other) {
  return new QPageRanges::Range(*other);
}

//  reads the data member int QPageRanges::Range::from
extern "C" Q_DECL_EXPORT
int ritual_get_11QPageRanges5Range4from(QPageRanges::Range *self) {
  return self->from;
}

//  writes the data member int QPageRanges::Range::from
extern "C" Q_DECL_EXPORT
void ritual_set_11QPageRanges5Range4from(
    QPageRanges::Range *self,
    int value) {
  self->from = value;
}

//  reads the data member int QPageRanges::Range::to
extern "C" Q_DECL_EXPORT
int ritual_get_11QPageRanges5Range2to(QPageRanges::Range *self) {
  return self->to;
}

//  writes the data member int QPageRanges::Range::to
extern "C" Q_DECL_EXPORT
void ritual_set_11QPageRanges5Range2to(QPageRanges::Range *self, int value) {
  self->to = value;
}

//  QList<QPageRanges::Range>::QList()
extern "C" Q_DECL_EXPORT
QList<QPageRanges::Range> *ritual_list_make_QPageRanges__Range() {
  return new QList<QPageRanges::Range>();
}

//  void QList<QPageRanges::Range>::append(const QPageRanges::Range &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPageRanges__Range(
    QList<QPageRanges::Range> *self,
    const QPageRanges::Range *element) {
  self->append(*element);
}

//  qsizetype QList<QPageRanges::Range>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPageRanges__Range(
    const QList<QPageRanges::Range> *self) {
  return self->size();
}

//  const QPageRanges::Range &QList<QPageRanges::Range>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QPageRanges::Range *ritual_list_at_QPageRanges__Range(
    const QList<QPageRanges::Range> *self,
    long long index) {
  return new QPageRanges::Range(self->at(index));
}

//  QList<QPageRanges::Range>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPageRanges__Range(QList<QPageRanges::Range> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPageRanges::Range, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPageRanges_Range() {
  return new QMetaType(QMetaType::fromType<QPageRanges::Range>());
}

//  the QMetaType of QList<QPageRanges::Range>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPageRanges__Range() {
  return new QMetaType(QMetaType::fromType<QList<QPageRanges::Range>>());
}

//  the QMetaSequence of QList<QPageRanges::Range>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPageRanges__Range() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPageRanges::Range>>());
}
