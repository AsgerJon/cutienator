//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>

//  QTextFrame::iterator::iterator(QTextFrame *frame, int block, int begin,
//      int end)
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZN10QTextFrame8iteratorC1EPS_iii(
    QTextFrame *frame,
    int block,
    int begin,
    int end) {
  return new QTextFrame::iterator(frame, block, begin, end);
}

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

//  reads the data member QTextFrame * QTextFrame::iterator::f
extern "C" Q_DECL_EXPORT
QTextFrame *ritual_get_10QTextFrame8iterator1f(QTextFrame::iterator *self) {
  return self->f;
}

//  writes the data member QTextFrame * QTextFrame::iterator::f
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextFrame8iterator1f(
    QTextFrame::iterator *self,
    QTextFrame *value) {
  self->f = value;
}

//  reads the data member int QTextFrame::iterator::b
extern "C" Q_DECL_EXPORT
int ritual_get_10QTextFrame8iterator1b(QTextFrame::iterator *self) {
  return self->b;
}

//  writes the data member int QTextFrame::iterator::b
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextFrame8iterator1b(
    QTextFrame::iterator *self,
    int value) {
  self->b = value;
}

//  reads the data member int QTextFrame::iterator::e
extern "C" Q_DECL_EXPORT
int ritual_get_10QTextFrame8iterator1e(QTextFrame::iterator *self) {
  return self->e;
}

//  writes the data member int QTextFrame::iterator::e
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextFrame8iterator1e(
    QTextFrame::iterator *self,
    int value) {
  self->e = value;
}

//  reads the data member QTextFrame * QTextFrame::iterator::cf
extern "C" Q_DECL_EXPORT
QTextFrame *ritual_get_10QTextFrame8iterator2cf(QTextFrame::iterator *self) {
  return self->cf;
}

//  writes the data member QTextFrame * QTextFrame::iterator::cf
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextFrame8iterator2cf(
    QTextFrame::iterator *self,
    QTextFrame *value) {
  self->cf = value;
}

//  reads the data member int QTextFrame::iterator::cb
extern "C" Q_DECL_EXPORT
int ritual_get_10QTextFrame8iterator2cb(QTextFrame::iterator *self) {
  return self->cb;
}

//  writes the data member int QTextFrame::iterator::cb
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextFrame8iterator2cb(
    QTextFrame::iterator *self,
    int value) {
  self->cb = value;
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
