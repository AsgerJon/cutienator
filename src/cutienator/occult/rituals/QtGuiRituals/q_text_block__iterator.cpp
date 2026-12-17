//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>


//  QTextBlock::iterator::iterator()
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZN10QTextBlock8iteratorC1Ev() {
  return new QTextBlock::iterator();
}

//  QTextFragment QTextBlock::iterator::fragment() const
extern "C" Q_DECL_EXPORT
QTextFragment *ritual_ZNK10QTextBlock8iterator8fragmentEv(
    const QTextBlock::iterator *self) {
  return new QTextFragment(self->fragment());
}

//  bool QTextBlock::iterator::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlock8iterator5atEndEv(
    const QTextBlock::iterator *self) {
  return self->atEnd();
}

//  bool QTextBlock::iterator::operator==(const iterator &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlock8iteratoreqERKS0_(
    const QTextBlock::iterator *self,
    const QTextBlock::iterator *o) {
  return self->operator==(*o);
}

//  bool QTextBlock::iterator::operator!=(const iterator &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextBlock8iteratorneERKS0_(
    const QTextBlock::iterator *self,
    const QTextBlock::iterator *o) {
  return self->operator!=(*o);
}

//  iterator &QTextBlock::iterator::operator++()
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZN10QTextBlock8iteratorppEv(
    QTextBlock::iterator *self) {
  return &(self->operator++());
}

//  iterator QTextBlock::iterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZN10QTextBlock8iteratorppEi(
    QTextBlock::iterator *self,
    int a0) {
  return new QTextBlock::iterator(self->operator++(a0));
}

//  iterator &QTextBlock::iterator::operator--()
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZN10QTextBlock8iteratormmEv(
    QTextBlock::iterator *self) {
  return &(self->operator--());
}

//  iterator QTextBlock::iterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZN10QTextBlock8iteratormmEi(
    QTextBlock::iterator *self,
    int a0) {
  return new QTextBlock::iterator(self->operator--(a0));
}

//  QTextBlock::iterator::~iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextBlock8iteratorD1Ev(QTextBlock::iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextBlock::iterator::iterator(const QTextBlock::iterator &other)
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZN10QTextBlock8iteratorC1ERKS0_(
    const QTextBlock::iterator *other) {
  return new QTextBlock::iterator(*other);
}









//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextBlock::iterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBlock_iterator() {
  return new QMetaType(QMetaType::fromType<QTextBlock::iterator>());
}

#include <QtGui/qtextdocument.h>

//  Whether a block still has the piece of text an iterator stands at, and
//  ends where it did. Qt's '--' goes from piece to piece, also where two
//  have one format, which its '++' steps over.
//  Written by hand on 2026-12-17.
static bool cuteStandsIn(
    const QTextBlock &block,
    const QTextBlock::iterator &at,
    const QTextBlock::iterator &end) {
  QTextBlock::iterator one = block.end();
  if (one != end)
    return false;
  const QTextBlock::iterator first = block.begin();
  while (one != at) {
    if (one == first)
      return false;
    --one;
  }
  return true;
}

//  Where in a document the block is whose pieces an iterator goes through:
//  its number, or -1 where Qt has removed the piece the iterator stands at
//  or the one it ends before. The block is looked for at 'number', where it
//  was last, and from there outwards; the iterator is only compared with.
//  Written by hand on 2026-12-17.
extern "C" Q_DECL_EXPORT
int ritual_cute_text_iterator_find(
    const QTextBlock::iterator *self,
    const QTextDocument *document,
    const QTextBlock::iterator *end,
    int number) {
  QTextBlock below = document->findBlockByNumber(number);
  QTextBlock above = below.isValid() ? below.previous()
                                     : document->lastBlock();
  while (below.isValid() || above.isValid()) {
    for (const QTextBlock *one : {&below, &above}) {
      if (one->isValid() && cuteStandsIn(*one, *self, *end))
        return one->blockNumber();
    }
    if (below.isValid())
      below = below.next();
    if (above.isValid())
      above = above.previous();
  }
  return -1;
}

//  Writes between which two places the fragment lies an iterator stands at,
//  as two iterators one behind the other, into memory of Python: where it
//  begins, and where the next one does. A QTextFragment has both and tells
//  neither. Written by hand on 2026-12-17.
static_assert(
    sizeof(QTextBlock::iterator) <= 32
    && std::is_trivially_destructible<QTextBlock::iterator>::value);
extern "C" Q_DECL_EXPORT
void ritual_cute_text_iterator_ends_to(
    const QTextBlock::iterator *self,
    QTextBlock::iterator *where) {
  QTextBlock::iterator *next = new (where + 1) QTextBlock::iterator(*self);
  new (where) QTextBlock::iterator(*self);
  ++*next;
}
