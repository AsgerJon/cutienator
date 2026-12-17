//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>


//  QTextFrame::iterator::iterator()
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZN10QTextFrame8iteratorC1Ev() {
  return new QTextFrame::iterator();
}

//  QTextFrame *QTextFrame::iterator::parentFrame() const
extern "C" Q_DECL_EXPORT
QTextFrame *ritual_ZNK10QTextFrame8iterator11parentFrameEv(
    const QTextFrame::iterator *self) {
  return self->parentFrame();
}

//  QTextFrame *QTextFrame::iterator::currentFrame() const
extern "C" Q_DECL_EXPORT
QTextFrame *ritual_ZNK10QTextFrame8iterator12currentFrameEv(
    const QTextFrame::iterator *self) {
  return self->currentFrame();
}

//  QTextBlock QTextFrame::iterator::currentBlock() const
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZNK10QTextFrame8iterator12currentBlockEv(
    const QTextFrame::iterator *self) {
  return new QTextBlock(self->currentBlock());
}

//  bool QTextFrame::iterator::atEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextFrame8iterator5atEndEv(
    const QTextFrame::iterator *self) {
  return self->atEnd();
}

//  bool QTextFrame::iterator::operator==(const iterator &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextFrame8iteratoreqERKS0_(
    const QTextFrame::iterator *self,
    const QTextFrame::iterator *o) {
  return self->operator==(*o);
}

//  bool QTextFrame::iterator::operator!=(const iterator &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextFrame8iteratorneERKS0_(
    const QTextFrame::iterator *self,
    const QTextFrame::iterator *o) {
  return self->operator!=(*o);
}

//  iterator &QTextFrame::iterator::operator++()
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZN10QTextFrame8iteratorppEv(
    QTextFrame::iterator *self) {
  return &(self->operator++());
}

//  iterator QTextFrame::iterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZN10QTextFrame8iteratorppEi(
    QTextFrame::iterator *self,
    int a0) {
  return new QTextFrame::iterator(self->operator++(a0));
}

//  iterator &QTextFrame::iterator::operator--()
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZN10QTextFrame8iteratormmEv(
    QTextFrame::iterator *self) {
  return &(self->operator--());
}

//  iterator QTextFrame::iterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZN10QTextFrame8iteratormmEi(
    QTextFrame::iterator *self,
    int a0) {
  return new QTextFrame::iterator(self->operator--(a0));
}

//  QTextFrame::iterator::~iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextFrame8iteratorD1Ev(QTextFrame::iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextFrame::iterator::iterator(const QTextFrame::iterator &other)
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZN10QTextFrame8iteratorC1ERKS0_(
    const QTextFrame::iterator *other) {
  return new QTextFrame::iterator(*other);
}











//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextFrame::iterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextFrame_iterator() {
  return new QMetaType(QMetaType::fromType<QTextFrame::iterator>());
}

#include <QtGui/qtextdocument.h>
#include <QtGui/qtexttable.h>

//  The index of the block the iterator of a frame ends before, or that of a
//  cell where one is given; 0 where it ends with the text.
//  Written by hand on 2026-12-17.
static int cuteEndOf(
    const QTextFrame::iterator *self,
    const QTextTableCell *cell) {
  const QTextFrame::iterator end = cell ? cell->end()
                                        : self->parentFrame()->end();
  return end.currentBlock().fragmentIndex();
}

//  Two numbers of an iterator just made, in one: the index of the block it
//  ends before, times 2 to the 32, and the number of the block it stands at,
//  0 where it stands at none. Written by hand on 2026-12-17.
extern "C" Q_DECL_EXPORT
long long ritual_cute_text_frame_iterator_place(
    const QTextFrame::iterator *self,
    const QTextTableCell *cell) {
  const int number = qMax(0, self->currentBlock().blockNumber());
  return (qint64(cuteEndOf(self, cell)) << 32) | number;
}

//  Where in the document the iterator of a frame stands: the number of its
//  block; 'number' where it stands at a frame inside, or at the end; or -1
//  where Qt has removed what it stands at, or the block it ends before,
//  whose index 'end' is. The frame and the cell must be there. The iterator
//  is only compared with. Written by hand on 2026-12-17.
extern "C" Q_DECL_EXPORT
int ritual_cute_text_frame_iterator_find(
    const QTextFrame::iterator *self,
    const QTextTableCell *cell,
    int end,
    int number) {
  const QTextFrame *frame = self->parentFrame();
  if (cuteEndOf(self, cell) != end)
    return -1;
  if (self->currentFrame())
    return frame->childFrames().contains(self->currentFrame()) ? number : -1;
  const QTextBlock block = self->currentBlock();
  if (block.fragmentIndex() == end)
    return number;
  const QTextDocument *document = frame->document();
  QTextBlock below = document->findBlockByNumber(number);
  QTextBlock above = below.isValid() ? below.previous()
                                     : document->lastBlock();
  while (below.isValid() || above.isValid()) {
    for (const QTextBlock *one : {&below, &above}) {
      if (!one->isValid() || *one != block)
        continue;
      const int place = one->position();
      const int first = cell ? cell->firstPosition()
                             : frame->firstPosition();
      const int last = cell ? cell->lastPosition() : frame->lastPosition();
      return first <= place && place <= last ? one->blockNumber() : -1;
    }
    if (below.isValid())
      below = below.next();
    if (above.isValid())
      above = above.previous();
  }
  return -1;
}
