//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>

//  QTextBlock::iterator::iterator(const QTextDocumentPrivate *priv, int
//      begin, int end, int f)
extern "C" Q_DECL_EXPORT
QTextBlock::iterator *ritual_ZN10QTextBlock8iteratorC1EPK20QTextDocumentPrivateiii(
    const QTextDocumentPrivate *priv,
    int begin,
    int end,
    int f) {
  return new QTextBlock::iterator(priv, begin, end, f);
}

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

//  reads the data member const QTextDocumentPrivate *
//      QTextBlock::iterator::p
extern "C" Q_DECL_EXPORT
const QTextDocumentPrivate *ritual_get_10QTextBlock8iterator1p(
    QTextBlock::iterator *self) {
  return self->p;
}

//  writes the data member const QTextDocumentPrivate *
//      QTextBlock::iterator::p
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextBlock8iterator1p(
    QTextBlock::iterator *self,
    const QTextDocumentPrivate *value) {
  self->p = value;
}

//  reads the data member int QTextBlock::iterator::b
extern "C" Q_DECL_EXPORT
int ritual_get_10QTextBlock8iterator1b(QTextBlock::iterator *self) {
  return self->b;
}

//  writes the data member int QTextBlock::iterator::b
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextBlock8iterator1b(
    QTextBlock::iterator *self,
    int value) {
  self->b = value;
}

//  reads the data member int QTextBlock::iterator::e
extern "C" Q_DECL_EXPORT
int ritual_get_10QTextBlock8iterator1e(QTextBlock::iterator *self) {
  return self->e;
}

//  writes the data member int QTextBlock::iterator::e
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextBlock8iterator1e(
    QTextBlock::iterator *self,
    int value) {
  self->e = value;
}

//  reads the data member int QTextBlock::iterator::n
extern "C" Q_DECL_EXPORT
int ritual_get_10QTextBlock8iterator1n(QTextBlock::iterator *self) {
  return self->n;
}

//  writes the data member int QTextBlock::iterator::n
extern "C" Q_DECL_EXPORT
void ritual_set_10QTextBlock8iterator1n(
    QTextBlock::iterator *self,
    int value) {
  self->n = value;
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
